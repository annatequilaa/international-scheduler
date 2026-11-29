from flask import Flask, render_template, redirect, request, url_for
import json

app = Flask(__name__)
#for the availability table 
#apparently it's common coding practice to capitalize global variables
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
HOURS = [f"{h:02d}" for h in range(24)]
DATA_FILE = "schedules.json"



def load_schedules():
    #if file empty or first run then return empty list (prevents error)
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_schedules(schedules):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(schedules, file, indent=2)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        user_name = request.form.get("name", "").strip()
        timezone_offset = request.form.get("timezone_offset", "+00:00")
        selected_slots = request.form.getlist("slots")

        #dont need to check if user entered name because in html i marked the field as required already
        schedules = load_schedules()
        schedules.append({
            "name": user_name,
            "timezone_offset": timezone_offset,
            "slots": selected_slots,
        })
        save_schedules(schedules)

        return redirect(url_for("index"))

    schedules = load_schedules()
    #add the variables here to the availability table
    return render_template("index.html", days=DAYS, hours=HOURS, schedules=schedules)

#this automatically opens the 5001 port when being run so easier for me to debug
if __name__ == "__main__": 
    #fsr port 5000 doesn't work on mac so I'm using 5001
    app.run(debug=True, port=5001)