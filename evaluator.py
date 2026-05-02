import json
from main import analyze_logs

def load_test_case(path):
    with open(path, "r") as f:
        return json.load(f)


def evaluate(test_case_path):
    test = load_test_case(test_case_path)

    print("\nRunning Evaluation...\n")

    result = analyze_logs(test["input"])

    score = 0
    total = 2

    # Compare error type
    if test["expected_error_type"].lower() in result.get("error_type", "").lower():
        score += 1

    # Compare severity
    if test["expected_severity"].lower() == result.get("severity", "").lower():
        score += 1

    print("EXPECTED:")
    print(json.dumps(test, indent=2))

    print("\nAI RESULT:")
    print(json.dumps(result, indent=2))

    print(f"\nSCORE: {score}/{total}")


if __name__ == "__main__":
    evaluate("test_cases/test1.json")