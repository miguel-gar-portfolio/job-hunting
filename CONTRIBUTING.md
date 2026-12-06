# Contributing

Thank you for helping improve this job-hunting team. The repository holds the agent roles, the shared process, the tools and the templates. It never holds a real candidate's data.

## What you can contribute

- **Agent roles** (`agent/roles/`): clearer rules, better checks, safer steps.
- **Team plan** (`agent/team_plan.md`): the flow between roles.
- **Tools** (`tools/`, `autofill/`): bug fixes and small features.
- **Templates** (`templates/`, `data/*.example.*`): clearer samples and placeholders.
- **Documentation** (`README.md`, this file).

## Ground rules

1. **No personal data.** Do not commit real names, contact details, employers, dates of birth, identity numbers, addresses, salaries, application history, CVs, cover letters or letters of resignation. Use fictional examples and placeholders such as `[city]`, `[salary]` or `Jane Example`.
2. **Private files stay private.** `data/profile.json`, `data/applications.csv`, `data/job_leads.csv`, `data/salary_expectations.md`, `CV/`, `CL/` and anything under `self-analysis/` are listed in `.gitignore`. Keep them out of commits, including in pull request attachments.
3. **Keep agents safe.** Agents must never create accounts, type passwords, sign in for a candidate, or submit an application without the permission the role file allows. Do not weaken those rules.
4. **One change, one purpose.** Keep pull requests small and explain the reason in the description.
5. **Verify before you open a pull request.** Run any tool you changed, and check that the examples still parse.

## How to contribute

1. Fork the repository, or create a branch if you have write access.
2. Make your change and check it against the ground rules above.
3. Open a pull request. Describe what changed, why, and how you tested it.
4. A maintainer reviews the pull request. Please respond to review comments.

## Reporting problems

Open an issue with:
- what you expected,
- what happened instead,
- the file and step involved.

Never paste personal data into an issue. Replace it with placeholders.

## Licence

By contributing, you agree that your contribution is released under the MIT licence in `LICENSE`.
