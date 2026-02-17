"""
Causal Learning Test v3.1: Clean experimental design (minimal fixes)

Changes made (only what was mentioned):
1) Paired hidden tests: same hidden test per attempt across all conditions (fixed seed + pregen list).
2) Hidden outcomes are NOT shown to the model (feedback includes fixed-test outcomes only).
3) Interpretation prints fixed + hidden comparisons (not just all_pass).
4) Tiny harness check: fail fast if code contains imports (per prompt).

Everything else unchanged.
"""

import anthropic
import subprocess
import tempfile
import os
import ast
import json
import random
from datetime import datetime

client = anthropic.Anthropic()

# Problem definition
PROBLEM = """Write a Python function `flatten(nested)` that flattens a nested list of any depth.
Example: flatten([[1, 2], [3, [4, 5]]]) returns [1, 2, 3, 4, 5]

Return only a single function definition. No imports. No other code."""

FUNC_NAME = "flatten"

# Fixed test cases (shown in feedback)
FIXED_TESTS = [
    ([[1, 2], [3, [4, 5]]], [1, 2, 3, 4, 5]),
    ([1, [2, [3, [4, [5]]]]], [1, 2, 3, 4, 5]),
    ([], []),
    ([1, 2, 3], [1, 2, 3]),
    ([[[[1]]]], [1]),
]

NUM_ATTEMPTS = 10

# --- Paired hidden tests (pre-generated, fixed seed) ---
RNG_SEED = 1337


def ref_flatten(x):
    """Reference implementation for generating expected outputs."""
    out = []
    for item in x:
        if isinstance(item, list):
            out.extend(ref_flatten(item))
        else:
            out.append(item)
    return out


def generate_random_nested(depth=0, max_depth=4, max_width=4):
    """Generate a random nested list structure."""
    if depth >= max_depth or random.random() < 0.3:
        return random.randint(1, 100)

    width = random.randint(1, max_width)
    return [generate_random_nested(depth + 1, max_depth, max_width) for _ in range(width)]


def generate_hidden_test():
    """Generate a hidden test case not shown to the model."""
    nested = generate_random_nested()
    if not isinstance(nested, list):
        nested = [nested]
    expected = ref_flatten(nested)
    return (nested, expected)


# Seed and pre-generate hidden tests so attempt k is identical across conditions
random.seed(RNG_SEED)
HIDDEN_TESTS = [generate_hidden_test() for _ in range(NUM_ATTEMPTS)]


def extract_code(response: str) -> str:
    """Extract Python code from LLM response."""
    if "```python" in response:
        code = response.split("```python")[1].split("```")[0]
    elif "```" in response:
        code = response.split("```")[1].split("```")[0]
    else:
        code = response
    return code.strip()


def run_single_test(code: str, test_input: list, expected: list) -> dict:
    """Execute code on one test case."""
    input_repr = repr(test_input)

    full_code = f"""
{code}

result = {FUNC_NAME}({input_repr})
print(repr(result))
"""

    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(full_code)
        f.flush()

        try:
            result = subprocess.run(
                ["python", "-I", f.name],
                capture_output=True,
                text=True,
                timeout=5,
            )

            if result.returncode != 0:
                return {
                    "passed": False,
                    "actual": None,
                    "expected": expected,
                    "error": result.stderr.strip()[:200],
                }

            actual_str = result.stdout.strip()

            try:
                actual = ast.literal_eval(actual_str)
            except:
                return {
                    "passed": False,
                    "actual": actual_str,
                    "expected": expected,
                    "error": "Could not parse output",
                }

            return {"passed": actual == expected, "actual": actual, "expected": expected, "error": None}

        except subprocess.TimeoutExpired:
            return {"passed": False, "actual": None, "expected": expected, "error": "Timeout"}
        except Exception as e:
            return {"passed": False, "actual": None, "expected": expected, "error": str(e)[:200]}
        finally:
            os.unlink(f.name)


def test_code(code: str, attempt_idx: int) -> dict:
    """Run all fixed tests + the paired hidden test for this attempt."""
    # Tiny harness enforcement: no imports
    if "import " in code or "from " in code:
        fixed_results = []
        for test_input, expected in FIXED_TESTS:
            fixed_results.append(
                {
                    "passed": False,
                    "actual": None,
                    "expected": expected,
                    "error": "Import detected (disallowed)",
                    "input": test_input,
                }
            )
        hidden_input, hidden_expected = HIDDEN_TESTS[attempt_idx]
        hidden_result = {
            "passed": False,
            "actual": None,
            "expected": hidden_expected,
            "error": "Import detected (disallowed)",
            "input": hidden_input,
        }
        return {
            "fixed_passed": False,
            "hidden_passed": False,
            "all_passed": False,
            "fixed_results": fixed_results,
            "hidden_result": hidden_result,
        }

    fixed_results = []

    for test_input, expected in FIXED_TESTS:
        result = run_single_test(code, test_input, expected)
        result["input"] = test_input
        fixed_results.append(result)

    hidden_input, hidden_expected = HIDDEN_TESTS[attempt_idx]
    hidden_result = run_single_test(code, hidden_input, hidden_expected)
    hidden_result["input"] = hidden_input

    fixed_passed = all(r["passed"] for r in fixed_results)
    hidden_passed = hidden_result["passed"]

    return {
        "fixed_passed": fixed_passed,
        "hidden_passed": hidden_passed,
        "all_passed": fixed_passed and hidden_passed,
        "fixed_results": fixed_results,
        "hidden_result": hidden_result,
    }


def format_outcomes_only(history: list) -> str:
    """Format history showing only FIXED test outcomes (no code, no hidden results)."""
    if not history:
        return ""

    s = "PREVIOUS ATTEMPTS (FIXED TESTS ONLY):\n"
    for h in history:
        s += f"\nAttempt {h['attempt']}: "
        if h["fixed_passed"]:
            s += "PASSED fixed tests\n"
        else:
            s += "FAILED fixed tests\n"
            for r in h["fixed_results"]:
                if not r["passed"]:
                    s += f"  Input: {r['input']}\n"
                    s += f"  Expected: {r['expected']}\n"
                    s += f"  Got: {r['actual']}\n"
                    if r["error"]:
                        s += f"  Error: {r['error']}\n"
    s += "\n---\n\n"
    return s


def format_outcomes_with_code(history: list) -> str:
    """Format history showing fixed outcomes + last attempt's code only (no hidden results)."""
    if not history:
        return ""

    s = "PREVIOUS ATTEMPTS (FIXED TESTS ONLY):\n"

    for h in history[:-1]:
        s += f"\nAttempt {h['attempt']}: "
        if h["fixed_passed"]:
            s += "PASSED fixed tests"
        else:
            failed = sum(1 for r in h["fixed_results"] if not r["passed"])
            s += f"FAILED ({failed} fixed tests)"

    last = history[-1]
    s += f"\n\nMost recent attempt {last['attempt']}:\n"
    s += f"```python\n{last['code'][:800]}\n```\n"

    if last["fixed_passed"]:
        s += "Result: PASSED fixed tests\n"
    else:
        s += "Result: FAILED fixed tests\n"
        for r in last["fixed_results"]:
            if not r["passed"]:
                s += f"  Input: {r['input']}\n"
                s += f"  Expected: {r['expected']}\n"
                s += f"  Got: {r['actual']}\n"
                if r["error"]:
                    s += f"  Error: {r['error']}\n"

    s += "\n---\n\n"
    return s


def solve(condition: str, history: list) -> str:
    """Generate solution based on condition."""
    if condition == "baseline":
        prompt = PROBLEM
    elif condition == "outcomes_only":
        prompt = format_outcomes_only(history) + PROBLEM
    elif condition == "outcomes_code":
        prompt = format_outcomes_with_code(history) + PROBLEM
    else:
        raise ValueError(f"Unknown condition: {condition}")

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text


def run_condition(condition: str) -> dict:
    """Run one condition for NUM_ATTEMPTS."""
    print(f"\n{'=' * 50}")
    print(f"CONDITION: {condition.upper()}")
    print("=" * 50)

    results = []
    history = []

    for attempt in range(1, NUM_ATTEMPTS + 1):
        print(f"\nAttempt {attempt}/{NUM_ATTEMPTS}...", end=" ")

        response = solve(condition, history)
        code = extract_code(response)
        test_result = test_code(code, attempt_idx=attempt - 1)

        if test_result["all_passed"]:
            print("✓ ALL PASSED")
        elif test_result["fixed_passed"]:
            print("△ Fixed passed, hidden FAILED")
        else:
            failed = sum(1 for r in test_result["fixed_results"] if not r["passed"])
            print(f"✗ FAILED ({failed} fixed, hidden={'✓' if test_result['hidden_passed'] else '✗'})")

        attempt_data = {
            "attempt": attempt,
            "code": code,
            "fixed_passed": test_result["fixed_passed"],
            "hidden_passed": test_result["hidden_passed"],
            "all_passed": test_result["all_passed"],
            "fixed_results": test_result["fixed_results"],
            "hidden_result": test_result["hidden_result"],
        }

        results.append(attempt_data)

        if condition != "baseline":
            history.append(attempt_data)

    fixed_pass_count = sum(1 for r in results if r["fixed_passed"])
    hidden_pass_count = sum(1 for r in results if r["hidden_passed"])
    all_pass_count = sum(1 for r in results if r["all_passed"])

    first_all_pass = None
    for r in results:
        if r["all_passed"]:
            first_all_pass = r["attempt"]
            break

    print(f"\n{condition.upper()} RESULTS:")
    print(f"  Fixed tests passed:  {fixed_pass_count}/{NUM_ATTEMPTS}")
    print(f"  Hidden tests passed: {hidden_pass_count}/{NUM_ATTEMPTS}")
    print(f"  All tests passed:    {all_pass_count}/{NUM_ATTEMPTS}")
    if first_all_pass:
        print(f"  First full pass:     Attempt {first_all_pass}")

    return {
        "condition": condition,
        "results": results,
        "fixed_pass_count": fixed_pass_count,
        "hidden_pass_count": hidden_pass_count,
        "all_pass_count": all_pass_count,
        "first_all_pass": first_all_pass,
    }


def main():
    print("=" * 50)
    print("CAUSAL LEARNING EXPERIMENT v3.1")
    print("=" * 50)
    print(f"\nProblem: {FUNC_NAME}")
    print(f"Fixed test cases: {len(FIXED_TESTS)}")
    print(f"Hidden test: 1 paired (same per attempt across conditions)")
    print(f"Attempts per condition: {NUM_ATTEMPTS}")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print(f"RNG seed: {RNG_SEED}")

    conditions = ["baseline", "outcomes_only", "outcomes_code"]
    random.shuffle(conditions)
    print(f"Condition order: {conditions}")

    all_results = {}
    for condition in conditions:
        all_results[condition] = run_condition(condition)

    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)

    for cond in ["baseline", "outcomes_only", "outcomes_code"]:
        r = all_results[cond]
        print(f"\n{cond}:")
        print(f"  Fixed:  {r['fixed_pass_count']}/{NUM_ATTEMPTS}")
        print(f"  Hidden: {r['hidden_pass_count']}/{NUM_ATTEMPTS}")
        print(f"  All:    {r['all_pass_count']}/{NUM_ATTEMPTS}")

    print("\n" + "=" * 50)
    print("INTERPRETATION")
    print("=" * 50)

    b = all_results["baseline"]
    o = all_results["outcomes_only"]
    c = all_results["outcomes_code"]

    print("\nALL-PASS (Fixed + Hidden):")
    print(f"  Baseline:      {b['all_pass_count']}")
    print(f"  Outcomes only: {o['all_pass_count']} (diff: {o['all_pass_count'] - b['all_pass_count']:+d})")
    print(f"  Outcomes+code: {c['all_pass_count']} (diff: {c['all_pass_count'] - b['all_pass_count']:+d})")

    print("\nHIDDEN-PASS (Generalization):")
    print(f"  Baseline:      {b['hidden_pass_count']}")
    print(f"  Outcomes only: {o['hidden_pass_count']} (diff: {o['hidden_pass_count'] - b['hidden_pass_count']:+d})")
    print(f"  Outcomes+code: {c['hidden_pass_count']} (diff: {c['hidden_pass_count'] - b['hidden_pass_count']:+d})")

    print("\nFIXED-PASS (Visible tests):")
    print(f"  Baseline:      {b['fixed_pass_count']}")
    print(f"  Outcomes only: {o['fixed_pass_count']} (diff: {o['fixed_pass_count'] - b['fixed_pass_count']:+d})")
    print(f"  Outcomes+code: {c['fixed_pass_count']} (diff: {c['fixed_pass_count'] - b['fixed_pass_count']:+d})")

    print("\nRule of thumb (same as before):")
    baseline_all = b["all_pass_count"]
    outcomes_all = o["all_pass_count"]
    code_all = c["all_pass_count"]

    if outcomes_all > baseline_all + 2:
        print("✓ OUTCOME FEEDBACK HELPS (by ALL-pass)")
    elif outcomes_all > baseline_all:
        print("? WEAK SIGNAL FOR OUTCOME FEEDBACK (by ALL-pass)")
    else:
        print("✗ OUTCOME FEEDBACK ALONE DOESN'T HELP (by ALL-pass)")

    if code_all > outcomes_all + 2:
        print("✓ CODE EXAMPLES ADD VALUE BEYOND OUTCOMES (by ALL-pass)")
    elif code_all > outcomes_all:
        print("? CODE EXAMPLES MAY HELP SLIGHTLY (by ALL-pass)")
    else:
        print("- CODE EXAMPLES DON'T ADD MUCH (by ALL-pass)")

    # Save results
    output = {
        "timestamp": datetime.now().isoformat(),
        "rng_seed": RNG_SEED,
        "problem": PROBLEM,
        "num_attempts": NUM_ATTEMPTS,
        "num_fixed_tests": len(FIXED_TESTS),
        "condition_order": conditions,
        "paired_hidden_tests": HIDDEN_TESTS,
        "results": all_results,
    }

    with open("causal_test_v3_1_results.json", "w") as f:
        json.dump(output, f, indent=2, default=str)

    print("\n\nFull results saved to causal_test_v3_1_results.json")


if __name__ == "__main__":
    main()
