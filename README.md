# Security Checkup
#### Video Demo: https://youtu.be/hvUWU7D5v3k
#### Description:

Security Checkup is a Flask web application that makes basic online safety awareness simple and practical.

## Overview

People often reuse weak or leaked passwords and may fall for phishing messages. This project is aimed at everyday internet users, especially beginners, and combines a password breach checker with a short phishing quiz. Both are reached from the navigation links at the top of every page.

## Password Breach Checker

The home page has a form for entering a test password, along with tips for creating stronger passwords. The password must be at least 8 characters long; shorter entries get a message saying so.

The Flask backend hashes the password with SHA-1 and sends only the first five characters of the uppercase hash to the [Pwned Passwords](https://haveibeenpwned.com/Passwords) range endpoint. The API returns the endings of hashes that share that prefix, each with a count. The app compares the rest of the hash against this list on the server. If there is a match, it shows how many times the password appeared in breaches and suggests changing it. Otherwise, it says the password was not found in known breaches.

The request has a 5-second timeout. A password that is not found is not necessarily strong or safe.

## Phishing Quiz

The quiz has five sample messages, each with a sender, subject and body. For each one, the user chooses **Phishing** or **Safe**.

JavaScript sends the question ID and the choice to the `/check-answer` route. The server replies with whether the choice is correct and why. The page then shows the explanation, turns the selected button green or red, updates the score and disables both buttons for that question. The **Try again** link restarts the quiz.

The explanations point out warning signs or signs of a safe message, such as a lookalike domain (`paypa1` instead of `paypal`), pressure to act quickly, or a request for payment.

## Project Structure

```text
project/
├── README.md
├── app.py
├── questions.py
├── requirements.txt
├── static/
│   └── style.css
└── templates/
    ├── layout.html
    ├── index.html
    ├── check.html
    └── quiz.html
```

| File | Purpose |
| --- | --- |
| `app.py` | Flask routes, password breach checking and quiz answer checking. |
| `questions.py` | The five quiz questions, answers and explanations. |
| `requirements.txt` | Python packages needed to run the app. |
| `templates/layout.html` | Shared page layout, title and navigation. |
| `templates/index.html` | Password form, password tips and quiz link. |
| `templates/check.html` | Shows the password check result. |
| `templates/quiz.html` | Quiz cards, score and the JavaScript for feedback. |
| `static/style.css` | Page styling, cards, buttons and feedback colours. |

## Design Choices

- **Flask:** A lightweight framework that suits a small app with a few routes and HTML templates.
- **Separate question file:** Keeping the questions in `questions.py` means new ones can be added without changing the routes or the quiz page.
- **Server-side answer checking:** The answers are not written into the quiz page before the user chooses.
- **Instant feedback:** JavaScript updates the quiz without reloading the page.
- **Password handling:** The password is sent to the Flask server for hashing, but only the five-character hash prefix goes to the external API. The source code does not save or log passwords.

## How to Run

Open a terminal in the project folder. Python and pip are required.

```bash
pip install -r requirements.txt
flask run
```

Open the local address shown in the terminal. An internet connection is required for password breach checks.

## Challenges

- Using an external breach-checking API while limiting the password information sent to it.
- Connecting the quiz page to server-side answer checking and updating the score without refreshing.

## Future Improvements

- Show a friendly message when the API times out or cannot be reached.
- Add more varied quiz examples and track progress across attempts.

## AI Use

I used Claude to help design the web pages (such as the colour palette), debug the code, and write and format this README.