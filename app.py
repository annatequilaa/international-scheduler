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

def parse_offset_hours(offset_str):
    #get only the pure number int from the time for calculation
    try:
        return int(offset_str.split(":")[0])
    except (ValueError, IndexError, AttributeError):
        return 0


def slot_to_utc(slot_str, offset_str):
    day_str, hour_str = slot_str.split("-")
    day_idx = DAYS.index(day_str)
    hour_idx = int(hour_str)
    offset_hours = parse_offset_hours(offset_str)

    #subtract offset to make it utc (negative will become add too)
    total_hours = 24 * len(DAYS)
    utc_index = (day_idx * 24 + hour_idx - offset_hours) % total_hours
    utc_day = DAYS[utc_index // 24]
    utc_hour = utc_index % 24
    return f"{utc_day}-{utc_hour:02d}"


def build_overlap_map(schedules):
    #map time to format of day-hh
    overlap = {}
    for entry in schedules:
        name = entry.get("name", "Anonymous")
        offset = entry.get("timezone_offset", "+00:00")
        for slot in entry.get("slots", []):
            utc_slot = slot_to_utc(slot, offset)
            overlap.setdefault(utc_slot, []).append(name)
    return overlap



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
    overlap = build_overlap_map(schedules)
    #add the variables here to send to index.html
    return render_template("index.html", days=DAYS, hours=HOURS, schedules=schedules, overlap=overlap)

@app.route("/clear", methods=["POST"])
def clear_schedules():
    save_schedules([])
    return redirect(url_for("index"))

#this automatically opens the 5001 port when being run so easier for me to debug
if __name__ == "__main__": 
    #fsr port 5000 doesn't work on mac so I'm using 5001
    app.run(debug=True, port=5001)