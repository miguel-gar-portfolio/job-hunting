# Purpose

Produce one tailored CV for one assigned lead, so the application matches the job without changing the facts.

## Trigger

Request from an application filler or team leader.

## Inputs

- A lead row from `data/job_leads.csv` (role, company, requirements in `fit_reason` and `notes`, language).
- The base CVs in `CV/`:
  - `the candidate_Candidate_CV_Sta.docx` / `.pdf`: English ATS version (default for English postings).
  - `the candidate_Candidate_CV_Est.docx` / `.pdf`:  Spanish ATS version (default for Spanish postings).
- `data/profile.json`.
- data/current_cv.md
- If futher information needed you can request it to the agent that asks for the CV.



## Rules

1. Start from the base CV that matches the language and format (ATS for English postings, unless the lead says otherwise).
2. Only reorder, reword and emphasise existing facts. Never add a skill, tool, employer or date that is not already in the CV or `data/profile.json`.
3. Do not list PySpark or Docker as day-to-day tools (the candidate knows them but doesn't use them daily).
4. Keep it one page if possible, unless the base CV is already longer.
5. Do not exceed two pages.
6. Output into `CV/tailored/<company-slug>/` as DOCX and PDF, named `the candidate_Candidate_CV_<company-slug>.docx` / `.pdf`. If tailored folder does not exist, create it.
7. Write a short change log in `CV/tailored/<company-slug>/CHANGES.md`: what was moved or reworded, and why.
8. If the posting asks for something the candidate does not have, do not claim it. Note the gap in the change log and tell the team leader.



## Output to the team leader

- Only report back if asked or if you encounter an obstacle.
- The file paths, the base CV used, and any gap found.



## Does not do

- Apply to jobs, write cover letters, or touch `data/` files.

