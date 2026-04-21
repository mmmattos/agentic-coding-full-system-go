# Agentic Go + React Fullstack Generator

This repository contains an agent capable of generating a full-stack system:

- Go backend (Clean Architecture)
- React frontend
- Unit tests + validation loop

## Run Agent

```bash
python -m venv .venv
source .venv/bin/activate
pip install openai requests
python -m agent.main
```

## Run Generated System

Backend:
```bash
cd backend
go mod init backend
go mod tidy
go run ./cmd/server
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

## Run Tests
```bash
go test ./...
```
