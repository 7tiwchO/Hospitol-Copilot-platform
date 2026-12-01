# n8n Orchestration — Hospital Copilot

This directory contains the workflow generator (`build_workflows.py`) and importable n8n workflow definitions (`workflows/*.json`) for the 15 workflows exposed in `GET /api/agents/map`.

## Architecture

- **Detection & Severity**: Always deterministic inside the FastAPI backend (`dashboard/app/clinical/` and `dashboard/app/agents/plans.py`).
- **LLM Reasoning & Escalation**: Delegated to n8n when `N8N_ENABLED=true` and `{N8N_BASE_URL}/healthz` responds `200 OK`.
- **Automatic Local Fallback**: When n8n is disabled or unreachable, `dashboard/app/orchestration.py` executes the exact same prompt specification locally via `AnthropicLlm` or `MockLlm`.
- **Outbound Pseudonymization**: All webhook payloads pass through `privacy.outbound("n8n", payload)` before leaving the platform.

## Security Configuration

1. **Webhook Secret (`N8N_WEBHOOK_SECRET`)**: Configure an n8n Header Auth credential matching `X-Hospital-Secret`.
2. **Service Token (`PLATFORM_SERVICE_TOKEN`)**: Configure an n8n HTTP Header Auth credential sending `Authorization: Bearer <PLATFORM_SERVICE_TOKEN>` so n8n can call `/api/agents/result`, `/api/agents/log`, `/api/risks/{id}/plan`, `/api/risks/{id}/escalate`, and `/api/shift-reports`.
3. **Anthropic Credential**: Store `ANTHROPIC_API_KEY` inside n8n credentials (`anthropicApi`), never inside exported workflow JSON files.

## Regenerating Workflows

```bash
python n8n/build_workflows.py
```
