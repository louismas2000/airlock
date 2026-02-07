#!/usr/bin/env python3
"""
Validate expansion outputs for L0.5-L0.11.
Checks: variant count, word count, causal connectives, sections, banned words, teleology.
"""

import re
import json
from pathlib import Path

EXPANSIONS_DIR = Path(__file__).parent / "expansions"
SEED_FILE = Path(__file__).parent / "L0_complete_seed.md"

CONCEPTS = {
    "L0.5": 488,
    "L0.6": 475,
    "L0.7": 735,
    "L0.8": 536,
    "L0.9": 518,
    "L0.10": 576,
    "L0.11": 680,
}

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


def parse_variants(raw_output):
    variants = []
    pattern = r"={5}\s*VARIANT_(\d+)\s*={5}(.*?)={5}\s*END\s*VARIANT_\1\s*={5}"
    for m in re.finditer(pattern, raw_output, re.DOTALL):
        variants.append({"number": int(m.group(1)), "text": m.group(2).strip()})
    return variants


def count_connectives(text):
    text_lower = text.lower()
    total = 0
    for conn in CAUSAL_CONNECTIVES:
        total += len(re.findall(rf"\b{re.escape(conn)}\b", text_lower))
    return total


def find_banned_words(text):
    text_lower = text.lower()
    hits = []
    for word in BANNED_WORDS:
        if re.search(rf"\b{re.escape(word.lower())}\b", text_lower):
            hits.append(word)
    return hits


def find_teleology(text):
    text_lower = text.lower()
    hits = []
    for phrase in TELEOLOGY_PHRASES:
        if phrase.lower() in text_lower:
            hits.append(phrase)
    return hits


def check_sections(text):
    missing = []
    for section in REQUIRED_SECTIONS:
        if section + ":" not in text and section + "\n" not in text:
            missing.append(section)
    return missing


def validate_variant(variant_text, min_words):
    wc = len(variant_text.split())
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


def main():
    all_results = {}

    for concept_id, seed_wc in CONCEPTS.items():
        min_words = int(seed_wc * 0.85)
        filepath = EXPANSIONS_DIR / f"{concept_id}_variants.txt"

        if not filepath.exists():
            print(f"  {concept_id}: FILE NOT FOUND")
            all_results[concept_id] = {"variant_count": 0, "error": "file not found"}
            continue

        raw = filepath.read_text(encoding="utf-8")
        variants = parse_variants(raw)

        print(f"\n{'='*60}")
        print(f"  {concept_id} — seed {seed_wc} words, min variant {min_words} words")
        print(f"{'='*60}")
        print(f"  Variants found: {len(variants)}")

        validations = []
        pass_count = 0
        for v in variants:
            vr = validate_variant(v["text"], min_words)
            vr["variant_number"] = v["number"]
            validations.append(vr)
            if vr["all_pass"]:
                pass_count += 1

            status = "PASS" if vr["all_pass"] else "FAIL"
            failures = []
            if not vr["word_count_pass"]:
                failures.append(f"words={vr['word_count']}<{min_words}")
            if not vr["connectives_pass"]:
                failures.append(f"connectives={vr['connectives']}<15")
            if not vr["sections_pass"]:
                failures.append(f"missing={vr['missing_sections']}")
            if not vr["banned_pass"]:
                failures.append(f"banned={vr['banned_hits']}")
            if not vr["teleology_pass"]:
                failures.append(f"teleology={vr['teleology_hits']}")
            fail_str = f" ({', '.join(failures)})" if failures else ""
            print(f"    V{vr['variant_number']:02d}: {status}{fail_str}")

        wcs = [v["word_count"] for v in validations] if validations else [0]
        conns = [v["connectives"] for v in validations] if validations else [0]

        print(f"  Word range: {min(wcs)}-{max(wcs)}")
        print(f"  Connective range: {min(conns)}-{max(conns)}")
        print(f"  Pass rate: {pass_count}/{len(validations)}")

        # Save validation JSON
        report_file = EXPANSIONS_DIR / f"{concept_id}_validation.json"
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(validations, f, indent=2)

        all_results[concept_id] = {
            "variant_count": len(variants),
            "word_count_range": f"{min(wcs)}-{max(wcs)}",
            "connective_range": f"{min(conns)}-{max(conns)}",
            "banned_hits": sum(len(v["banned_hits"]) for v in validations),
            "teleology_hits": sum(len(v["teleology_hits"]) for v in validations),
            "pass_rate": f"{pass_count}/{len(validations)}",
        }

    # Final summary table
    print(f"\n\n{'='*90}")
    print("  FINAL SUMMARY TABLE")
    print(f"{'='*90}")
    hdr = f"{'Concept':<10} {'Variants':<10} {'Word Range':<16} {'Connectives':<16} {'Banned':<8} {'Teleology':<10} {'Pass Rate':<10}"
    print(hdr)
    print("-" * 90)
    for cid, res in all_results.items():
        if "error" in res:
            print(f"{cid:<10} {'ERROR':<10}")
            continue
        print(
            f"{cid:<10} {res['variant_count']:<10} {res['word_count_range']:<16} "
            f"{res['connective_range']:<16} {res['banned_hits']:<8} "
            f"{res['teleology_hits']:<10} {res['pass_rate']:<10}"
        )
    print(f"{'='*90}")

    # Save final summary
    summary_file = EXPANSIONS_DIR / "final_summary.json"
    with open(summary_file, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2)
    print(f"\nSummary saved to {summary_file}")


if __name__ == "__main__":
    main()
