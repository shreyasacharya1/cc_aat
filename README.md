# Academic Research Paper Trend & Keyword Mapper

AI-powered platform that analyzes academic research paper datasets and identifies trending technologies, rising topics, keyword growth, topic relationships, and future research opportunities.

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Create `backend/.env` from `backend/.env.example` and set `MONGODB_URI`, `MONGODB_DATABASE`, `PORT`, and `CORS_ORIGINS` for MongoDB Atlas and frontend access.

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

For production builds, create `frontend/.env` from `frontend/.env.example` and set `VITE_API_URL` to the deployed backend origin, for example `https://research-lens-backend.onrender.com`.

Open **http://localhost:5173** in your browser.

## 📁 Project Structure
```
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application & routes
│   │   ├── services/
│   │   │   ├── nlp_engine.py    # NLP: TF-IDF, keyword extraction, co-occurrence
│   │   │   ├── analytics.py     # Trend computation, heat scores, momentum
│   │   │   ├── insights.py      # AI insights & predictions
│   │   │   └── recommendation.py # Topic recommendations & project ideas
│   │   └── utils/
│   │       ├── data_validator.py # CSV/Excel validation
│   │       └── sample_data.py   # 500+ paper sample dataset generator
│   ├── data/                    # Generated sample dataset
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── LandingPage.jsx  # Hero, upload, features, demo flow
│   │   │   └── DashboardPage.jsx # Sidebar navigation, all analysis tabs
│   │   ├── components/
│   │   │   ├── KPICards.jsx     # Animated KPI counters
│   │   │   ├── TrendCharts.jsx  # Line, bar, pie, area, heat charts
│   │   │   ├── WordCloud.jsx    # Interactive word cloud
│   │   │   ├── NetworkGraph.jsx # SVG topic network graph
│   │   │   ├── HeatmapChart.jsx # Keyword-year heatmap
│   │   │   ├── InsightsPanel.jsx # AI predictions & findings
│   │   │   ├── KeywordTable.jsx # Sortable/filterable keyword table
│   │   │   └── RecommendationPanel.jsx # Topic recommendation engine
│   │   ├── api.js               # API client
│   │   ├── App.jsx              # Router
│   │   ├── index.css            # Design system
│   │   └── main.jsx             # Entry point
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
└── README.md
```

## ✨ Features

### Core
- **Data Upload**: CSV/Excel drag-and-drop with validation
- **NLP Engine**: TF-IDF, keyword extraction, co-occurrence analysis
- **Trend Analytics**: Growth rates, heat scores, momentum index
- **Visual Dashboard**: Line/bar/pie/area charts, word cloud, heatmap, network graph
- **AI Insights**: Smart predictions, research gaps, project recommendations
- **Search & Filter**: Sort by frequency, growth, TF-IDF score
- **Recommendation Engine**: Related topics, project ideas, market relevance

### UI/UX
- Premium dark theme with glassmorphism
- Blue/purple gradient accents
- Animated counters & smooth transitions
- Fully responsive (mobile + desktop)
- Inter + JetBrains Mono typography

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| POST | `/api/upload` | Upload & analyze CSV/Excel |
| GET | `/api/sample` | Load built-in 500+ paper dataset |
| GET | `/api/session/{id}` | Get session results |
| POST | `/api/analyze/{id}` | Re-run analysis for a stored dataset |
| GET | `/api/results/{id}` | Get only analysis results |
| GET | `/api/sessions` | List all sessions |
| GET | `/api/search` | Search/filter keywords |
| POST | `/api/recommend` | Topic recommendations |

## 🎯 Demo Flow (2 min)
1. Click "Try Sample Dataset" on landing page
2. Explore KPI cards (papers, keywords, categories)
3. View trend charts (line, bar, pie, area)
4. Check AI Insights (predictions, project domains)
5. Use Recommendation Engine (type "deep learning")
6. Browse Keyword Explorer with sorting/filtering

## 🌐 Deployment

### Docker
Backend:
```bash
cd backend
docker build -t research-lens-backend .
docker run -p 8000:8000 --env-file .env research-lens-backend
```

Frontend:
```bash
cd frontend
docker build -t research-lens-frontend .
docker run -p 8080:80 research-lens-frontend
```

MongoDB is not run in Docker. Use MongoDB Atlas and pass `MONGODB_URI` through environment variables.

### Render
This repo includes `render.yaml`. Set `MONGODB_URI`, `MONGODB_DATABASE`, and `CORS_ORIGINS` on the backend service, and `VITE_API_URL` on the frontend service. Render injects `PORT` dynamically; the backend Docker start command reads it automatically.

### Frontend (Vercel/Netlify)
```bash
cd frontend && npm run build
# Deploy dist/ folder
```

### Backend (Render/Railway)
```bash
# Set start command: uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

Set `VITE_API_URL` environment variable in frontend for production API URL.

## 📊 Built-in Dataset
500+ research papers across: AI, ML, NLP, Computer Vision, Cybersecurity, Cloud Computing, IoT, Blockchain, Quantum Computing, Data Science.

## Tech Stack
- **Frontend**: React, Vite, Recharts, React Router, Lucide Icons
- **Backend**: Python, FastAPI, scikit-learn, pandas, NumPy
- **NLP**: TF-IDF, keyword extraction, co-occurrence analysis
