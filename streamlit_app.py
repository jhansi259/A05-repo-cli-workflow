import streamlit as st
from datetime import date, datetime, timedelta

st.set_page_config(page_title="AI Study Workflow Optimizer", page_icon="📚", layout="centered")

# ── Session state ─────────────────────────────────────────
if "assignments" not in st.session_state:
    today = date.today()
    st.session_state.assignments = [
        {"id": 1, "name": "Math HW",       "due_date": today + timedelta(days=1), "priority": "High"},
        {"id": 2, "name": "CS Project",    "due_date": today + timedelta(days=3), "priority": "Medium"},
        {"id": 3, "name": "English Essay", "due_date": today + timedelta(days=5), "priority": "Low"},
        {"id": 4, "name": "Physics Lab",   "due_date": today + timedelta(days=2), "priority": "High"},
    ]
if "next_id" not in st.session_state:
    st.session_state.next_id = 5

def days_left(d):
    return (d - date.today()).days

def auto_priority(days):
    if days <= 1:   return "High"
    if days <= 3:   return "Medium"
    return "Low"

PRIORITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}
PRIORITY_COLOR = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}

# ── Header ────────────────────────────────────────────────
st.markdown("## 📚 AI Study Workflow Optimizer")
st.caption(f"Today is {date.today().strftime('%A, %B %d, %Y')}")
st.divider()

# ── Tabs ──────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["📋 Assignments", "➕ Add Assignment", "📅 Study Plan", "📊 Analytics"])

# ── Tab 1: Assignments ────────────────────────────────────
with tab1:
    assignments = st.session_state.assignments
    if not assignments:
        st.info("No assignments yet. Add one in the 'Add Assignment' tab.")
    else:
        sorted_a = sorted(assignments, key=lambda a: days_left(a["due_date"]))
        for a in sorted_a:
            d = days_left(a["due_date"])
            if d < 0:   due_str = "⚠️ Overdue"
            elif d == 0: due_str = "⚡ Due today"
            elif d == 1: due_str = "Due tomorrow"
            else:        due_str = f"Due in {d} days"

            col1, col2, col3 = st.columns([3, 1.2, 0.7])
            with col1:
                st.markdown(f"**{a['name']}**  \n<small style='color:gray'>{due_str} · {a['due_date'].strftime('%b %d')}</small>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"{PRIORITY_COLOR[a['priority']]} {a['priority']}")
            with col3:
                if st.button("✕", key=f"del_{a['id']}", help="Remove"):
                    st.session_state.assignments = [x for x in st.session_state.assignments if x["id"] != a["id"]]
                    st.rerun()
            st.divider()

# ── Tab 2: Add Assignment ─────────────────────────────────
with tab2:
    with st.form("add_form", clear_on_submit=True):
        name = st.text_input("Assignment name", placeholder="e.g. Math homework chapter 5")
        due_date = st.date_input("Due date", value=date.today() + timedelta(days=1), min_value=date.today())
        priority_choice = st.selectbox("Priority", ["Auto (from due date)", "High", "Medium", "Low"])
        submitted = st.form_submit_button("Add Assignment", use_container_width=True, type="primary")

        if submitted:
            if not name.strip():
                st.error("Please enter an assignment name.")
            else:
                d = days_left(due_date)
                priority = auto_priority(d) if priority_choice.startswith("Auto") else priority_choice
                st.session_state.assignments.append({
                    "id": st.session_state.next_id,
                    "name": name.strip(),
                    "due_date": due_date,
                    "priority": priority
                })
                st.session_state.next_id += 1
                st.success(f"✅ '{name}' added as **{priority}** priority!")

# ── Tab 3: Study Plan ─────────────────────────────────────
with tab3:
    assignments = st.session_state.assignments
    if not assignments:
        st.info("No assignments to plan. Add some first!")
    else:
        sorted_a = sorted(assignments, key=lambda a: (PRIORITY_ORDER[a["priority"]], days_left(a["due_date"])))
        for priority in ["High", "Medium", "Low"]:
            group = [a for a in sorted_a if a["priority"] == priority]
            if not group:
                continue
            st.markdown(f"### {PRIORITY_COLOR[priority]} {priority} Priority")
            for a in group:
                d = days_left(a["due_date"])
                due_str = "today" if d == 0 else "tomorrow" if d == 1 else f"overdue" if d < 0 else f"{d} days left"
                st.markdown(f"→ **{a['name']}** · *{due_str}*")
            st.markdown("")

# ── Tab 4: Analytics ─────────────────────────────────────
with tab4:
    assignments = st.session_state.assignments
    if not assignments:
        st.info("No data yet. Add some assignments first!")
    else:
        counts = {"High": 0, "Medium": 0, "Low": 0}
        for a in assignments:
            counts[a["priority"]] += 1
        due_soon = sum(1 for a in assignments if days_left(a["due_date"]) <= 2)

        # Stats
        c1, c2, c3 = st.columns(3)
        c1.metric("Total tasks", len(assignments))
        c2.metric("High priority", counts["High"])
        c3.metric("Due within 2 days", due_soon)

        st.markdown("#### Priority Distribution")
        import pandas as pd
        priority_df = pd.DataFrame({
            "Priority": list(counts.keys()),
            "Count": list(counts.values())
        }).set_index("Priority")
        st.bar_chart(priority_df)

        st.markdown("#### Days Until Due")
        days_df = pd.DataFrame([
            {"Assignment": a["name"], "Days Left": max(days_left(a["due_date"]), 0)}
            for a in sorted(assignments, key=lambda a: days_left(a["due_date"]))
        ]).set_index("Assignment")
        st.bar_chart(days_df)
