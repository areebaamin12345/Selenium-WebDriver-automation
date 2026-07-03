# Selenium Login Page Testing using Python

## Overview

This project demonstrates automated testing of a Login Page using **Selenium WebDriver** and **Python**.

The objective is to automate different login scenarios, validate expected outcomes, and understand the basics of Software Quality Assurance (SQA) through browser automation.

This project was developed as part of the **Software Quality Assurance** course.

---

## Features

- Automated Login Testing
- Valid Login Verification
- Invalid Login Verification
- Empty Field Validation
- Browser Automation using Selenium
- Test Result Validation (PASS / FAIL)
- Execution Screenshots
- Complete Documentation

---

## Technologies Used

- Python 3
- Selenium WebDriver
- Google Chrome
- ChromeDriver

---

## Project Structure

```
Selenium_Login_Testing/
│
├── login.html
├── test.py
├── chromedriver.exe
├── Screenshots/
├── Demo/
└── README.md
```

---

## Test Cases

| Test Case | Email | Password | Expected Result |
|------------|------------------|-----------|----------------|
| TC-01 | test@example.com | 123456 | Success |
| TC-02 | wrong@email.com | 123456 | Fail |
| TC-03 | test@example.com | 000000 | Fail |
| TC-04 | Empty | Empty | Fail |

---

## How to Run

### Clone Repository

```bash
git clone https://github.com/yourusername/repository-name.git
```

### Install Selenium

```bash
pip install selenium
```

### Run the Test

```bash
python test.py
```

---

## Project Workflow

1. Launch Chrome Browser
2. Open Login Page
3. Enter Credentials
4. Click Login
5. Validate Result
6. Display PASS or FAIL
7. Close Browser

---

## Learning Outcomes

Through this project, the following concepts were explored:

- Selenium WebDriver
- Browser Automation
- Functional Testing
- Regression Testing
- Automated Test Cases
- Browser Element Identification
- Python Scripting
- Software Quality Assurance

---

## Screenshots

Execution screenshots are available inside the **Screenshots** folder.

---

## Documentation

The repository also contains a detailed report covering:

- Selenium Overview
- Installation Guide
- Features
- Advantages
- Limitations
- Real-life Applications
- Comparison with Other Automation Tools
- Test Cases
- Execution Results

---

## Future Improvements

- Implement Page Object Model (POM)
- Use PyTest framework
- Generate HTML Reports
- Integrate with GitHub Actions
- Add Cross-Browser Testing
- Implement Data-Driven Testing
- Add Screenshot Capture on Failure

---



Bachelor of Science in Computer Science

Software Quality Assurance Project
