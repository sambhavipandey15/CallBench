
# CallBench

A configurable testing and evaluation framework for conversational AI agents, designed to evolve into comprehensive voice AI testing infrastructure.

![Version](https://img.shields.io/badge/version-0.2.0-blue)
![Tests](https://img.shields.io/badge/tests-38%20passing-brightgreen)
![Dependencies](https://img.shields.io/badge/dependencies-standard%20library-blue)
![Status](https://img.shields.io/badge/status-active%20development-orange)

## Overview

CallBench enables developers to systematically evaluate structured agent outputs against predefined requirements using reproducible test scenarios, configurable comparison strategies, and structured evaluation reports.

It addresses common conversational AI reliability problems, including incorrect information collection, missing attributes, incomplete responses, and inconsistent structured outputs.

## Features

- Configuration-driven evaluation engine
- External JSON scenario definitions
- Command-line scenario selection
- Domain-independent evaluation
- Configurable comparison strategies
- Field-level and test-level verdicts
- Missing and null value detection
- Structured failure explanations
- Suite-level evaluation metrics
- Configuration validation and exception handling
- 38 passing automated unit and integration tests
- Zero external runtime dependencies

## Architecture

```mermaid
flowchart TD
    A[Developer CLI] --> B[Scenario Loader]
    B --> C[Configuration Validation]
    C --> D[Test Suite Runner]
    D --> E[Individual Test Runner]
    E --> F[Field Evaluator]
    F --> G[Comparison Engine]
    G --> H[Structured Field Results]
    H --> I[Test Verdict]
    I --> J[Aggregated Evaluation Report]
```

| Module | Responsibility |
|---|---|
| main.py | CLI, application orchestration and reporting |
| scenario_loader.py | JSON loading and structural validation |
| runner.py | Configuration validation and test execution |
| evaluator.py | Field-level evaluation and structured results |
| comparators.py | Configurable comparison strategies |

## Getting Started

The current implementation uses Python's standard library and requires no additional package installation.

Development and testing have been performed using Python 3.14.

```bash
git clone https://github.com/sambhavipandey15/CallBench.git
cd CallBench
```

### Run the default scenario

```bash
python3 main.py
```

### Run a custom scenario

```bash
python3 main.py --scenario scenarios/customer_support.json
```

### Display available CLI options

```bash
python3 main.py --help
```

## Scenario Configuration

A scenario defines ground truth, required fields, optional evaluation rules, and agent outputs.

```json
{
    "ground_truth": {
        "name": "Rahul",
        "salary": 18
    },
    "fields": ["name", "salary"],
    "evaluation_rules": {
        "name": {
            "type": "case_insensitive"
        },
        "salary": {
            "type": "numeric_tolerance",
            "tolerance": 0.5
        }
    },
    "test_cases": [
        {
            "name": "Acceptable Variation",
            "agent_output": {
                "name": "rahul",
                "salary": 18.2
            }
        }
    ]
}
```

The example passes because the name comparison ignores capitalization and the salary difference falls within the configured tolerance.

## Comparison Strategies

| Strategy | Behaviour |
|---|---|
| exact_match | Compares values using Python equality |
| case_insensitive | Compares strings without capitalization differences |
| numeric_tolerance | Accepts numerical differences within a specified tolerance |

Exact matching is the default for fields without an explicitly configured rule.

Invalid comparison strategies, incompatible ground-truth types and invalid tolerances are rejected as configuration errors.

## Included Scenarios

| Scenario | Tests | Expected agent pass rate |
|---|---:|---:|
| Recruitment | 5 | 20.00% |
| Customer support | 3 | 33.33% |
| Flexible recruitment | 4 | 50.00% |

These scenarios intentionally contain incorrect and incomplete agent outputs to demonstrate failure detection.

## Evaluation Report

Each field evaluation returns structured information.

```json
{
    "status": "FAIL",
    "expected": 18,
    "actual": 25,
    "reason": "Expected 18, but agent returned 25"
}
```

A test case passes only when every required field passes.

Example suite summary:

```text
--- CALLBENCH SUMMARY ---
Total tests: 4
Passed: 2
Failed: 2
Pass rate: 50.00%
```

Agent evaluation pass rates are distinct from automated software test pass rates.

## Project Structure

```text
CallBench/
├── main.py
├── scenario_loader.py
├── runner.py
├── evaluator.py
├── comparators.py
├── scenarios/
│   ├── recruitment.json
│   ├── customer_support.json
│   └── flexible_recruitment.json
├── test_evaluator.py
├── test_runner.py
├── test_validation.py
├── test_scenario_loader.py
├── test_comparators.py
├── test_cli.py
└── README.md
```

## Automated Testing

```bash
python3 -m unittest discover -v
```

Current test suite:

| Test module | Tests |
|---|---:|
| Evaluator | 4 |
| Runner | 5 |
| Input validation | 9 |
| Scenario loader | 5 |
| Comparators and rule integration | 11 |
| CLI integration | 4 |
| Total | 38 |

Tests cover correct and incorrect values, missing fields, null values, invalid configurations, numerical boundaries, scenario loading, configurable rules, and command-line execution.

## Engineering Principles

- Deterministic evaluation where possible
- Separation of concerns
- Configuration-driven architecture
- Backward compatibility
- Defensive programming
- Modular and reusable evaluation components
- Automated regression testing
- Explainable evaluation results

## Development Roadmap

### Core Evaluation Engine — Completed

- [x] Field-level evaluation
- [x] Multi-test execution
- [x] Structured evaluation reports
- [x] Input validation
- [x] Automated unit tests

### Configurable Evaluation Framework — Completed

- [x] External JSON configurations
- [x] Scenario loader and exception handling
- [x] Command-line scenario selection
- [x] Multi-domain scenario support
- [x] Configurable comparison strategies
- [x] Rule validation
- [x] CLI integration tests

### Conversational Simulation — Next

- [ ] Simulated caller personas
- [ ] Agent adapters
- [ ] LLM integration
- [ ] Multi-turn conversation orchestration
- [ ] Conversation state and recording
- [ ] Termination conditions and timeouts
- [ ] Behavioural evaluation

### Backend Infrastructure

- [ ] FastAPI
- [ ] PostgreSQL persistence
- [ ] REST API endpoints
- [ ] Test execution history

### Voice AI Evaluation

- [ ] Speech-to-text and text-to-speech
- [ ] Audio-based agent interaction
- [ ] Interruption and silence testing
- [ ] Response latency measurement
- [ ] Failure recovery evaluation

### Developer Experience

- [ ] Evaluation dashboard
- [ ] Improved CLI error reporting
- [ ] Docker
- [ ] Continuous integration
- [ ] Packaging and licensing
- [ ] Contributor documentation

## Current Limitations

CallBench currently evaluates supplied structured agent outputs. Live conversational simulation, audio interaction, and semantic LLM-based evaluation are planned but not yet implemented.

The available comparison strategies are deterministic and do not infer semantic equivalence.

Invalid CLI configurations may currently produce Python exception tracebacks.

## Contributing

CallBench is under active development. Feedback, feature suggestions, and reproducible bug reports are welcome.

## Author

**Sambhavi Pandey**

GitHub: [@sambhavipandey15](https://github.com/sambhavipandey15)
