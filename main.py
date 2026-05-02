import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from log_parser import read_log_file
from logger import write_log

# Load API key from .env
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_logs(log_text: str) -> dict:
    """
    Analyze log text using the OpenAI API to extract error information.

    Returns:
        dict: Parsed JSON result with keys: error_type, root_cause, suggested_fix, severity,
        or {"error": "..."} if unsuccessful after retries.
    """
    prompt = (
        "You are an expert software engineer tasked with diagnosing application logs.\n"
        "\n"
        "Requirements:\n"
        "1. Carefully analyze the given application logs.\n"
        "2. Extract these fields (fill with 'N/A' if unknown):\n"
        "   - error_type: Concise summary of the error type.\n"
        "   - root_cause: Brief explanation of the underlying issue.\n"
        "   - suggested_fix: Concrete, actionable steps to fix the problem.\n"
        "   - severity: One of ['Low', 'Medium', 'High'] based on urgency/impact.\n"
        "\n"
        "Response Format (return ONLY valid JSON, nothing else):\n"
        '{\n'
        '  "error_type": "...",\n'
        '  "root_cause": "...",\n'
        '  "suggested_fix": "...",\n'
        '  "severity": "..." \n'
        '}\n'
        "\n"
        "==== LOGS BEGIN ====\n"
        f"{log_text.strip()}\n"
        "==== LOGS END ===="
    )

    write_log("prompt.log", prompt)

    max_retries = 3
    for attempt in range(1, max_retries + 1):
        try:
            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}
            )

            content = response.choices[0].message.content.strip()
            write_log("raw_response.log", content)

            result = json.loads(content)
            # Validate required fields
            required_keys = {"error_type", "root_cause", "suggested_fix", "severity"}
            if not isinstance(result, dict) or not required_keys.issubset(result.keys()):
                raise ValueError("Response missing required fields.")
            return result

        except (json.JSONDecodeError, ValueError) as e:
            error_msg = f"Attempt {attempt}: Failed to parse AI response - {str(e)}"
            write_log("error.log", error_msg)
            if attempt < max_retries:
                print(f"{error_msg} Retrying...")
            else:
                print(f"{error_msg} No more retries left.")

        except Exception as e:
            error_msg = f"Attempt {attempt}: Unexpected error - {str(e)}"
            write_log("error.log", error_msg)
            print(error_msg)
            break

    return {"error": "Failed to extract structured data from AI after multiple attempts."}


def main():
    file_path = "sample.log"

    log_text = read_log_file(file_path)

    if not log_text:
        print("No log data found.")
        return

    # 🔹 Log input
    write_log("input.log", f"File analyzed: {file_path}\n\n{log_text}")

    result = analyze_logs(log_text)

    print("\nAI Analysis Result:\n")
    print(json.dumps(result, indent=2))

    # 🔹 Log AI output
    write_log("output.log", json.dumps(result, indent=2))

    # Save structured output
    os.makedirs("outputs", exist_ok=True)

    with open("outputs/result.json", "w") as f:
        json.dump(result, f, indent=2)


if __name__ == "__main__":
    main()