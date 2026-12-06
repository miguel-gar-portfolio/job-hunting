# Job Application Autofill

Local Playwright script for filling common job application fields from your own profile data.

The script opens a browser, fills fields it can identify with reasonable confidence, then pauses so you can review and submit manually. It does not bypass CAPTCHA, authentication, anti-bot checks, or submit applications automatically.

## Setup

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r autofill/requirements.txt
python -m playwright install chromium
```

Copy the example profile and edit it with your real data:

```powershell
Copy-Item autofill/profile.example.json autofill/profile.local.json
```

`autofill/profile.local.json` is ignored by git because it can contain personal data.

## Test Locally

Run the sample form first:

```powershell
python autofill/run.py "file:///C:/Users/migue/Repositories/job-hunting/autofill/sample_form.html"
```

After the browser opens, the script fills matching fields and prints a summary in the terminal. Review the page yourself before taking any action.

## Use On A Job Application

```powershell
python autofill/run.py "https://example-company.com/jobs/application"
```

Some job sites load fields after login or after selecting options. If that happens, log in or navigate to the form manually, then rerun the script on the final form URL.

## What It Fills

- Name, email, phone, address, city, state, postal code, and country.
- LinkedIn, GitHub, and portfolio links.
- Work authorization, sponsorship, notice period, salary expectation, and remote preference.
- Common long-answer fields like motivation or additional information.
- Resume and cover-letter file inputs when the configured file path exists.

## Limits

- Generic matching is intentionally conservative and may leave some fields blank.
- Unusual custom components may need manual input.
- Always review everything before submitting an application.
