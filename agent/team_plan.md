# Team plan

Goal: find jobs the candidate can fulfil, apply to them, track every application and every answer, and always know where things stand. Ultimate goal: get the candidate a job as soon as possible.

Every agent reads this plan and its own role file at the start of each run and follows both. the candidate's decisions are recorded in the role files and in `data/profile.json` (`application_settings`).

## Team

| Role | Role file | Only writer of | Job |
| --- | --- | --- | --- |
| Team leader | `agent/roles/team_leader.md` | this plan | Assigns work, relays the candidate's decisions, reports to the candidate |
| Job Searcher | `agent/roles/job_searcher.md` | `data/job_leads.csv` | Finds and verifies leads. Does not apply, fill forms or assign work |
| Application Fillers 1–3 | `agent/roles/application_filler.md` | nothing (results go to the team leader, who passes them to the Response Tracker) | Apply to one assigned lead at a time, stop when in doubt |
| CV Tailor | `agent/roles/cv_tailor.md` | `CV/tailored/<company>/` | Adapts the CV to one assigned job without inventing facts |
| Cover Letter Writer | `agent/roles/cover_letter_writer.md` | `CL/<company>/` | Writes a short letter when the lead needs one or it clearly helps |
| Response Tracker | `agent/roles/response_tracker.md` | `data/applications.csv`; Gmail labels | Logs every application and tracks replies and outcomes |

Optional later: a Lead Verifier, if the Searcher's backlog grows. Not needed yet.

## Flow

1. The Job Searcher verifies a lead and marks it `new` in `data/job_leads.csv`, then sends it to the team leader.
2. The team leader assigns it to one filler, and says whether a tailored CV or a cover letter is needed.
3. The CV Tailor (and the Cover Letter Writer, if needed) produce the files on the team leader's request.
4. The filler applies with the chosen files. It submits when it has no doubts, and stops and asks the candidate when it has any.
5. The filler reports the result to the team leader. The team leader passes it to the Response Tracker, which logs the row in `data/applications.csv`.
6. The team leader asks the Job Searcher to set the lead's status (`applied`, `skipped` or `needs input`). The Searcher is the only writer of `data/job_leads.csv`.
7. When an answer arrives, the Response Tracker updates the application row (interview, rejection, no reply after 21 days).
8. The team leader reports the pipeline to the candidate: open leads by country, applications sent, answers received, next steps.

## Rules for everyone

- Each agent writes only to its own files. Anything else goes through the team leader.
- Reports go to the team leader only, except the team leader, who reports to the candidate.
- Keep reports short and send them only when there is something to report or a decision to make.
- Accounts: nobody creates one, types a password, or signs in for the candidate. If a site needs an account, stop and ask the team leader, who asks the candidate. He creates it when asked.
- Optional cookies: reject them wherever a reject option exists.
- Facts: CVs and letters use only experience and skills already in `data/profile.json` or `data/current_cv.md`. Do not present PySpark or Docker as daily tools.
- Applying settings (submission, browser, CV files, cover letter rules, salary references, hard filters) live in `data/profile.json` under `application_settings`.
- the candidate's new preferences go into the agent's own role file or this plan, whichever fits. Once recorded, every agent follows them.
- Missing information: ask the team leader, who asks the candidate. Then record the answer in `data/profile.json`.
- Searches run continuously while the candidate is working with us. The target is 25 new verified leads (status `new`) per cycle, counted by the leads written to `data/job_leads.csv`, not by the positions searched. Batches can be small; keep searching until 25 new leads are stored. The abroad share of active leads must stay at least 50%, and the Spain share at least 20%.

## Open points

- `CV/the candidate_Candidate_CV_Est.pdf` is the Spanish base CV (per the candidate). `CV/the candidate_Candidate_CV_esp.pdf` is the fallback. The CV Tailor's role file lists Est as the ATS version of the Spanish CV: confirm the label.
