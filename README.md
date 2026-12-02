# CallBench

CallBench is a Python-based testing and evaluation system for conversational AI agents.

The project is designed to evaluate whether an AI agent correctly collects required structured information during a conversation and compare the collected values against predefined ground truth.

## Current V0 Features

- Define expected ground-truth attributes
- Evaluate agent output field by field
- Detect missing required fields
- Detect fields with missing values
- Compare expected and actual values
- Produce PASS/FAIL results with failure reasons
- Run multiple predefined test cases
- Produce an overall test result

## Example

A test can define expected information such as:

- candidate name
- years of experience
- expected salary

CallBench then compares the agent's collected output against these expected values and reports whether each field passes or fails.

## Project Structure

`main.py`  
Defines test data, executes evaluations, and runs test cases.

`evaluator.py`  
Contains deterministic evaluation logic for comparing agent output with ground truth.

## Why CallBench?

Conversational AI systems can miss information, collect incorrect values, or silently make assumptions.

CallBench is being developed as a repeatable testing framework for evaluating these systems against known requirements instead of relying only on manual testing.

## Current Status

V0 implements deterministic structured evaluation.

Planned development includes:

- multi-test execution
- conversation transcript recording
- configurable test definitions
- termination-condition evaluation
- simulated caller scenarios
- API-based execution
- automated evaluation reports

## Technology

- Python
- Deterministic validation and evaluation logic

## Development

This project is under active development.
