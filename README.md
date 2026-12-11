# SCD Group 5 | Yatzy Refactoring

## Project Overview

This project is part of the Software Construction and Development (SCD) course assignment.

The objective is to refactor an existing legacy Python implementation of the Yatzy game while preserving its existing external behavior.

The project focuses on improving code quality, maintainability, and object-oriented design using established refactoring techniques and Git/GitHub version control practices.

## Repository Information

- **Project:** Yatzy Refactoring
- **Course:** Software Construction and Development (SCD)
- **Group:** 5
- **Language:** Python
- **Source:** [Yatzy Refactoring Kata](https://github.com/CSDT-ECI/Yatzy-Refactoring-Kata)
- **Repository:** https://github.com/the-curiouscoder/SCD-Group-5-Refactoring

## Group Members

| # | Name | Roll Number |
|---|---|---|
| 1 | Ahsan Luqman | SWEN241102061 |
| 2 | Muhammad Imran | SWEN241102006 |
| 3 | Hamza Abrar | SWEN241102055 |
| 4 | M. Shahzaib | SWEN241102004 |
| 5 | Ali Hassan | SWEN241102024 |
| 6 | Rafaqat Ali | SWEN241102011 |
| 7 | Abdullah Azhar | SWEN241102010 |
| 8 | Gullraiz Haider | SWEN241102009 |

## Project Structure

```text
SCD-Group-5-Refactoring/
│
├── python/
│   ├── yatzy.py
│   ├── test_yatzy.py
│   └── .gitignore
│
├── docs/
│   ├── baseline-analysis.md
│   └── design-model.png
│
└── README.md
```

*Note: The docs directory and its files will be added during the assignment.*

## Technologies Used

- Python
- Pytest
- Git
- GitHub

## Setup and Installation

1. Clone the repository:

```bash
git clone https://github.com/the-curiouscoder/SCD-Group-5-Refactoring.git
```

2. Navigate to the Python directory:

```bash
cd SCD-Group-5-Refactoring/python
```

3. Install pytest:

```bash
python -m pip install pytest
```

## Running Tests

Execute the following command:

```bash
python -m pytest -v
```

## Git Workflow

The project follows a structured Git branching workflow:

- **main:** Stable and release-ready code.
- **develop:** Integration branch for completed refactorings.
- **feature branches:** Individual branches for separate refactoring tasks.

All changes intended for protected branches are submitted through Pull Requests.

## Refactoring Objectives

- Identify and address existing code smells.
- Reduce duplicated code.
- Improve method readability and organization.
- Apply Fowler's refactoring techniques.
- Preserve existing external behavior through characterization tests.
- Improve object-oriented design.

## Changelog

### Version 1.0.0
- To be updated after completion of the refactoring assignment.

## License

This project is developed for academic purposes as part of the SCD course assignment.