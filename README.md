# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers (FR-001).",
      "The system shall perform subtraction of two floating-point numbers (FR-002).",
      "The system shall perform multiplication of two floating-point numbers (FR-003).",
      "The system shall perform division of two floating-point numbers (FR-004).",
      "The system shall maintain the current calculation result (FR-005).",
      "The system shall provide functionality to reset the calculator state (FR-006).",
      "The system shall display a menu with available operations (FR-007).",
      "The system shall handle user menu selection and number input (FR-008).",
      "The system shall execute selected operations and display results (FR-009).",
      "The system shall manage application startup and termination (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second (Performance).",
      "Application shall not exceed 50MB of RAM (Performance).",
      "Application shall start within 3 seconds (Performance).",
      "System shall handle all input errors gracefully without crashing (Reliability).",
      "Arithmetic operations shall maintain floating-point precision (Reliability).",
      "System shall continue operation after handling errors (Reliability).",
      "Menu options shall be clearly labeled and numbered (Usability).",
      "System shall provide immediate feedback for all user actions (Usability).",
      "Error messages shall be clear and informative (Usability).",
      "Users shall be able to return to main menu after each operation (Usability).",
      "Application shall follow object-oriented design principles (Maintainability).",
      "Business logic shall be separated from user interface (Maintainability).",
      "Code shall include appropriate comments and documentation (Maintainability)."
    ],
    "constraints": [
      "The Calculator Application is a standalone console application that operates independently without external dependencies or network connectivity requirements.",
      "The application platform must be cross-platform (Windows, macOS, Linux).",
      "The runtime environment must be Python 3.x.",
      "The interface must be a command-line terminal/console.",
      "Application is limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "aggregation",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "displayWelcomeMessage()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 4,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return currentResult"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu(currentResult)"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectMenuOption(\"1\") (Addition)"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter first number:\")"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(5.0)"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter second number:\")"
        },
        {
          "order": 10,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(3.0)"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(5.0, 3.0)"
        },
        {
          "order": 12,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return 8.0"
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "displayOperationResult(\"5.0 + 3.0 = 8.0\")"
        },
        {
          "order": 14,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 15,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return 8.0"
        },
        {
          "order": 16,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu(8.0)"
        },
        {
          "order": 17,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectMenuOption(\"6\") (Exit)"
        },
        {
          "order": 18,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "displayGoodbyeMessage()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "User"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Start Application",
            "alias": "UC_START"
          },
          {
            "name": "View Menu and Result",
            "alias": "UC_VIEW_MENU"
          },
          {
            "name": "Enter Operation Choice",
            "alias": "UC_ENTER_CHOICE"
          },
          {
            "name": "Enter Numbers for Calculation",
            "alias": "UC_ENTER_NUMS"
          },
          {
            "name": "Add Numbers",
            "alias": "UC_ADD"
          },
          {
            "name": "Subtract Numbers",
            "alias": "UC_SUBTRACT"
          },
          {
            "name": "Multiply Numbers",
            "alias": "UC_MULTIPLY"
          },
          {
            "name": "Divide Numbers",
            "alias": "UC_DIVIDE"
          },
          {
            "name": "Clear Result",
            "alias": "UC_CLEAR"
          },
          {
            "name": "Exit Application",
            "alias": "UC_EXIT"
          }
        ]
      },
      "associations": [
        {
          "from": "User",
          "to": "UC_START"
        },
        {
          "from": "User",
          "to": "UC_VIEW_MENU"
        },
        {
          "from": "User",
          "to": "UC_ENTER_CHOICE"
        },
        {
          "from": "User",
          "to": "UC_ENTER_NUMS"
        },
        {
          "from": "User",
          "to": "UC_ADD"
        },
        {
          "from": "User",
          "to": "UC_SUBTRACT"
        },
        {
          "from": "User",
          "to": "UC_MULTIPLY"
        },
        {
          "from": "User",
          "to": "UC_DIVIDE"
        },
        {
          "from": "User",
          "to": "UC_CLEAR"
        },
        {
          "from": "User",
          "to": "UC_EXIT"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-ec8357aa/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-ec8357aa/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
