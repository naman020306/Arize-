# ARIZE

**Your free AI fitness coach.** Track workouts, count reps with your webcam, log nutrition and chat with an AI trainer, all on free tiers. No subscriptions, no paid APIs.

## What you get

- **Rep counter and posture check**: pose detection runs in your browser (MediaPipe), nothing is uploaded.
- **AI coach chat**: workout and diet advice powered by Groq's free Llama models.
- **Nutrition**: estimate calories and macros from a food name or photo.
- **Dashboard and analytics**: daily stats, streaks, progress photos, sleep logs.
- **Shopping assistant and workout music**: product suggestions and mood playlists.

## Stack

| Part | Tech | Free host |
| --- | --- | --- |
| `frontend/` | React 19 + Vite | Vercel |
| `backend/` | Django 5 + DRF + JWT | Render |
| `fastapi_service/` | FastAPI | Render |
| Database | SQLite locally, Postgres in prod | Neon or Supabase |

## Run locally

```bash
# backend
cd backend
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env      # add free GROQ_API_KEY / GEMINI_API_KEY if you want AI
python manage.py migrate
python manage.py runserver  # http://localhost:8000

# fastapi service (new terminal)
cd fastapi_service
pip install -r requirements.txt
uvicorn main:app --port 9000

# frontend (new terminal)
cd frontend
npm install
npm run dev                 # http://localhost:5173
```

## Deploy for free

See [DEPLOYMENT.md](DEPLOYMENT.md): Vercel for the frontend, Render for the two Python services, Neon for the database.

## Keys

Never commit `.env` files. Get free keys from [Groq](https://console.groq.com/keys) and [Google AI Studio](https://aistudio.google.com/apikey).
