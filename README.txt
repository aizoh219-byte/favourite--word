# Favourite Word mini webpage

## Deploy on Render
1. Upload app.py and requirements.txt to a GitHub repository.
2. In Render, create a new Web Service and connect that repository.
3. Choose Python 3.
4. Build command: pip install -r requirements.txt
5. Start command: gunicorn app:app --bind 0.0.0.0:$PORT
6. Choose the Free instance and deploy.

Render will provide a public HTTPS URL when deployment succeeds.

## Run locally
Install dependencies with `pip install -r requirements.txt`, then run `python app.py`.
Open `http://127.0.0.1:5000` on the same device.
