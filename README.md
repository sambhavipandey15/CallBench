
# CallBench

An open-source testing and evaluation framework for conversational AI and voice agents.

CallBench aims to help developers systematically evaluate agent correctness, information collection, reliability, and conversational behaviour.

## Current Version — V0

V0 provides a deterministic evaluation engine for structured agent outputs.

### Features

- Field-level correctness evaluation
- Missing and null value detection
- Multi-test execution
- Structured PASS/FAIL reports
- Expected and actual value comparison
- Failure explanations
- Suite-level execution statistics
- Input validation and exception handling
- 18 automated unit tests

## Architecture

    main.py
        |
        v
    runner.py
        |
        v
    evaluator.py

- main.py: Test configuration and report presentation.
- runner.py: Individual test and test suite execution.
- evaluator.py: Deterministic field-level evaluation.

## Requirements

- Python 3.9 or later
- No external dependencies for V0

## Usage

From the project directory, run:

    python3 main.py

### Example Output

    --- CALLBENCH SUMMARY ---
    Total tests: 5
    Passed: 1
    Failed: 4
    Pass rate: 20.00%

The demonstration intentionally includes incorrect and incomplete agent responses to verify failure detection.

## Automated Testing

Run all automated tests:

    python3 -m unittest discover -v

Test modules:

- test_evaluator.py
- test_runner.py
- test_validation.py

## Engineering Principles

- Separation of concerns
- Deterministic evaluation where possible
- Reusable components
- Explicit failure reporting
- Defensive input validation
- Automated regression testing

## Current Limitations

- Test scenarios are defined in Python.
- Agent outputs are manually supplied.
- Live conversations and audio are not yet supported.
- Evaluation currently uses Python value equality.

## Roadmap

- [x] Deterministic evaluation engine
- [x] Multi-test runner
- [x] Structured execution reports
- [x] Input validation
- [x] Automated unit testing
- [ ] JSON-based test scenarios
- [ ] Configurable evaluation rules
- [ ] Simulated conversations
- [ ] LLM integration
- [ ] REST API
- [ ] PostgreSQL persistence
- [ ] Voice agent integration
- [ ] Evaluation dashboard
- [ ] Docker and CI/CD
- [ ] Open-source packaging and licensing

## Project Status

Under active development.
