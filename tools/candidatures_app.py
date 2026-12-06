"""Mini front-end to view and update data/applications.csv.

Run from the project root:
    streamlit run tools/candidatures_app.py
"""
from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "applications.csv"
COLUMNS = [
    "date_applied", "company", "role", "location", "work_mode", "channel",
    "salary_asked", "cv_sent", "status", "link", "notes",
]
STATUSES = ["Applied", "Interview", "Rejected", "Offer", "No response", "Withdrawn"]


def load() -> pd.DataFrame:
    # utf-8-sig keeps the BOM the CSV already has, so the file stays as it was.
    df = pd.read_csv(CSV_PATH, encoding="utf-8-sig", dtype=str).fillna("")
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = ""
    return df[COLUMNS]


def save(df: pd.DataFrame) -> None:
    df.to_csv(CSV_PATH, index=False, encoding="utf-8-sig")


st.set_page_config(page_title="Candidatures", layout="wide")
st.title("Candidatures")

df = load()

with st.sidebar:
    st.header("Filter")
    statuses = sorted(set(df["status"]) | set(STATUSES))
    picked = st.multiselect("Status", statuses, default=[])
    search = st.text_input("Search company or role")

view = df.copy()
if picked:
    view = view[view["status"].isin(picked)]
if search:
    mask = view["company"].str.contains(search, case=False) | view["role"].str.contains(search, case=False)
    view = view[mask]

st.subheader(f"{len(view)} of {len(df)} applications")
st.dataframe(view, use_container_width=True, hide_index=True)

tab_update, tab_add = st.tabs(["Update a row", "Add application"])

with tab_update:
    if df.empty:
        st.info("No applications yet.")
    else:
        labels = [f"{i} | {r.date_applied} | {r.company} | {r.role} | {r.status}" for i, r in df.iterrows()]
        idx = st.selectbox("Application", range(len(df)), format_func=lambda i: labels[i])
        row = df.loc[idx]
        with st.form("update_form"):
            status = st.selectbox(
                "Status",
                STATUSES if row["status"] not in STATUSES else STATUSES,
                index=(STATUSES.index(row["status"]) if row["status"] in STATUSES else 0),
            )
            notes = st.text_area("Notes", value=row["notes"], height=120)
            link = st.text_input("Link", value=row["link"])
            salary = st.text_input("Salary asked", value=row["salary_asked"])
            submitted = st.form_submit_button("Save changes")
        if submitted:
            df.loc[idx, ["status", "notes", "link", "salary_asked"]] = [status, notes, link, salary]
            save(df)
            st.success("Saved.")
            st.rerun()

with tab_add:
    with st.form("add_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        company = c1.text_input("Company *")
        role = c2.text_input("Role *")
        c3, c4, c5 = st.columns(3)
        location = c3.text_input("Location")
        work_mode = c4.text_input("Work mode", placeholder="Remote / Hybrid / On-site")
        channel = c5.text_input("Channel", placeholder="LinkedIn / Jobgether / direct")
        c6, c7, c8 = st.columns(3)
        applied_on = c6.date_input("Date applied", value=date.today())
        salary = c7.text_input("Salary asked")
        cv = c8.selectbox("CV sent", ["the candidate_Candidate_CV_Sta.pdf", "the candidate_Candidate_CV_Est.pdf",
                                      "the candidate_Candidate_CV.pdf", "the candidate_Candidate_CV_esp.pdf", "Other"])
        status = st.selectbox("Status", STATUSES)
        link = st.text_input("Link")
        notes = st.text_area("Notes", height=80)
        add = st.form_submit_button("Add")
    if add:
        if not company or not role:
            st.error("Company and role are required.")
        else:
            new = {
                "date_applied": applied_on.isoformat(), "company": company, "role": role,
                "location": location, "work_mode": work_mode, "channel": channel,
                "salary_asked": salary, "cv_sent": cv, "status": status, "link": link, "notes": notes,
            }
            df = pd.concat([df, pd.DataFrame([new])], ignore_index=True)
            save(df)
            st.success(f"Added {company} – {role}.")
            st.rerun()
