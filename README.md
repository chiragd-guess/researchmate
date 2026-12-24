# ResearchMate

Upload PDF research papers, ask questions, and get answers cited by file name and page number.

> **Status:** early development. The features below are planned, not finished.

## Planned features

- Upload, list and delete PDFs
- Ask a question and get a cited answer
- "Not found in your documents" when the papers don't answer it
- Simple web page, protected by one shared access key
- A few tests and a public deployment

## Tech stack

| Part | Tools |
| --- | --- |
| Backend | Python, FastAPI, psycopg |
| Database | PostgreSQL + pgvector (Docker locally, Neon online) |
| Embeddings | FastEmbed, `BAAI/bge-small-en-v1.5` |
| Model | Ollama (local), Groq (online) |
| Frontend | React + Vite |
| Hosting | Vercel, Render, Neon |

## Project structure

```
backend/    API, PDF processing, search, model calls, tests
frontend/   React app
```

## Setup

You need Git, GitHub CLI and Conda. Ollama is needed to run the model locally.

**First time only**

```bash
gh repo clone YOUR_USERNAME/researchmate
cd researchmate
conda create -n researchmate python=3.12 -y
conda activate researchmate
python -m pip install -r backend/requirements.txt
```

**In every new terminal**

```bash
conda activate researchmate
```

Your prompt should show `(researchmate)`, not `(base)`.

**When `requirements.txt` changes**

```bash
python -m pip install -r backend/requirements.txt
```

To add a package, put it in `backend/requirements.txt` with its exact version (`name==version`) and commit it in the same PR as the code that needs it.

## Daily Git workflow

Follow these steps for every new task.

**1. Get the latest code**

```bash
git switch main
git pull
```

**2. Create a branch for your task**

```bash
git switch -c feature/your-feature-name
# example: git switch -c feature/health-endpoint
```

**3. Write your code** on this branch, never on `main`.

**4. Check and stage your changes**

```bash
git status     # make sure no .env files or keys are listed
git add .
```

**5. Commit**

```bash
git commit -m "Describe your change"
```

**6. Push your branch**

```bash
git push -u origin HEAD
```

**7. Open a pull request**

```bash
gh pr create --fill
```

**8. Review and merge.** The other developer reviews the PR the same day, requests changes if needed, and merges it once it's ready.

### If your PR has a merge conflict

```bash
git switch your-branch-name
git pull --no-rebase origin main
# fix the marked lines in the conflicted files, then:
git add .
git commit -m "Resolve merge conflict"
git push
```

## Rules

- Never work directly on `main`.
- Pull the latest `main` before starting a task.
- Use one branch per feature or task.
- Never merge untested code.
- Write clear, descriptive commit messages.
- Never commit API keys, access keys or `.env` files.
- Upload only public papers: everyone with the access key sees the same library.

**Goal:** keep `main` stable while both developers work independently.

## License

[AGPL-3.0](LICENSE)
