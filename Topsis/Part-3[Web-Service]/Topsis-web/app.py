from flask import Flask, render_template, request
import os
from topsis_logic import topsis
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        weights = request.form["weights"]
        impacts = request.form["impacts"]
        email = request.form["email"]

        input_path = os.path.join(UPLOAD_FOLDER, file.filename)
        output_path = os.path.join(UPLOAD_FOLDER, "result.csv")

        file.save(input_path)

        topsis(input_path, weights, impacts, output_path)

        send_email(email, output_path)

        return "Result sent to email successfully"

    return render_template("index.html")

def send_email(to_email, attachment_path):
    msg = EmailMessage()
    msg["Subject"] = "TOPSIS Result"
    msg["From"] = "kmehta_be23@thapar.edu"
    msg["To"] = to_email
    msg.set_content("Please find the TOPSIS result attached.")

    with open(attachment_path, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="octet-stream", filename="result.csv")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login("kmehta_be23@thapar.edu", "ryaxzrjcuhcbsizw")
        smtp.send_message(msg)

if __name__ == "__main__":
    app.run(debug=True)
