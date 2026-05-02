# 🧠 AI Log Analyzer

An AI-powered command-line tool that analyzes application logs, detects errors, explains root causes, and suggests fixes using a Large Language Model (LLM).

The project demonstrates **prompt engineering, structured outputs, observability, evaluation techniques, and AI-assisted development using Cursor + AI Composer**.

---

## 🚀 Features

- 🤖 AI-powered log error detection and analysis  
- 📦 Structured JSON outputs for reliability  
- 🔁 Retry mechanism for robust AI responses  
- 📊 Observability through input/output/prompt logging  
- 🧪 Evaluation framework using test cases  
- 🧠 AI-assisted development using Cursor + AI Composer  

---

## 🏗️ Architecture

Log File → Parser → AI Model → Structured Output → Logger → Evaluator

---

## 📁 Project Structure

ai-log-analyzer/
│── main.py
│── log_parser.py
│── logger.py
│── evaluator.py
│
│── logs/
│── outputs/
│── test_cases/
│
│── .env
│── README.md

---

## ⚙️ Installation

pip install openai python-dotenv


Run main application:
python main.py


Run evaluation:
python evaluator.py


📥 Input Example
NullReferenceException at line 42 in PaymentService


📤 Output Example
{
  "error_type": "NullReferenceException",
  "root_cause": "Object reference used before initialization",
  "suggested_fix": "Add null checks before accessing the object",
  "severity": "High"
}


🧪 Evaluation

The system evaluates AI responses using predefined test cases and compares:

Error type
Severity level

Example score:
SCORE: 2/2


📊 Observability

The system logs:

Input logs
AI prompts
Raw model responses
Final structured outputs

Logs are stored in:
logs/
│── input.log
│── prompt.log
│── raw_response.log
│── output.log


## 🧠 AI Techniques Used
Prompt engineering for structured outputs
JSON schema enforcement
Evaluation using test cases
Observability through logging


## 🧰 AI-Assisted Development (Cursor + AI Composer)

This project was built using Cursor IDE with AI Composer.

AI was used for:

Code generation and scaffolding
Refactoring AI prompt logic
Improving JSON reliability and error handling
Debugging and iterative improvements


## 🚀 Future Improvements
Batch log processing
Vector-based error similarity detection (RAG)
Web dashboard for visualization
Real-time log monitoring


## 📜 License

For educational purposes only.