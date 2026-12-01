# Turakurgan Mechanical & Foundry Plant — Web Showcase

Modernized Django 5.2 LTS corporate & industrial product catalog for **Turakurgan Mechanical & Foundry Plant** (est. 1973), featuring 57 real GOST-certified industrial parts, instant **EN / RU / UZ** language switching, search/category filtering, product specification sheets, interactive gallery lightbox, and zero-extra-cost Heroku Eco deployment.

## Highlights

- **Django 5.2 LTS + Python 3.12** with Gunicorn & WhiteNoise compressed static/media serving
- **57 Real Industrial Products** organized into 4 divisions (Railway Wagon Spares, Track Fasteners & Tools, Valves & Municipal Castings, Excavator Buckets) with GOST/drawing codes & material specs
- **Multi-Language (EN default / RU / UZ)** switcher with zero OS gettext dependencies
- **Modern Industrial UI** — clean Vanilla CSS + ES6 JS (zero jQuery/Bootstrap 3 bloat)
- **Demo-Safe & Production-Hardened** — env-var secrets, honeypot spam protection, optional Telegram webhook via env vars, `/health/` check

## Local Development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

DEBUG=True python manage.py migrate
DEBUG=True python manage.py seed_demo_data
DEBUG=True python manage.py runserver
```

Run tests:

```bash
python manage.py test
```

## Deploying on Heroku (GitHub Auto-Deploy)

1. In **Heroku Dashboard → New → Create new app**.
2. Go to **Settings → Config Vars** and add:
   - `SECRET_KEY` = any random 50+ char string
   - *(Optional)* `TELEGRAM_BOT_TOKEN` & `TELEGRAM_CHAT_IDS` if you want live Telegram notifications
3. Go to **Deploy → GitHub**, connect `OdilbekDeveloper/TurakurganZavod`, pick `main` (after merging the PR), and click **Deploy Branch**.
4. Under **Resources**, ensure the `web` dyno uses **Eco** (shared across your Eco apps at \$5/mo total — covered by GitHub Student Pack credits).
