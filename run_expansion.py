#!/usr/bin/env python3
"""
L0 Expansion Pipeline
Expands concepts L0.5 through L0.11 by calling the Anthropic API,
saving outputs, validating them, and retrying on failure.
"""

import os
import re
import sys
import time
import json
from pathlib import Path

import anthropic

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
MODEL = "claude-sonnet-4-5-20250929"
MAX_TOKENS = 32000
CONCEPTS_TO_EXPAND = ["L0.5", "L0.6", "L0.7", "L0.8", "L0.9", "L0.10", "L0.11"]
MAX_RETRIES = 2
DELAY_BETWEEN_CALLS = 5  # seconds

BANNED_WORDS = [
    "force", "mass", "velocity", "acceleration", "energy", "momentum",
    "temperature", "pressure", "entropy", "atom", "molecule", "bond",
    "reaction", "catalyst", "equilibrium", "wave", "field", "particle",
    "charge", "cell", "membrane", "organism", "gene", "protein", "enzyme",
    "DNA", "RNA", "neuron", "brain", "consciousness",
]

TELEOLOGY_PHRASES = [
    "wants to", "tries to", "in order to", "so that",
    "for the purpose of", "designed to", "aims to",
    "seeks to", "needs to", "decides to",
]

CAUSAL_CONNECTIVES = [
    "because", "therefore", "consequently", "as a result", "since",
    "given that", "it follows that", "which causes", "this produces",
    "without this", "leads to", "implies", "triggers", "necessitates",
]

REQUIRED_SECTIONS = [
    "GROUNDING LINK", "MECHANISM", "OBSERVABLE CONSEQUENCE",
    "INTERVENTION TEST", "THIS IS CALLED", "WORKED EXAMPLES",
    "COUNTERFACTUAL", "CONNECTIONS UPWARD",
]

BASE_DIR = Path(__file__).parent
EXPANSIONS_DIR = BASE_DIR / "expansions"
SEED_FILE = BASE_DIR / "L0_complete_seed.md"
SYSTEM_PROMPT_FILE = BASE_DIR / "expansion_generator_prompt_v2.md"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def load_file(path: Path) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def extract_concept(seed_text: str, concept_id: str) -> str:
    """Extract a single concept's text from the seed file."""
    # Find the CONCEPT: header for this ID
    pattern = rf"(CONCEPT:\s*{re.escape(concept_id)}\s*—.*?)(?====={3,}|\Z)"
    match = re.search(pattern, seed_text, re.DOTALL)
    if not match:
        raise ValueError(f"Could not find concept {concept_id} in seed file")
    return match.group(1).strip()


def count_words(text: str) -> int:
    return len(text.split())


def parse_variants(raw_output: str) -> list[dict]:
    """Parse variants from raw API output. Returns list of dicts with 'number' and 'text'."""
    variants = []
    pattern = r"={5}\s*VARIANT_(\d+)\s*={5}(.*?)={5}\s*END\s*VARIANT_\1\s*={5}"
    for m in re.finditer(pattern, raw_output, re.DOTALL):
        variants.append({
            "number": int(m.group(1)),
            "text": m.group(2).strip(),
        })
    return variants


def count_connectives(text: str) -> int:
    text_lower = text.lower()
    total = 0
    for conn in CAUSAL_CONNECTIVES:
        total += len(re.findall(rf"\b{re.escape(conn)}\b", text_lower))
    return total


def find_banned_words(text: str) -> list[str]:
    text_lower = text.lower()
    hits = []
    for word in BANNED_WORDS:
        if re.search(rf"\b{re.escape(word.lower())}\b", text_lower):
            hits.append(word)
    return hits


def find_teleology(text: str) -> list[str]:
    text_lower = text.lower()
    hits = []
    for phrase in TELEOLOGY_PHRASES:
        if phrase.lower() in text_lower:
            hits.append(phrase)
    return hits


def check_sections(text: str) -> list[str]:
    missing = []
    for section in REQUIRED_SECTIONS:
        if section + ":" not in text and section + "\n" not in text:
            missing.append(section)
    return missing


def validate_variant(variant_text: str, min_words: int) -> dict:
    """Validate a single variant. Returns dict with pass/fail details."""
    wc = count_words(variant_text)
    connectives = count_connectives(variant_text)
    missing_sections = check_sections(variant_text)
    banned_hits = find_banned_words(variant_text)
    teleology_hits = find_teleology(variant_text)

    result = {
        "word_count": wc,
        "word_count_pass": wc >= min_words,
        "connectives": connectives,
        "connectives_pass": connectives >= 15,
        "missing_sections": missing_sections,
        "sections_pass": len(missing_sections) == 0,
        "banned_hits": banned_hits,
        "banned_pass": len(banned_hits) == 0,
        "teleology_hits": teleology_hits,
        "teleology_pass": len(teleology_hits) == 0,
    }
    result["all_pass"] = all([
        result["word_count_pass"],
        result["connectives_pass"],
        result["sections_pass"],
        result["banned_pass"],
        result["teleology_pass"],
    ])
    return result


def call_api(client: anthropic.Anthropic, system_prompt: str, user_message: str) -> str:
    """Call the Anthropic messages API and return the text response."""
    message = client.messages.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        system=system_prompt,
        messages=[
            {"role": "user", "content": user_message}
        ],
    )
    # Extract text from response
    text_parts = []
    for block in message.content:
        if block.type == "text":
            text_parts.append(block.text)
    return "\n".join(text_parts)


def expand_concept(
    client: anthropic.Anthropic,
    system_prompt: str,
    concept_id: str,
    concept_text: str,
    min_words: int,
) -> tuple[str, list[dict], list[dict]]:
    """
    Expand a concept with up to MAX_RETRIES retries.
    Returns (raw_output, variants, validation_results).
    """
    seed_wc = count_words(concept_text)
    min_variant_words = int(seed_wc * 0.85)

    user_message = (
        f"Generate 15 variants of concept {concept_id}. "
        f"Here is the seed concept:\n\n{concept_text}\n\n"
        f"The seed is {seed_wc} words, so every variant must be at least "
        f"{min_variant_words} words. Generate all 15 variants now."
    )

    best_raw = ""
    best_variants = []
    best_validations = []
    best_pass_count = 0

    for attempt in range(1 + MAX_RETRIES):
        if attempt > 0:
            print(f"  Retry {attempt}/{MAX_RETRIES} for {concept_id}...")
            time.sleep(DELAY_BETWEEN_CALLS)

        print(f"  Calling API for {concept_id} (attempt {attempt + 1})...")
        raw_output = call_api(client, system_prompt, user_message)

        variants = parse_variants(raw_output)
        validations = []
        pass_count = 0

        for v in variants:
            vr = validate_variant(v["text"], min_variant_words)
            vr["variant_number"] = v["number"]
            validations.append(vr)
            if vr["all_pass"]:
                pass_count += 1

        print(f"  {concept_id}: {len(variants)} variants found, {pass_count} pass all checks")

        if pass_count > best_pass_count or (pass_count == best_pass_count and len(variants) > len(best_variants)):
            best_raw = raw_output
            best_variants = variants
            best_validations = validations
            best_pass_count = pass_count

        if pass_count >= 13:
            break

    return best_raw, best_variants, best_validations


def print_concept_summary(concept_id: str, variants: list[dict], validations: list[dict]):
    """Print validation summary for a concept."""
    print(f"\n{'='*60}")
    print(f"  Summary for {concept_id}")
    print(f"{'='*60}")
    print(f"  Variant count: {len(variants)}")

    if validations:
        wcs = [v["word_count"] for v in validations]
        conns = [v["connectives"] for v in validations]
        pass_count = sum(1 for v in validations if v["all_pass"])

        print(f"  Word count range: {min(wcs)} - {max(wcs)}")
        print(f"  Connective range: {min(conns)} - {max(conns)}")

        for v in validations:
            status = "PASS" if v["all_pass"] else "FAIL"
            failures = []
            if not v["word_count_pass"]:
                failures.append(f"words={v['word_count']}")
            if not v["connectives_pass"]:
                failures.append(f"connectives={v['connectives']}")
            if not v["sections_pass"]:
                failures.append(f"missing={v['missing_sections']}")
            if not v["banned_pass"]:
                failures.append(f"banned={v['banned_hits']}")
            if not v["teleology_pass"]:
                failures.append(f"teleology={v['teleology_hits']}")
            fail_str = f" ({', '.join(failures)})" if failures else ""
            print(f"    Variant {v['variant_number']:02d}: {status}{fail_str}")

        print(f"  Pass rate: {pass_count}/{len(validations)}")
    else:
        print("  No variants parsed!")


def main():
    # Check for API key
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ERROR: ANTHROPIC_API_KEY environment variable not set.")
        print("Please set it before running: export ANTHROPIC_API_KEY=sk-ant-...")
        sys.exit(1)

    # Load files
    print("Loading seed file and system prompt...")
    seed_text = load_file(SEED_FILE)
    system_prompt = load_file(SYSTEM_PROMPT_FILE)

    # Create output directory
    EXPANSIONS_DIR.mkdir(exist_ok=True)

    # Initialize client
    client = anthropic.Anthropic(api_key=api_key)

    # Track results for final summary
    all_results = {}

    for i, concept_id in enumerate(CONCEPTS_TO_EXPAND):
        print(f"\n{'#'*60}")
        print(f"  Processing {concept_id} ({i+1}/{len(CONCEPTS_TO_EXPAND)})")
        print(f"{'#'*60}")

        # Extract concept text
        concept_text = extract_concept(seed_text, concept_id)
        seed_wc = count_words(concept_text)
        min_variant_words = int(seed_wc * 0.85)
        print(f"  Seed word count: {seed_wc}, minimum variant words: {min_variant_words}")

        # Expand
        raw_output, variants, validations = expand_concept(
            client, system_prompt, concept_id, concept_text, min_variant_words
        )

        # Save raw output
        out_file = EXPANSIONS_DIR / f"{concept_id}_variants.txt"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(raw_output)
        print(f"  Saved to {out_file}")

        # Save validation report
        report_file = EXPANSIONS_DIR / f"{concept_id}_validation.json"
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(validations, f, indent=2)

        # Print summary
        print_concept_summary(concept_id, variants, validations)

        # Store for final table
        all_results[concept_id] = {
            "variant_count": len(variants),
            "word_count_range": (
                f"{min(v['word_count'] for v in validations)}-{max(v['word_count'] for v in validations)}"
                if validations else "N/A"
            ),
            "connective_range": (
                f"{min(v['connectives'] for v in validations)}-{max(v['connectives'] for v in validations)}"
                if validations else "N/A"
            ),
            "banned_hits": sum(len(v["banned_hits"]) for v in validations),
            "teleology_hits": sum(len(v["teleology_hits"]) for v in validations),
            "pass_rate": (
                f"{sum(1 for v in validations if v['all_pass'])}/{len(validations)}"
                if validations else "0/0"
            ),
        }

        # Delay between concepts (except after last)
        if i < len(CONCEPTS_TO_EXPAND) - 1:
            print(f"  Waiting {DELAY_BETWEEN_CALLS}s before next concept...")
            time.sleep(DELAY_BETWEEN_CALLS)

    # Final summary table
    print(f"\n\n{'='*80}")
    print("  FINAL SUMMARY TABLE")
    print(f"{'='*80}")
    print(f"{'Concept':<10} {'Variants':<10} {'Word Range':<15} {'Connectives':<15} {'Banned':<8} {'Teleology':<10} {'Pass Rate':<10}")
    print(f"{'-'*10} {'-'*10} {'-'*15} {'-'*15} {'-'*8} {'-'*10} {'-'*10}")
    for cid, res in all_results.items():
        print(
            f"{cid:<10} {res['variant_count']:<10} {res['word_count_range']:<15} "
            f"{res['connective_range']:<15} {res['banned_hits']:<8} "
            f"{res['teleology_hits']:<10} {res['pass_rate']:<10}"
        )
    print(f"{'='*80}")

    # Save final summary
    summary_file = EXPANSIONS_DIR / "final_summary.json"
    with open(summary_file, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2)
    print(f"\nFinal summary saved to {summary_file}")


if __name__ == "__main__":
    main()
