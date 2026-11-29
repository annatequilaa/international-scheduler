from flask import Flask, render_template

app = Flask(__name__)
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
HOURS = [f"{h:02d}" for h in range(24)]

@app.route("/")
def hello_world():
    return render_template("index.html", days=DAYS, hours=HOURS)

if __name__ == "__main__": 
    app.run(debug=True, port=5001)