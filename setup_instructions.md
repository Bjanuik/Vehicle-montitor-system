# Costa Rica Vehicle Monitor (Dashboard-only)

1. Upload this repo to GitHub
2. Connect it to Render.com → New → Web Service
3. Build command: pip install -r deployment/requirements.txt
4. Start command: python run.py
5. Add env vars: FLASK_ENV=production, FLASK_APP=run.py, SECRET_KEY=(generate), DASHBOARD_USERNAME=admin, DASHBOARD_PASSWORD=yourpassword
6. Deploy!

All alerts will appear in the dashboard under Deals & Daily Summary pages.
