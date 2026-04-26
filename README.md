# AI Study Workflow Optimizer

**Course:** Capstone — Track B (Builder)  
**Student:** Jhansi Pothula  
**Partner:** Sudhish Chitturi  
**Repo:** https://github.com/jhansireddy2509-rgb/ai-study-workflow-optimizer

---

## What This Does

A web application that helps students manage and prioritize their Canvas assignments. Students add assignments with due dates, and the system automatically calculates priority (High / Medium / Low), generates a structured daily study plan, and provides analytics charts for workload visibility.

**Core features:**
- Add assignments with name, due date, and optional manual priority
- Auto-prioritization: ≤1 day = High, ≤3 days = Medium, 5+ days = Low
- Study plan view grouped by priority tier
- Analytics dashboard with priority distribution and days-until-due charts
- Delete completed assignments

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3 + Flask |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Data processing | Python (built-in, no Pandas needed at runtime) |
| Visualization | CSS bar charts (browser-rendered) |

---

## How to Run Locally

### Prerequisites
- Python 3.9 or higher
- pip

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/jhansireddy2509-rgb/ai-study-workflow-optimizer.git
cd ai-study-workflow-optimizer

# 2. (Recommended) Create a virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open in browser
# Go to: http://127.0.0.1:5000
```

The app will be running at `http://127.0.0.1:5000`. No database setup required — sample assignments are pre-loaded.

---

## Project Structure

```
ai-study-workflow-optimizer/
├── app.py                  # Flask backend — all API routes
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── templates/
│   └── index.html          # Single-page app HTML
└── static/
    ├── css/
    │   └── style.css       # Styling
    └── js/
        └── app.js          # Frontend logic (fetch API calls, rendering)
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Serves the main app |
| GET | `/api/assignments` | Returns all assignments (sorted by days left) |
| POST | `/api/assignments` | Add a new assignment |
| DELETE | `/api/assignments/<id>` | Remove an assignment |
| GET | `/api/study-plan` | Returns assignments grouped by priority |
| GET | `/api/analytics` | Returns counts, stats, and chart data |

---

## Design Decisions

**Why Flask instead of just a Python script?**  
The checkpoint submission was a command-line script. For the final, moving to a web app makes the tool genuinely usable by any student — no Python setup needed once deployed. Flask is lightweight enough that the codebase stays readable and reviewable.

**Why no database?**  
For a student capstone demo, an in-memory store keeps setup friction near zero — a reviewer can run `python app.py` and immediately see a working app. A production version would swap this for SQLite or PostgreSQL with minimal changes to `app.py`.

**Auto-priority with manual override**  
The original prototype only calculated priority from days left. This version keeps that logic as the default but lets students override it — because a 5-day essay that requires research may genuinely need High priority.

---

## AI Usage Notes

AI tools were used in the following ways during development:

- **Flask app structure:** AI suggested the route organization and separation of concerns between `app.py` and the frontend files. All routes were reviewed and tested manually.
- **CSS layout:** AI provided a starting point for the grid and bar-chart CSS. Spacing, colors, and interactive states were adjusted by hand to match the UI mockups from the checkpoint.
- **README structure:** AI helped draft the section headings. All content (tech choices, design rationale, endpoint table) reflects actual decisions made in the project.
- **Where AI needed correction:** The initial AI-suggested Pandas dependency was removed — for a web app returning JSON, native Python dicts are simpler and reduce deployment friction. AI also initially generated an over-complex database setup; that was simplified to in-memory storage for the demo scope.

---

## What Would Be Improved With More Time

1. **Canvas LMS integration** — pull real assignments via the Canvas API instead of manual entry
2. **Persistent storage** — SQLite so assignments survive a server restart
3. **User accounts** — login so multiple students can use the same deployment
4. **Notification reminders** — email or browser push when a deadline is approaching
5. **Study time estimation** — let students log expected effort per assignment, not just due dates
