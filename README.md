<div align="center">

![Python Fundamentals — ALEDEV](python-header.svg)

[![CI](https://github.com/alejandrodevstudio-cyber/python-fundamentals/actions/workflows/ci.yml/badge.svg)](https://github.com/alejandrodevstudio-cyber/python-fundamentals/actions)
![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-334-55E6E2?style=flat-square)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard_Library-FFD43B?style=flat-square)

</div>

**Release: v1.1.0**

## 01 / Overview

An educational software engineering portfolio covering Python fundamentals, data structures, algorithms, testing and five command-line applications. Built through AI-assisted implementation, independent learning exercises and manual verification. The material is also a roadmap for continued study; implementation does not imply independent mastery of every topic.

## 02 / Quick start

Targets Python 3.11, 3.12 and 3.13 (local validation on Windows 3.12 and reconstructed sources on 3.13). No third-party dependencies.

```bash
git clone https://github.com/alejandrodevstudio-cyber/python-fundamentals.git
cd python-fundamentals
python -m unittest discover -s tests -v
```

On Windows, use `py` in place of `python` if necessary.

## 03 / Practical applications

Run from the repository root.

| Application | Example | Expected result |
|---|---|---|
| Financial Tracker | `python -m projects.financial_tracker --income 2500 --expense 850 --expense 300` | Balance: 1350.00 |
| Inventory Manager | `python -m projects.inventory_manager --add Laptop 20 --remove Laptop 5` | 15 units |
| Data Analytics Engine | `python -m projects.data_analytics_engine projects/sample_sales.csv sales` | Count 3, median 120 |
| File Automation Toolkit | `python -m projects.file_automation_toolkit projects` | Preview only; no files moved |
| Task Management System | `python -m projects.task_management_system tasks.local.json add Study` | Saved task |

Use a dedicated disposable JSON file for task examples. See [application guide](projects/README.md) for limitations and additional commands.

## 04 / Curriculum

| Module | Topic |
|---|---|
| 01 | Variables and Data Types |
| 02 | Operators and Expressions |
| 03 | Conditional Statements |
| 04 | Loops |
| 05 | Functions |
| 06 | Strings |
| 07 | Lists |
| 08 | Tuples |
| 09 | Dictionaries |
| 10 | Sets |
| 11 | Enumerate and Zip |
| 12 | Lambda, Map and Filter |
| 13 | Comprehensions |
| 14 | Exception Handling |
| 15 | File Handling |
| 16 | Object-Oriented Programming |
| 17 | Algorithms |
| 18 | Data Structures |
| 19 | Automated Testing |
| 20 | Practical Applications |

## 05 / Architecture

```text
src/          Reusable Python implementations
exercises/    Practice prompts
solutions/    Reference solutions
notes/        Technical learning notes
projects/     Five command-line applications and sample data
tests/        unittest suites
docs/         Architecture, testing and development notes
.github/      Continuous integration configuration
```

## 06 / Validation

- 334 automated tests passed locally, including 12 new regression tests and five subprocess CLI tests.
- All Python source, exercise, solution, project and test files compile successfully.
- GitHub Actions is configured for Python 3.11, 3.12 and 3.13; see the live CI status above.
- Tests cover normal inputs, selected boundaries, exceptions and file persistence. No complete coverage or production-readiness claim is made.

## 07 / Engineering documentation

- [Architecture](docs/architecture.md)
- [Testing strategy](docs/testing-strategy.md)
- [AI-assisted development](docs/ai-assisted-workflow.md)
- [Limitations](docs/limitations.md)
- [Changelog](CHANGELOG.md)

---

<div align="center">

**ALEDEV / DEVELOPER STUDIO**

*Build. Understand. Validate. Improve.*

[Developer portfolio](https://github.com/alejandrodevstudio-cyber)

</div>
