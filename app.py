import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date, timedelta

st.set_page_config(page_title="AI Study Workflow Optimizer", layout="wide")

# ── Helper functions ──────────────────────────────────────

def calculate_days_left(due_date):
    if hasattr(due_date, "date"):
        due_date = due_date.date()
    return (due_date - date.today()).days

def get_priority(days_left):
    if days_left <= 1:
        return "High"
    elif days_left <= 3:
        return "Medium"
    else:
        return "Low"

def generate_study_tip(priority):
    if priority == "High":
        return "Work on this first today."
    elif priority == "Medium":
        return "Schedule this after high-priority tasks."
    else:
        return "You can plan this later, but do not ignore it."

def create_study_plan(df):
    if df.empty:
        return pd.DataFrame(columns=["Assignment", "Due Date", "Days Left", "Priority", "Study Tip"])
    df = df.copy()
    df["Days Left"] = df["Due Date"].apply(calculate_days_left)
    df["Priority"] = df["Days Left"].apply(get_priority)
    df["Study Tip"] = df["Priority"].apply(generate_study_tip)
    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    df["Priority Order"] = df["Priority"].map(priority_order)
    df = df.sort_values(by=["Priority Order", "Days Left", "Assignment"]).reset_index(drop=True)
    df.drop(columns=["Priority Order"], inplace=True)
    return df

def priority_color(priority):
    return {"High": "red", "Medium": "orange", "Low": "green"}.get(priority, "gray")

# ── Session state ─────────────────────────────────────────

if "assignments" not in st.session_state:
    today = date.today()
    st.session_state.assignments = pd.DataFrame([
        {"Assignment": "Math HW",       "Due Date": today + timedelta(days=1)},
        {"Assignment": "CS Project",    "Due Date": today + timedelta(days=3)},
        {"Assignment": "English Essay", "Due Date": today + timedelta(days=5)},
        {"Assignment": "Physics Lab",   "Due Date": today + timedelta(days=2)},
    ])

# ── Title ─────────────────────────────────────────────────

st.title("📚 AI Study Workflow Optimizer")
st.write(
    "Manage your assignments, auto-calculate priority from deadlines, "
    "generate a study plan, and visualize your workload."
)

tabs = st.tabs(["📋 Assignments", "➕ Add Assignment", "📅 Study Plan", "📊 Analytics"])

# ── Tab 1: Assignments Dashboard ──────────────────────────

with tabs[0]:
    st.subheader("Assignments Dashboard")

    if st.session_state.assignments.empty:
        st.info("No assignments added yet.")
    else:
        dashboard_df = create_study_plan(st.session_state.assignments)

        for _, row in dashboard_df.iterrows():
            color = priority_color(row["Priority"])
            st.markdown(
                f"""
                <div style="border:1px solid #ddd; border-radius:10px; padding:12px;
                            margin-bottom:10px; background-color:#fafafa;">
                    <div style="font-size:18px; font-weight:600;">{row['Assignment']}</div>
                    <div>Due Date: <strong>{row['Due Date']}</strong></div>
                    <div>Days Left: <strong>{row['Days Left']}</strong></div>
                    <div style="color:{color}; font-weight:700;">{row['Priority']} Priority</div>
                    <div><em>{row['Study Tip']}</em></div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("### Assignment Table")
        st.dataframe(dashboard_df, use_container_width=True)

        csv = dashboard_df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇ Download as CSV", data=csv,
                           file_name="assignments.csv", mime="text/csv")

# ── Tab 2: Add Assignment ─────────────────────────────────

with tabs[1]:
    st.subheader("Add Assignment")

    with st.form("assignment_form", clear_on_submit=True):
        assignment_name = st.text_input("Assignment Name")
        due_date = st.date_input("Due Date", min_value=date.today())
        submitted = st.form_submit_button("Submit", type="primary")

        if submitted:
            if assignment_name.strip() == "":
                st.error("Please enter an assignment name.")
            else:
                due_date_clean = due_date.date() if hasattr(due_date, "date") else due_date
                new_row = pd.DataFrame([{
                    "Assignment": assignment_name.strip(),
                    "Due Date": due_date_clean
                }])
                st.session_state.assignments = pd.concat(
                    [st.session_state.assignments, new_row], ignore_index=True
                )
                st.success(f"✅ '{assignment_name}' added successfully.")
                st.rerun()

    st.markdown("---")
    st.markdown("### Remove Assignment")
    if not st.session_state.assignments.empty:
        to_remove = st.selectbox("Select assignment to remove",
                                 st.session_state.assignments["Assignment"].tolist())
        if st.button("🗑 Delete Selected Assignment"):
            st.session_state.assignments = st.session_state.assignments[
                st.session_state.assignments["Assignment"] != to_remove
            ].reset_index(drop=True)
            st.success(f"Removed '{to_remove}'.")
            st.rerun()
    else:
        st.info("No assignments available to remove.")

# ── Tab 3: Study Plan ─────────────────────────────────────

with tabs[2]:
    st.subheader("Study Plan Output")

    if st.session_state.assignments.empty:
        st.info("Add assignments first to generate a study plan.")
    else:
        study_df = create_study_plan(st.session_state.assignments)

        st.markdown("## Today's Study Plan")
        for i, row in study_df.iterrows():
            st.write(f"{i+1}. **{row['Assignment']}** — {row['Priority']} Priority "
                     f"(Due in {row['Days Left']} day(s))")

        st.markdown("---")
        st.markdown("## Grouped by Priority")
        col1, col2, col3 = st.columns(3)

        for col, priority in zip([col1, col2, col3], ["High", "Medium", "Low"]):
            with col:
                st.markdown(f"### {priority} Priority")
                group = study_df[study_df["Priority"] == priority]
                if group.empty:
                    st.write(f"No {priority.lower()}-priority assignments.")
                else:
                    for _, row in group.iterrows():
                        st.markdown(f"- {row['Assignment']} ({row['Days Left']} day(s) left)")

        st.markdown("---")
        st.markdown("## Suggested Study Schedule")
        schedule = study_df[["Assignment", "Due Date", "Priority", "Study Tip"]].copy()
        schedule.insert(1, "Suggested Study Date", date.today())
        st.dataframe(schedule, use_container_width=True)

        study_text = "Today's Study Plan:\n\n"
        for i, row in study_df.iterrows():
            study_text += (f"{i+1}. {row['Assignment']} - {row['Priority']} Priority "
                           f"(Due in {row['Days Left']} day(s))\n")

        st.download_button("⬇ Download Study Plan as TXT", data=study_text,
                           file_name="study_plan.txt", mime="text/plain")

# ── Tab 4: Analytics ──────────────────────────────────────

with tabs[3]:
    st.subheader("Analytics / Visualization")

    if st.session_state.assignments.empty:
        st.info("Add assignments first to view analytics.")
    else:
        analytics_df = create_study_plan(st.session_state.assignments)

        total  = len(analytics_df)
        high   = len(analytics_df[analytics_df["Priority"] == "High"])
        medium = len(analytics_df[analytics_df["Priority"] == "Medium"])
        low    = len(analytics_df[analytics_df["Priority"] == "Low"])

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Tasks", total)
        c2.metric("High Priority", high)
        c3.metric("Medium Priority", medium)
        c4.metric("Low Priority", low)

        st.markdown("---")
        col_a, col_b = st.columns(2)

        with col_a:
            st.markdown("### Priority Distribution")
            priority_counts = (analytics_df["Priority"]
                               .value_counts()
                               .reindex(["High", "Medium", "Low"], fill_value=0))
            fig1, ax1 = plt.subplots()
            ax1.bar(priority_counts.index, priority_counts.values,
                    color=["#ef4444", "#f59e0b", "#22c55e"])
            ax1.set_title("Assignment Priority Distribution")
            ax1.set_xlabel("Priority Level")
            ax1.set_ylabel("Number of Assignments")
            st.pyplot(fig1)
            plt.close(fig1)

        with col_b:
            st.markdown("### Days Left per Assignment")
            fig2, ax2 = plt.subplots()
            colors = [priority_color(p) for p in analytics_df["Priority"]]
            ax2.bar(analytics_df["Assignment"],
                    analytics_df["Days Left"].clip(lower=0), color=colors)
            ax2.set_title("Days Left for Each Assignment")
            ax2.set_xlabel("Assignments")
            ax2.set_ylabel("Days Remaining")
            plt.xticks(rotation=30, ha="right")
            plt.tight_layout()
            st.pyplot(fig2)
            plt.close(fig2)

st.markdown("---")
st.caption("Built for Capstone Track B — AI Study Workflow Optimizer for Canvas + Assignments | Jhansi Pothula")
