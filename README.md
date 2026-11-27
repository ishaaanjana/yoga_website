# Yoga Pathshala

Website for online yoga classes (Mon-Fri, live on Zoom), built with **Python + Flask**.

## Features
- Responsive landing page with dark mode
- Breathing exercise tool and "find your batch" quiz
- Chat assistant backed by a Python API (`/api/chat`)
- WhatsApp booking buttons (number set via environment variable)

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export WHATSAPP_NUMBER=919876543210   # Windows: set WHATSAPP_NUMBER=919876543210
python app.py
```
Open http://127.0.0.1:5000

## Deploy (free options)
Render / Railway / PythonAnywhere: build `pip install -r requirements.txt`, start `gunicorn app:app`,
and add the `WHATSAPP_NUMBER` environment variable.
Note: GitHub Pages cannot run Python, so use one of the hosts above.
