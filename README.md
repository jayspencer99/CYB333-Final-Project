Automated Password Strength Checker
Project Overview
The Automated Password Strength Checker is a Python-based cybersecurity automation tool designed to evaluate password strength and help users understand how to improve their password security.

The program automatically analyzes passwords using several security factors, including password length, uppercase and lowercase letters, numbers, special characters, commonly used passwords, repeated characters, and predictable patterns.

After analyzing a password, the program assigns a security rating of Weak, Medium, or Strong. It also provides recommendations to help users create stronger and more secure passwords.

This project demonstrates how Python programming can automate a basic cybersecurity task and promote better password security practices.

Project Objectives-
The main objectives of this project are:

Automate the evaluation of password strength.
Identify common password weaknesses.
Detect repeated characters and predictable patterns.
Evaluate the use of different character types.
Provide instant feedback and recommendations.
Demonstrate the practical application of Python in cybersecurity automation.
Encourage users to create longer and more secure passwords.

Features-
1. Password Length Evaluation:
Checks whether a password meets recommended length thresholds.

2. Character Variety Analysis:
Checks whether passwords contain:

Uppercase letters (A-Z)
Lowercase letters (a-z)
Numbers (0-9)
Special characters (!, @, #, $, etc.)
3. Common Password Detection:
Identifies passwords included in a predefined list of commonly used passwords.

4. Repeated Character Detection:
Identifies repeated characters, such as "aaa" or "111".

5. Predictable Pattern Detection:
Identifies predictable sequences such as:

1234
abcd
qwerty
password
6. Password Strength Rating-
Assigns one of three ratings:

Weak
Medium
Strong
7. Security Recommendations:
Provides suggestions for improving passwords based on identified weaknesses.

Prerequisites-
Before running this project, make sure you have:

Python 3.8 or newer installed.
A code editor such as Visual Studio Code, PyCharm, or IDLE.
Access to a terminal or command prompt.
Git and a GitHub account if you want to upload the project.

Installation Instructions-
Step 1: Clone the Repository
Open your terminal and enter:

bash
git clone https://github.com/YOUR-USERNAME/Automated-Password-Strength-Checker.git
Step 2: Navigate to the Project Folder

bash
cd Automated-Password-Strength-Checker
Step 3: Run the Program

bash
python password_checker.py
On some systems, use:

bash
python3 password_checker.py
Step 4: Enter a Password
When prompted, enter a password for evaluation.

The program will analyze the password and display:

Password length
Security score
Strength rating
Identified weaknesses
Recommendations for improvement

Dependencies-
This project uses Python standard library modules:

re: Performs regular expression pattern matching.
string: Provides punctuation characters for special-character detection.
getpass: Allows password input without displaying the password in the terminal.
No third-party Python packages are required.

Project Limitations-
The common-password list is limited to predefined examples.
The scoring system is a simplified educational model.
The program does not check passwords against external breach databases.
The program does not estimate real-world password-cracking time.
Password strength ratings are educational indicators rather than guarantees of security.
Security and Privacy
The program uses getpass to hide password input in supported terminals.

Passwords are not intentionally saved to files or transmitted over a network.

Users should avoid entering real account passwords into experimental or untrusted password-checking applications.

Author-
Jay Spencer National University Cybersecurity Project

License-
This project is intended for educational purposes and cybersecurity awareness.
