# Django SMS Sender
A web app that sends SMS to Philippine mobile numbers using textbee.

## Member and Responsibilities
Cindy: setup, interface, validation, SMS integration, testing, documentation

## Features
- SMS form with input validation
- Success and error messages
- Character counter (160)
- Message history

## Technologies
Python, Django, HTML, CSS, JavaScript, SQLite, requests, python-dotenv, textbee

## Setup
1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your own values
5. `python manage.py migrate`
6. `python manage.py runserver`

## SMS Provider Setup
1. Create an account at textbee.dev
2. Install the app on an Android phone and allow SMS permission
3. Create an API key and put it in `.env`

## Testing Results
| Test case | Result |
|---|---|
| Valid number and message | Passed: message submitted to textbee |
| Empty phone number | Passed: form asked to fill out the field |
| Empty message | Passed: form asked to fill out the field |
| Invalid number | Passed: showed the correct number format |
| Wrong API key | Passed: showed "Invalid API credentials. |
| No internet | Passed: showed "Cannot reach the SMS provider. |

## Known Limitations
- Delivery status is not tracked
- Needs a linked Android phone with load and internet
- textbee free plan: 50 messages a day, 300 a month