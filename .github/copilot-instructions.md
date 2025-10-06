# NEXUS Copilot Guide

## Repository map
- Monorepo with `backend/` (FastAPI) and `frontend/` (Next.js 15 + React 19 + Tailwind 4).
- Prefer `backend/main_v2.py` (service layer) over legacy `main.py`; both still ship and share Gmail+AI features.
- Docs live under `docs/` (see `EMAIL_RENDERER_GUIDE.md`, `STARTUP_GUIDE.md`) for deep dives referenced below.

## Backend essentials
- `main_v2.py` boots FastAPI 2.0 app with `/api/v1` prefix, lifespan logging, and central exception handling (`src/core`).
- Settings come from `.env` via `src/core/config.py`; update `BACKEND_CORS_ORIGINS`, `OLLAMA_MODEL`, `HOST/PORT` here.
- Routers live in `src/api/v1/endpoints`; add features by extending services in `src/services` then exposing via thin endpoint modules.
- Legacy `main.py` exposes `/api/*` routes directly from `backend/routers` and is still needed for quick smoke checks.

## Gmail integration
- `credentials.json` + `token.json` sit in `backend/`; corrupted tokens are auto-deleted and regenerate via `/api/gmail/auth/*`.
- `GmailService` handles OAuth, caching, and label management; prefer calling it from `EmailService` rather than hitting Google SDK in endpoints.
- Batch/list endpoints return `EmailList` Pydantic models with `body` included; TypeScript `Email` mirrors shape (keep alias `from_` vs `from`).

## AI and Ollama
- `src/services/ai_service.py` centralizes prompts, JSON extraction, and fallbacks; all AI endpoints pass dictionaries with `by_alias=True`.
- Default model comes from `settings.OLLAMA_MODEL` (ships as `llama3.1:8b`); the older `backend/services/ollama_service.py` hardcodes `gemma3:latest` for legacy API.
- Windows `start.bat` still checks/pulls `llama3.1:8b`; adjust the script or `.env` if you switch models to avoid mismatch.

## Frontend patterns
- Next.js 15 app in `frontend/src/app/page.tsx` renders `NexusDashboard` inside Theme/Layout providers; no global state library.
- API base lives in `frontend/src/components/config.ts`; set to `/api/v1` when using `main_v2`, `/api` for legacy backend.
- `EmailContentRenderer` + `email/rendering/*` normalize, sanitize, style, and annotate content (OTP banners, offer cards, tracking warnings).
- Analysis caching sits in `EmailDetail` and friends; pass AI results down via props rather than re-fetching.

## Developer workflows
- Primary start path: run `start.bat` (or `start-quick.bat`) which bootstraps Ollama, prompts for backend flavor, then launches front/back.
- Manual dev: `conda activate mail && python main_v2.py` from `backend/`; `npm run dev` from `frontend/`.
- Health checks: `GET /api/health` (legacy) vs `/api/v1/ai/health`/`/api/v1/gmail/auth/status` (new stack).
- Smoke scripts: `python test_setup.py` validates creds/Ollama, `python test_ai_api.py` hits AI endpoints, `python test_model_performance.py` benchmarks models.

## Pitfalls & tips
- Delete `backend/token.json` if OAuth breaks; services recreate it.
- Keep responses JSON-only from AI; regex extractor expects braces—avoid extra prose in service prompts.
- When adding endpoints, wire Pydantic responses first and update matching TS types under `frontend/src/components/types.ts`.

## Reference checklist
- Backend patterns: `src/services/email_service.py`, `src/core/exceptions.py`, `backend/routers` (legacy).
- Frontend UI: `components/layout/NexusDashboard.tsx`, `components/email/EmailDetail.tsx`, `components/ui` shared primitives.
- Renderer docs & regressions: `docs/guides/EMAIL_RENDERER_GUIDE.md`, `docs/email-renderer-regression-plan.md`.
