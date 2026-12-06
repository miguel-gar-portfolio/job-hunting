# Job-hunting team

A team of Claude agents that helps one candidate find verified jobs, apply to them with approval, and track every application and reply. The roles are written in `agent/`, and the candidate's decisions are recorded in files the candidate keeps private.

Anyone can improve the roles, tools and templates. Personal data never goes in this repository.

## Structure

- `CLAUDE.md`: instructions for agents working in this folder.
- `agent/team_plan.md`: the team, the flow, and the shared rules.
- `agent/roles/`: one file per role (team leader, job searcher, application filler, CV tailor, cover letter writer, response tracker).
- `data/*.example.*`: templates for the private data files. Copy them and fill them in locally.
- `templates/`: sample ATS-ready CV, cover letter, and resignation letter, with placeholders.
- `autofill/`: a helper for filling application forms.
- `tools/candidatures_app.py`: a small app for editing the applications file.

## Getting started

1. Copy `data/profile.example.json` to `data/profile.json` and fill it in.
2. Copy `data/applications.example.csv` to `data/applications.csv`, and `data/job_leads.example.csv` to `data/job_leads.csv`. Start the files with just the header row if you prefer.
3. Copy `data/salary_expectations.example.md` to `data/salary_expectations.md` and fill it in.
4. Put your own CVs and cover letters in `CV/` and `CL/`. These folders are ignored by git.

The files you copied are ignored by `.gitignore`, so they stay on your machine.

## Contributing

- Improve a role file, a template, or the tools.
- Keep examples fictional, and use placeholders instead of real names, contact details, employers or salaries.
- Never commit a filled-in profile, CV, cover letter, resignation letter, application history or salary expectation.

## Licence

MIT. See `LICENSE`.
