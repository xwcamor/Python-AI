# Python Notifier

A small Python email-notification project. This repository currently contains a packaged example (`notificador_cristal.zip`) and a step-by-step deployment guide for PythonAnywhere.

## Repository contents
- `notificador_cristal.zip` — downloadable project package. Extract it locally to inspect its source and configuration before running it.
- `Guía paso a paso - Python Anyware.docx` — deployment walkthrough for PythonAnywhere.
- This README — project overview and safe setup guidance.

## Getting started
1. Download or clone this repository.
2. Extract `notificador_cristal.zip` into a separate working directory.
3. Inspect the source and identify the Python version and dependencies used by the package.
4. Create and activate a virtual environment.
5. Install dependencies specified by the extracted project (for example, its `requirements.txt`, if present).
6. Configure email credentials using environment variables or a local, untracked configuration file.
7. Test with a non-production mailbox before enabling automated notifications.
8. Follow the included PythonAnywhere guide for deployment.

## Security
- Never commit SMTP passwords, API keys, app passwords, or personal email credentials.
- Prefer environment variables or the hosting provider's secret configuration.
- Use TLS for SMTP where supported.
- Avoid sending unsolicited or bulk email. Follow recipient consent and applicable anti-spam requirements.

## Documentation status
The executable source is currently distributed inside the ZIP archive. Dependency versions and exact runtime commands should be confirmed from the extracted package before being documented as fixed requirements.

---
Maintained by [@xwcamor](https://github.com/xwcamor).
