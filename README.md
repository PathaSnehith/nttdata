# LLM-Assisted BDD Functional Testing System

This project demonstrates how Large Language Models (LLMs) can be used to automatically convert business requirements into BDD (Behavior-Driven Development) scenarios and execute validated happy-path tests on a real web application.

This was implemented as part of the NTT DATA assignment for the next-round qualification.

---

## 🧠 Objective

To build a system that:
- Accepts plain-English business requirements
- Generates Gherkin (Given-When-Then) scenarios using an LLM
- Validates scenarios before execution
- Requires manual approval
- Selects only happy-path scenarios
- Executes them automatically using a BDD framework

---

## 🏗️ Architecture

Business Requirements
↓
LLM Scenario Generator
↓
Scenario Validator
↓
Manual Approval
↓
Happy Path Selector
↓
BDD Automation (Behave + Selenium)
↓
Execution Report  

---

## 📂 Project Structure

ntt-data-llm-bdd-assignment/
│
├── input/ # Business requirements
├── llm/ # LLM-based scenario generator
├── validation/ # Scenario validation
├── approval/ # Manual approval record
├── selector/ # Happy path selector
├── features/ # Gherkin feature files
│ └── steps/ # Step definitions
├── runner/ # Test runner
├── reports/ # Execution results
└── README.md 

---

## 🛠️ Tech Stack

- Python
- Behave (BDD framework)
- Selenium (browser automation)
- WebDriver Manager
- Chrome browser

---

## 🚀 How to Run

Activate virtual environment:

```bash
venv\Scripts\activate
Install dependencies: 

pip install -r requirements.txt 

Generate scenarios:
python llm/scenario_generator.py 

Validate scenarios:
python validation/scenario_validator.py
 
Select happy path:
python selector/happy_path_selector.py  

Run BDD tests:
behave features/login.feature 

✅ Result
The happy-path login scenario is executed automatically on a real website and validated successfully.

🎯 Key Highlights

AI-assisted scenario generation

Human-in-the-loop approval

Risk-based test execution (happy path only)

Clean separation of generation and execution

Production-style automation pipeline

