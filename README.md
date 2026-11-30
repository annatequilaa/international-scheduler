# international-scheduler
A calendar-like scheduler that allows people to view when others are free regardless of timezones altogether in one page.




## The Problem
As an international student, I always find it hard to group call my friends who are all in different countries, since their timezone is different from mine. It is a huge hassle to check their schedules individually and convert the timezones. It would benefit me so much if there is a tool that could solve that because I really miss my friends and I want to call them without having to spend a long time scheduling the call. Hence, I aim to develop a tool to solve this issue, allowing friends to schedule international calls with ease all from one platform without having to convert timezones. 


## How it works
For the front-end, an HTML web app is used, where it allows users to type their name, choose their UTC offset from a dropdown menu, and check off available 1-hour blocks on a 7-days * 24-hour table. This is the user input in this product. For the back-end, submitting the user input form sends a POST request to Flask (Python), which saves the user’s name, timezone offset, and available slot list into a file named schedules.json, and creates an empty list if the file is missing. 


Then, once the POST request is sent, logic to normalize timezone is used, which converts every local “day-hh” slot into a 168-hour UTC week ((day_index * 24 + hour - offset) % 168). 


Jinja2 combined with HTML and CSS is then used to build the function build_overlap_map() to show the overlap visualization. This renders a side-by-side table similar to the one mentioned before except it is uniterable. The table shows everything in UTC time instead of local with specific cells in the table shaded light green for 1 person and dark green for more than 2 people, with numbers in the cell reading how many are free during then. 


Then, as an added feature in a new branch, I have added a button to reset and clear saved users and available time slots of each user. The button clears the schedules.json file completely so a new group can start fresh. 

### System Diagram
![System Diagram](flowchart1.drawio.png)


### Tech stack 
**Languages:**
- Python
- HTML + CSS


**Libraries:**
- json
- Flask
- Jinja2


**Data Storage:**
- schedules.json (local JSON file)


**External Tools:**
- Python and libraries’ documentation
- VS Code
- AI for research and learning unknown code




## Instructions to run
**1. Clone the repository and enter the project folder:**


```git clone <https://github.com/annatequilaa/international-scheduler/>``` 


```cd international-scheduler```




**2. Create and activate a virtual environment:**
```python3 -m venv```


```venv source venv/bin/activate```


**3. Install dependencies:**
```pip install -r requirements.txt```


**4. Run the Flask application (Automatically runs on port 5001):**
```python3 app.py```

**5. Open the web app in your browser:**
Go to http://127.0.0.1:5001


### Example input and output
Input 1: Name: Ann | Timezone: (GMT -5:00) | Selected Slot: Mon 10:00 (Mon-10)

Input 2: Name: Bob | Timezone: (GMT +8:00) | Selected Slot: Mon 23:00 (Mon-23)

Output: Both submissions normalize to Mon 15:00 UTC (Mon-15). On the right-hand Overlap Schedule (UTC) grid, the Mon / 15:00 cell turns dark green and displays 2. Clicking Clear Saved resets schedules.json to [] and clears the grid back to 0 saved users.




## Roadmap
- [x] Initialize Flask project structure and Git repository
- [x] Build interactive 7-day × 24-hour availability table and UTC offset dropdown
- [x] Save and load user submissions in schedules.json with missing-file fallback
- [x] Normalize local timezone offsets into a 168-hour UTC week (% 168 arithmetic)
- [x] Render color-coded UTC overlap table in Jinja2
- [x] Schedule Feature: Add one-click Clear Saved button on a separate branch and merge into main
- [ ] Add local-timezone toggle to view the overlap grid in a selected user's timezone

## Demo
https://drive.google.com/file/d/16VcBQOOkV-K_oQRKg8eF2nq_0krLMX4V/view?usp=sharing


