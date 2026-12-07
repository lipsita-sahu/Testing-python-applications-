# Student Record Management System – Automated Testing

## 1. Project Description

The Student Record Management System is a Python-based application developed to manage student information through basic CRUD operations (Create, Read, Update and Delete).

The project demonstrates automated software testing using pytest and follows Test-Driven Development (TDD) principles. It includes unit tests, integration tests, input validation and exception handling to verify the correctness and reliability of the application.

## 2. Features

- Add student records using unique student IDs.
- Retrieve student details using student IDs.
- Update student names and marks.
- Delete existing student records.
- Display all stored student records.
- Validate student IDs, names and marks.
- Handle duplicate records and invalid operations.

## 3. Technologies Used

- Python
- pytest
- Visual Studio Code
- Git and GitHub

## 4. Project Structure

```text
week3-automated-testing/
│
├── student_manager.py
├── tests/
│   └── test_student_manager.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 5. Installation and Setup

Clone or download the project repository.

Create a virtual environment:

`python3 -m venv venv`

Activate the environment:

`source venv/bin/activate`

Install the dependencies:

`pip install -r requirements.txt`

## 6. Running the Tests

Execute the following command from the project root directory:

`pytest -v`

The command discovers and executes the automated test cases and displays their individual results.

## 7. Testing Methodology

The project follows the RED-GREEN-REFACTOR approach of Test-Driven Development.

- RED: Test cases were written before implementation and initially failed.
- GREEN: The application functionality was implemented to satisfy the test cases.
- REFACTOR: The source code was reviewed and improved while preserving existing functionality.

The test suite includes unit tests, integration tests, edge-case tests and exception-handling tests.

## 8. Test Coverage

The automated tests verify student creation, retrieval, updating, deletion, listing, duplicate ID prevention, invalid student information and missing-record handling.

Additional tests validate update operations and ensure that unchanged student fields retain their original values.

## 9. Data Storage

The application uses an in-memory Python dictionary to store student records during execution. No external dataset or database is required.

