# World Cup Simulator

## Project Description

World Cup Simulator is a web application that allows users to create accounts, log in, view football teams, and make predictions for a World Cup tournament.

Users can select winners in the quarterfinals, semifinals, and final. Their tournament predictions can be saved to an SQLite database.

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS
- Bootstrap 5
- JavaScript
- Jinja Templates
- API-Football (External Web API)

## Features

- Home page with project information.
- Tournament bracket with seven matches.
- Interactive winner selection.
- Save tournament predictions to SQLite.
- User registration and login.
- Password hashing.
- User dashboard.
- Football team information from API-Football.
- Teams page displaying database records.

## Database

The application uses SQLite to store information.

The database contains the following tables:

- Users
- Teams
- Brackets
- Fixtures
- Predictions

These tables use primary keys and foreign keys to establish relationships between records.

## Installation and Setup

1. Install Python.
2. Download or extract the project folder.
3. Open the project folder in a terminal.
4. Create a virtual environment:

   `py -m venv venv`

5. Activate the virtual environment:

   `venv\Scripts\activate`

6. Install the required packages:

   `pip install -r requirements.txt`

7. Configure your API-Football key in `api.py`.

8. Run the application:

   `py app.py`

9. Open your browser and visit:

   `http://127.0.0.1:5000/`

## How to Use

1. Open the Home page.
2. Register for an account.
3. Log in using your account.
4. Visit the Tournament Bracket page.
5. Select winners for all seven matches.
6. Click Save My Predictions.
7. Visit the Teams page to view teams stored in the database.
8. Visit the API Teams page to view football team information from the external API.
9. Log out when finished.

## External API

This project uses API-Football to retrieve football team information, including team names, countries, and logos.

## Author
Mohammed Khan

## Video link
https://owlssouthernct.sharepoint.com/sites/TMSMohammedKhan/_layouts/15/stream.aspx?id=%2Fsites%2FTMSMohammedKhan%2FShared%20Documents%2FTMS%2FRecordings%2FMeeting%20in%20TMS%2D20261213%5F200959%2DMeeting%20Recording%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2Efacc0a01%2Daf86%2D4b02%2D9cce%2Dd1dae7b950f1&share=cQpHxPjYlEmzQYIM%2DQMuwE0WEgUBsPqwnsGTnc7a0S0cyabqWw
https://owlssouthernct.sharepoint.com/sites/TMSMohammedKhan/_layouts/15/stream.aspx?id=%2Fsites%2FTMSMohammedKhan%2FShared%20Documents%2FTMS%2FRecordings%2FMeeting%20in%20TMS%2D20261213%5F220420%2DMeeting%20Recording%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E1775ea74%2D6737%2D41d8%2D820b%2D3bd7a3565871&share=cQp86NsPVmS7SKMWuTCo1yQIEgUBZgtT%2DIHaMDeMdcOivTi22g
CSC 235 Web Development Project
