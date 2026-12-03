# NEXORA AI Web

A simple Streamlit web edition of NEXORA AI using OpenRouter.

## Run locally

```bash
python -m pip install -r requirements.txt
```

Set `OPENROUTER_API_KEY` as an environment variable, then run:

```bash
streamlit run app.py
```

For Streamlit Community Cloud, add `OPENROUTER_API_KEY` under the app's Secrets settings. Never commit the API key to GitHub.

## Notes

- This is a web MVP, not a direct upload of the Tkinter desktop app.
- Chat history currently lasts only for the active browser session.
- Desktop-only features such as PDF/image editing, local file exports, and persistent local chat storage are not included in this first web edition.
