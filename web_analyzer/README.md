# Web Analyzer Project

AI-powered website content analyzer with multi-language support.

## Features

- 🕷️ Intelligent web crawling via sitemap.xml
- 📅 Date-based content filtering
- 🤖 Multi-language AI analysis (Google Gemini)
- 📊 Comprehensive statistics and reporting
- 📈 Interactive charts and visualizations
- ⚡ Asynchronous task processing
- 🗄️ PostgreSQL database for data persistence
- 🔴 Redis for task queue management

## Tech Stack

- **Backend**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL + SQLAlchemy (Async)
- **Task Queue**: Redis + ARQ
- **AI**: Google Gemini 1.5 Flash
- **Crawling**: httpx + BeautifulSoup4
- **Frontend**: Streamlit (MVP) → React/Vue (Production)

## Project Structure

```
web_analyzer/
├── app/
│   ├── api/              # API endpoints
│   ├── models/           # Database models
│   ├── services/         # Business logic
│   ├── crawlers/         # Web crawling logic
│   └── analyzers/        # AI analysis logic
├── core/
│   ├── config.py         # Configuration settings
│   ├── database.py       # Database connection
│   └── worker.py         # ARQ worker settings
├── data/                 # Data storage
├── tests/                # Test files
├── .env                  # Environment variables
├── docker-compose.yml    # Docker services
├── Dockerfile            # Container image
└── requirements.txt      # Python dependencies
```

## Quick Start

### Prerequisites

- Docker & Docker Compose
- Python 3.11+ (for local development)
- Google Gemini API Key

### Installation

1. **Clone the repository**
```bash
cd web_analyzer
```

2. **Configure environment variables**
```bash
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

3. **Start with Docker**
```bash
docker-compose up -d
```

4. **Access the API**
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### Local Development

1. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Start services manually**
```bash
# Start PostgreSQL and Redis
docker-compose up -d postgres redis

# Run migrations (if needed)
# Start backend
uvicorn app.main:app --reload

# In another terminal, start worker
arq core.worker.WorkerSettings
```

## Usage

### Create Analysis Task

```bash
curl -X POST "http://localhost:8000/api/tasks/" \
  -H "Content-Type: application/json" \
  -d '{
    "website_url": "https://example.com",
    "topic": "Artificial Intelligence",
    "start_date": "2024-01-01T00:00:00",
    "end_date": "2024-12-31T23:59:59",
    "user_language": "en"
  }'
```

### Get Task Status

```bash
curl "http://localhost:8000/api/tasks/{task_id}"
```

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   User UI   │────▶│  FastAPI API │────▶│  PostgreSQL │
│ (Streamlit) │◀────│   (Backend)  │◀────│   (Data)    │
└─────────────┘     └──────┬───────┘     └─────────────┘
                           │
                           ▼
                     ┌──────────────┐
                     │    Redis     │
                     │  (Task Queue)│
                     └──────┬───────┘
                            │
                            ▼
                     ┌──────────────┐
                     │ ARQ Worker   │
                     │ (Background) │
                     └──────┬───────┘
                            │
              ┌─────────────┴─────────────┐
              ▼                           ▼
       ┌──────────────┐          ┌──────────────┐
       │   Crawler    │          │  AI Analyzer │
       │  (httpx+BS4) │          │  (Gemini)    │
       └──────────────┘          └──────────────┘
```

## Phases

- ✅ **Phase 1**: Project Setup & Infrastructure
- 🔄 **Phase 2**: Smart Crawling Engine
- ⏳ **Phase 3**: AI Analyzer Integration
- ⏳ **Phase 4**: Task Queue & Background Processing
- ⏳ **Phase 5**: Dashboard & Reporting
- ⏳ **Phase 6**: Optimization & Deployment

## License

MIT

## Support

For issues and questions, please open an issue on GitHub.
