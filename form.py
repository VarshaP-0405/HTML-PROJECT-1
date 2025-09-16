from flask import Flask, request, render_template

app = Flask(__name__)

# Store user data temporarily
user_data = {}

@app.route("/")
def form():
    return render_template("Form Page 1.html")

@app.route("/submit", methods=["POST"])
def submit():
    global user_data
    user_data = {
        "name": request.form.get("name", "Not Provided"),
        "email": request.form.get("email", "Not Provided"),
        "phone": request.form.get("phone", "Not Provided"),
        "destination": request.form.get("destination", "Not Provided"),
        "people": request.form.get("people", "Not Provided"),
        "date": request.form.get("date", "Not Provided")
    }
    return render_template("Submit page.html", data=user_data)

if __name__ == "__main__":
    app.run(debug=True)
