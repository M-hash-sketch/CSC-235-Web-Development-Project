import sqlite3
from flask import Flask, render_template, request, redirect, session, flash, jsonify
from database import create_tables, check_tables, get_connection
from werkzeug.security import generate_password_hash, check_password_hash
from api import get_teams

app = Flask(__name__)

app.secret_key = "dev_secret_key"

# Initialize the existing database
create_tables()
check_tables()


# -------------------------------
# HOME PAGE
# -------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------
# TOURNAMENT BRACKET
# -------------------------------

@app.route("/bracket")
def tournament_bracket():
    return render_template("bracket.html")


# -------------------------------
# REGISTER
# -------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        password_hash = generate_password_hash(password)

        connection = get_connection()

        try:
            connection.execute(
                "INSERT INTO Users (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )

            connection.commit()

            flash("Account created. Please log in.")
            return redirect("/login")

        except sqlite3.IntegrityError:
            flash("Username already exists.")

        finally:
            connection.close()

    return render_template("register.html")


# -------------------------------
# LOGIN
# -------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        connection = get_connection()

        user = connection.execute(
            "SELECT * FROM Users WHERE username = ?",
            (username,)
        ).fetchone()

        connection.close()

        if user and check_password_hash(user["password_hash"], password):

            session["user_id"] = user["user_id"]
            session["username"] = user["username"]

            flash("You are now logged in.")

            return redirect("/dashboard")

        else:
            flash("Invalid username or password.")

    return render_template("login.html")


# -------------------------------
# PROTECTED DASHBOARD
# -------------------------------

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        flash("Please log in first.")
        return redirect("/login")

    return render_template("user_dashboard.html")


# -------------------------------
# LOGOUT
# -------------------------------

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.")

    return redirect("/")

# -------------------------------
# TEAMS
# -------------------------------
@app.route("/teams")
def teams():

    connection = get_connection()

    teams = connection.execute(
        "SELECT * FROM Teams ORDER BY country"
    ).fetchall()

    connection.close()

    return render_template("teams.html", teams=teams)

# -------------------------------
# API FOOTBALL TEAMS
# -------------------------------

@app.route("/api-teams")
def api_teams():

    teams = get_teams()

    return render_template("api_teams.html", teams=teams)


# -------------------------------
# SAVE TOURNAMENT PREDICTIONS
# -------------------------------

@app.route("/save-predictions", methods=["POST"])
def save_predictions():

    if "user_id" not in session:
        return jsonify({"message": "Please log in first."}), 401

    data = request.get_json()

    winners = data.get("winners", {})

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO Brackets (user_id, bracket_name) VALUES (?, ?)",
            (session["user_id"], "My World Cup Bracket")
        )

        bracket_id = cursor.lastrowid

        for match_number, team_name in winners.items():

            team = connection.execute(
                "SELECT team_id FROM Teams WHERE name = ?",
                (team_name,)
            ).fetchone()

            fixture = connection.execute(
                "SELECT fixture_id FROM Fixtures WHERE match_number = ?",
                (int(match_number),)
            ).fetchone()

            if team and fixture:
                connection.execute(
                    """
                    INSERT INTO Predictions
                    (bracket_id, fixture_id, selected_winner_id)
                    VALUES (?, ?, ?)
                    """,
                    (bracket_id, fixture["fixture_id"], team["team_id"])
                )

        connection.commit()

        return jsonify({"message": "Your predictions were saved!"})

    except Exception as error:
        connection.rollback()
        return jsonify({"message": "Error saving predictions."}), 500

    finally:
        connection.close()


# -------------------------------
# RUN APPLICATION
# -------------------------------

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
