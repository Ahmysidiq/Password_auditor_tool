# Password Auditor Tool

A Python-based cybersecurity tool that evaluates password strength and promotes credential hygiene through real-time scoring and security recommendations.

## Features

* Password length analysis
* Uppercase and lowercase detection
* Number validation
* Special character validation
* Common password detection
* Keyboard pattern detection
* Repeated character detection
* Security score calculation (0–100)
* Password strength classification
* Actionable security recommendations

## Technologies Used

* Python 3
* Regular Expressions (re)

## Example Output

Score: 85/100

Rating: Strong

Recommendations:

* Avoid predictable keyboard patterns.
* Increase password length for better entropy.

## Learning Outcomes

This project helped reinforce:

* Secure password practices
* Credential hygiene concepts
* Input validation
* Pattern matching with Regular Expressions
* Cybersecurity-focused software development

## Password Blacklist Support

The tool loads commonly used passwords from an external
`common_passwords.txt` file, allowing easy maintenance
and expansion of the password blacklist without modifying
the application source code.

## Future Improvements

* GUI version using Tkinter
* Web dashboard using Flask or Streamlit
* Integration with Have I Been Pwned API
* Password entropy calculations
* Password breach detection

## Author

Ahmed Abubakar
Aspiring Cybersecurity Professional
