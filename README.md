# CallBench

**An open-source testing and evaluation framework for conversational AI agents.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Tests](https://img.shields.io/badge/Tests-19%20passing-brightgreen)
![Development](https://img.shields.io/badge/Status-Active%20Development-orange)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-blue)

CallBench helps developers evaluate the accuracy, reliability and structured information extraction capabilities of conversational AI agents through reproducible test scenarios and deterministic evaluation.

The project is being developed towards a comprehensive testing framework for voice AI agents, supporting simulated conversations, behavioural evaluation, failure detection and performance analysis.

## The Problem

Conversational AI agents are increasingly deployed in recruitment, customer support, sales and enterprise workflows. However, evaluating their reliability remains challenging.

An agent may:

- Collect incorrect information.
- Miss required attributes.
- Return incomplete or empty responses.
- Misinterpret user inputs.
- Fail to ask necessary follow-up questions.
- Produce inconsistent results across conversations.

Manual testing is time-consuming and difficult to reproduce at scale.

CallBench aims to make conversational AI testing structured, repeatable and measurable.

## Current Features

- Deterministic field-level evaluation.
- External JSON-based test scenarios.
- Configurable ground truth and required fields.
- Multi-test suite execution.
- Missing-field and null-value detection.
- Structured failure reasons.
- Input configuration validation.
- Automated result aggregation.
- Test execution summaries and pass-rate calculation.
- 19 passing automated tests.
- No external runtime dependencies.

## Architecture

```mermaid
flowchart TD
    A[JSON Scenario] --> B[Scenario Loader]
    B --> C[Application Entry Point]
    C --> D[Test Runner]
    D --> E[Field Evaluator]
    E --> F[Structured Field Results]
    F --> G[Test Results]
    G --> H[Aggregated Suite Report]
```

CallBench follows a modular architecture that separates configuration, evaluation, execution and reporting.

| Component | Responsibility |
|---|---|
| Scenario Loader | Loads and deserializes external JSON configurations |
| Test Runner | Coordinates test execution and aggregates results |
| Evaluator | Compares agent responses against expected values |
| Application Entry Point | Connects configuration, execution and reporting |
| Automated Test Suite | Verifies evaluation, validation and execution behaviour |

## Getting Started

### Prerequisites

- Python 3.10 or later
- Git

The current implementation uses Python's standard library and does not require additional package installation.

### Installation

```bash
git clone https://github.com/sambhavipandey15/CallBench.git
cd CallBench
```

### Run CallBench

```bash
python3 main.py
```

The application loads the default recruitment scenario from `scenarios/recruitment.json`, executes the configured test cases and generates an evaluation summary.

## Defining Test Scenarios

CallBench uses JSON files to separate test configuration from application logic.

A scenario consists of three primary elements:

- `ground_truth`: Expected information that the agent should collect.
- `fields`: Attributes required for successful evaluation.
- `test_cases`: Agent responses to evaluate.

### Example Scenario

```json
{
    "ground_truth": {
        "name": "Rahul",
        "expected_salary_lpa": 18
    },
    "fields": [
        "name",
        "expected_salary_lpa"
    ],
    "test_cases": [
        {
            "name": "Correct Response",
            "agent_output": {
                "name": "Rahul",
                "expected_salary_lpa": 18
            }
        },
        {
            "name": "Incorrect Salary",
            "agent_output": {
                "name": "Rahul",
                "expected_salary_lpa": 25
            }
        }
    ]
}
```

The default scenario can be modified in `scenarios/recruitment.json` without changing the evaluation engine.

## Evaluation Logic

CallBench evaluates each required field independently.

| Condition | Verdict |
|---|---|
| Actual value matches expected value | PASS |
| Actual value differs from expected value | FAIL |
| Required field is missing | FAIL |
| Required field contains a null value | FAIL |

A test case passes only when every required field passes.

Invalid test configurations are treated separately from agent evaluation failures.

This distinction allows legitimate agent failures to be recorded without unnecessarily interrupting test suite execution.

## Structured Evaluation Results

The evaluator produces structured results containing the verdict, expected value, actual value and failure reason.

Example:

```json
{
    "status": "FAIL",
    "expected": 18,
    "actual": 25,
    "reason": "Expected 18, but agent returned 25"
}
```

Structured results provide a foundation for future API integrations, dashboards and automated reporting.

## Example Output

The included recruitment scenario evaluates five different agent responses.

```text
TEST: Perfect Response
name PASS
years_of_experience PASS
expected_salary_lpa PASS
OVERALL RESULT: PASS

TEST: Wrong Salary
name PASS
years_of_experience PASS
expected_salary_lpa FAIL
OVERALL RESULT: FAIL

--- CALLBENCH SUMMARY ---
Total tests: 5
Passed: 1
Failed: 4
Pass rate: 20.00%
```

The output above is abbreviated for readability.

The four failing scenarios are intentional. They demonstrate CallBench's ability to detect incorrect, missing and incomplete agent responses.

## Project Structure

```text
CallBench/
├── main.py
├── evaluator.py
├── runner.py
├── scenario_loader.py
├── scenarios/
│   └── recruitment.json
├── test_evaluator.py
├── test_runner.py
├── test_validation.py
├── test_scenario_loader.py
└── README.md
```

## Automated Testing

CallBench includes automated tests covering:

- Correct and incorrect field values.
- Missing required attributes.
- Null values.
- Multi-field evaluation.
- Test suite execution.
- Empty test suites.
- Evaluation statistics.
- Invalid configurations.
- JSON scenario loading.

Run all tests:

```bash
python3 -m unittest discover -v
```

Current test status:

```text
Ran 19 tests
OK
```

## Engineering Principles

CallBench is built around the following principles:

- **Deterministic evaluation:** Identical inputs should produce reproducible evaluation results.
- **Separation of concerns:** Configuration, execution, evaluation and reporting have distinct responsibilities.
- **Extensibility:** New test scenarios should not require changes to the core evaluation engine.
- **Defensive programming:** Invalid configurations and edge cases should be handled explicitly.
- **Testability:** Core functionality should be independently verifiable through automated tests.
- **Explainability:** Evaluation failures should provide meaningful reasons rather than only binary verdicts.

## Development Roadmap

### Phase 1 — Core Evaluation Engine

- [x] Deterministic field evaluation
- [x] Structured evaluation results
- [x] Multi-test execution
- [x] Configuration validation
- [x] Automated unit tests

### Phase 2 — Configurable Test Framework

- [x] External JSON scenarios
- [x] Reusable scenario loader
- [x] Scenario loader tests
- [ ] Enhanced scenario validation
- [ ] Configurable evaluation rules
- [ ] Command-line scenario selection

### Phase 3 — Conversational AI Evaluation

- [ ] Simulated caller personas
- [ ] LLM integration
- [ ] Multi-turn conversation simulation
- [ ] Conversation recording
- [ ] Behavioural assertions
- [ ] Conversation termination rules

### Phase 4 — Backend Infrastructure

- [ ] FastAPI integration
- [ ] REST API endpoints
- [ ] PostgreSQL persistence
- [ ] Test execution history
- [ ] Scenario management

### Phase 5 — Voice AI Testing

- [ ] Speech-to-text integration
- [ ] Text-to-speech integration
- [ ] Voice conversation simulation
- [ ] Silence and interruption testing
- [ ] Latency measurement
- [ ] Failure recovery evaluation

### Phase 6 — Developer Experience

- [ ] Evaluation dashboard
- [ ] Advanced reporting
- [ ] Docker support
- [ ] Continuous integration
- [ ] Comprehensive CLI
- [ ] Contributor documentation

## Project Status

CallBench is under active development.

The current implementation evaluates structured agent responses using deterministic rules. Live conversational simulation, audio processing and LLM-based behavioural evaluation are planned capabilities and are not yet implemented.

## Contributing

Feedback, feature suggestions and contributions are welcome.

Potential contribution areas include evaluation strategies, scenario design, automated testing, conversational AI simulation and developer tooling.

For substantial changes, consider opening an issue to discuss the proposed implementation before submitting a pull request.

## Author

**Sambhavi Pandey**

GitHub: [@sambhavipandey15](https://github.com/sambhavipandey15)

---

Building reliable conversational AI through reproducible testing, structured evaluation and measurable performance.