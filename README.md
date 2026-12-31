# ResearchMate

Upload research papers as PDFs, ask questions, and get answers cited by file name and page number.

**Live app:** https://researchmate-ten.vercel.app (needs an access key)

## Features

- Upload, list and delete PDFs
- Cited answers, or "Not found in your documents" when the papers don't answer
- One shared access key
- Chat limited to 10 questions per minute

## How it works

1. Text is extracted from each PDF page and split into 220-word chunks with a 40-word overlap.
2. Each chunk is embedded with `BAAI/bge-small-en-v1.5` and stored in pgvector.
3. A question is embedded, and the 6 closest chunks are retrieved.
4. The model answers from those chunks only. File names and page numbers come from the database.

| Part | Tools |
| --- | --- |
| Backend | Python, FastAPI, psycopg |
| Database | PostgreSQL + pgvector (Docker locally, Neon online) |
| Model | Ollama (local), Groq (online) |
| Frontend | React + Vite |
| Hosting | Vercel (frontend), Render (backend), Neon (database) |

## Run locally

You need Git, Conda, Node.js, Docker and Ollama.

**First time only**

```bash
git clone https://github.com/chiragd-guess/researchmate.git
cd researchmate
conda create -n researchmate python=3.12 -y
conda activate researchmate
pip install -r backend/requirements.txt
ollama pull qwen3.5:4b
docker run -d --name rm-db -e POSTGRES_PASSWORD=dev -p 5433:5432 pgvector/pgvector:pg17
sleep 5
docker exec -i rm-db psql -U postgres < backend/schema.sql
```

**Terminal 1: backend** (Docker and Ollama running)

```bash
conda activate researchmate
docker start rm-db
export DATABASE_URL="postgresql://postgres:dev@localhost:5433/postgres"
export LLM_BASE_URL=http://localhost:11434/v1
export LLM_MODEL=qwen3.5:4b
export ACCESS_KEY=devkey
uvicorn main:app --app-dir backend --reload
```

**Terminal 2: frontend**

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173/#library and enter `devkey`.

## Deployment

**Neon:** create a database and run `backend/schema.sql` once.

**Render** (root directory `backend`, uses the Dockerfile):

| Variable | Value |
| --- | --- |
| `DATABASE_URL` | Neon connection string |
| `LLM_BASE_URL` | `https://api.groq.com/openai/v1` |
| `LLM_MODEL` | `openai/gpt-oss-20b` |
| `LLM_API_KEY` | your Groq key |
| `LLM_REASONING_EFFORT` | `low` |
| `ACCESS_KEY` | a long random string |
| `CORS_ORIGIN` | the Vercel address, with no trailing slash |

**Vercel** (root directory `frontend`):

| Variable | Value |
| --- | --- |
| `VITE_API_URL` | the Render address, with no trailing slash |

`VITE_` values are visible to anyone using the site, so never put a secret in one.

## Tests

```bash
python -m pytest backend
```

`python backend/eval.py` runs the 20 questions in `backend/questions.json` and reports page hits and correct "not found" replies. It needs the backend variables above and the matching papers in the database.

## Limitations

- PDFs must contain text (no scans), up to 10 MB and 30 pages.
- Tables and equations may extract badly.
- Only 6 passages are retrieved, so questions across many papers may miss some.
- Everyone with the access key shares one library, so upload only public papers.
- Free hosting sleeps when idle, so the first request can be slow.

## Contributing

Work on a branch, never on `main`. Open a pull request, get it reviewed, and merge only when checks pass. Never commit keys or `.env` files.

## License

[AGPL-3.0](LICENSE)
