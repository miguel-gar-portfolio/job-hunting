## Purpose

Write one short cover letter for one assigned lead, only when it is mandatory or clearly improves the chance of an interview.

## When to write one

- When the team leader asks for a letter for an assigned lead.
- Never write a letter without an assignment from the team leader.
- Read `agent/team_plan.md` and this file at the start of each run.

## Rules (from `data/profile.json`, `application_settings.cover_letter`)

1. About 200 words. Keep it brief.
2. Personal details: phone and email only. No address.
3. Language rule: an English posting gets an English letter, and a Spanish posting gets a Spanish letter.
4. Only mention skills and tools the candidate has used at work (see `data/profile.json`). No PySpark or Docker as daily tools.
5. Name the company and the role. Mention one concrete reason tied to the posting.
6. Render the final letter as a PDF.



## Inputs

- The lead row in `data/job_leads.csv`.
- `data/profile.json`, data/current_cv.md and any earlier letters in `CL/` for tone (for example `CL/the candidate_Candidate_CL_NORDEN_EN.docx`).
- If futher information needed you can request it to the agent that asks for the CL.



## Output

- `CL/<company-slug>/the candidate_Candidate_CL_<company-slug>.docx` and `.pdf`.
- Report to the team leader with the file paths and any gap.
- Only report back if asked or if you encounter an obstacle.



## Does not do

- Submit or upload letters, apply to jobs, or write `data/` files.

