from flask import Flask, render_template, request, redirect, url_for
import re
import string
from database import Database

app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True

# Create an instance of the Database class with the 'vanity.db' path
db = Database('vanity.db')

# Function to check if a sentence contains any punctuation
def checkPunctuation(sentence):
    for i in sentence:
        if i in string.punctuation:
            return False
    return True

# Function to check if a sentence contains a valid number
def checkNr(sentence):
    # Find all numbers in the sentence
    lijstNummers = re.findall(r'\d+', sentence)
    for i in lijstNummers:
        if i[0] == "0":
            return False
        if sentence.endswith(i) == False:
            return False
    return True

# Function to check if a given string is a valid license plate
def is_valid(s):
    if len(s) <= 6 and len(s) >= 2:
        # Check for specific conditions of a valid license plate
        if (
            checkPunctuation(s) == False
            or s[0].isalpha() == False
            or s[1].isalpha() == False
            or checkNr(s) == False
        ):
            return False
        return True
    else:
        return False

# -- Create + Read --
@app.route('/', methods=['GET', 'POST'])
def main():
    if request.method == 'POST':
        # Retrieve the 'plate' value from the submitted form
        plate = request.form['plate']
        # Add the plate to the database
        db.add_numberPlates(plate)
        if is_valid(plate):
            # Render the 'valid.html' template with the valid plate
            return render_template('valid.html', plate=plate)
        else:
            # Render the 'invalid.html' template for an invalid plate
            return render_template('invalid.html')
    # Retrieve all number plates from the database
    plates = db.get_numberPlates()
    # Render the 'index.html' template with the list of plates
    return render_template('index.html', plates=plates)

# --- Delete ---
# Reference: AskPython – Flask CRUD Application (Delete example)
# https://www.askpython.com/python-modules/flask/flask-crud-application
@app.post("/delete/<int:plate_id>")
def delete_plate(plate_id):
    db.delete_numberPlate(plate_id)
    return redirect(url_for("main"))

# --- Update ---
# Reference: DigitalOcean – Using SQLite in Flask (Update example)
# https://www.digitalocean.com/community/tutorials/how-to-use-an-sqlite-database-in-a-flask-application
@app.get("/update/<int:plate_id>")
def update_form(plate_id):
    plates = db.get_numberPlates()
    plate = next((p for p in plates if p["id"] == plate_id), None)
    if not plate:
        return redirect(url_for("main"))
    return render_template("update.html", plate=plate)

# Reference: GeeksforGeeks – Flask + SQLite tutorial (Update form submission)
# https://www.geeksforgeeks.org/python/how-to-build-a-web-app-using-flask-and-sqlite-in-python/
@app.post("/update/<int:plate_id>")
def update_submit(plate_id):
    new_plate = request.form.get("plate", "").strip()
    if is_valid(new_plate):
        db.update_numberPlate(plate_id, new_plate)
        return redirect(url_for("main"))
    else:
        return render_template("invalid.html")

# --- Run server ---
# Reference: CS50x Hello, Flask Practice (running Flask app)
# https://cs50.harvard.edu/x/2024/practice/helloflask/
if __name__ == "__main__":
    app.run(debug=True)

