# Shivansh GPT

A beginner-friendly AI chatbot website built with Python and Streamlit.

## Run it on Windows

1. Install Python 3.10 or newer.
2. Open Command Prompt in this folder.
3. Run:

```bash
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

4. Your browser should open the website.

## Connect the AI

You need an OpenAI API key. Create one from the OpenAI developer platform.
Do not share it or put it directly into app.py.

For local use, create a folder named `.streamlit` and inside it a file named
`secrets.toml` containing:

```toml
OPENAI_API_KEY = "paste-your-secret-key-here"
```

Restart Streamlit after adding the key.

For deployment, add `OPENAI_API_KEY` in your app's Streamlit Cloud secrets.

API usage may incur charges. Check your account's current API pricing and limits.
