"""Generate importable n8n workflow JSON files from `dashboard/app/agents/specs.py`."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "dashboard"))

from app.agents.specs import SPECS, V1_WORKFLOWS, build_prompt  # noqa: E402

OUT_DIR = Path(__file__).resolve().parent / "workflows"


def _webhook_path(name: str) -> str:
    if name == "risk-triage":
        return "risk-created"
    if name == "risk-verify":
        return "staff-left"
    return SPECS.get(name, {}).get("webhook", name)


def _v1_workflow(entry: dict[str, str]) -> dict[str, Any]:
    name = entry["workflow"]
    wh_path = _webhook_path(name)
    nodes: list[dict[str, Any]] = [
        {
            "id": "1",
            "name": "Webhook Trigger",
            "type": "n8n-nodes-base.webhook",
            "typeVersion": 2,
            "position": [240, 300],
            "parameters": {
                "httpMethod": "POST",
                "path": wh_path,
                "authentication": "headerAuth",
                "responseMode": "onReceived",
            },
        },
        {
            "id": "2",
            "name": "Anthropic Claude",
            "type": "n8n-nodes-base.httpRequest",
            "typeVersion": 4,
            "position": [500, 300],
            "parameters": {
                "method": "POST",
                "url": "https://api.anthropic.com/v1/messages",
                "authentication": "predefinedCredentialType",
                "nodeCredentialType": "anthropicApi",
                "sendHeaders": True,
                "headerParameters": {
                    "parameters": [
                        {"name": "anthropic-version", "value": "2023-06-01"},
                        {"name": "content-type", "value": "application/json"},
                    ]
                },
                "jsonBody": "={{ JSON.stringify({ model: $json.llm_model || 'claude-sonnet-5-5', max_tokens: 4000, messages: [{ role: 'user', content: JSON.stringify($json) }] }) }}",
            },
        },
        {
            "id": "3",
            "name": "Callback Platform",
            "type": "n8n-nodes-base.httpRequest",
            "typeVersion": 4,
            "position": [760, 300],
            "parameters": {
                "method": "POST",
                "url": f"={{ ($json.platform_url || $env.PLATFORM_URL || 'http://localhost:8000') + '/api/agents/log' }}",
                "authentication": "predefinedCredentialType",
                "nodeCredentialType": "httpHeaderAuth",
                "sendBody": True,
                "jsonBody": "={{ JSON.stringify({ agent: '" + name + "', room: $json.room || null, input: 'webhook " + wh_path + "', output: 'completed' }) }}",
            },
        },
    ]
    connections = {
        "Webhook Trigger": {"main": [[{"node": "Anthropic Claude", "type": "main", "index": 0}]]},
        "Anthropic Claude": {"main": [[{"node": "Callback Platform", "type": "main", "index": 0}]]},
    }
    if name == "risk-triage":
        nodes.append(
            {
                "id": "4",
                "name": "Wait For Ack",
                "type": "n8n-nodes-base.wait",
                "typeVersion": 1,
                "position": [1020, 300],
                "parameters": {"resume": "webhook", "amount": "={{ $json.wait_seconds || 120 }}", "unit": "seconds"},
            }
        )
        connections["Callback Platform"] = {"main": [[{"node": "Wait For Ack", "type": "main", "index": 0}]]}

    return {
        "name": name,
        "active": False,
        "nodes": nodes,
        "connections": connections,
        "settings": {"executionOrder": "v1"},
        "meta": {"agent": entry["agent"], "title": entry["title"], "trigger": entry["trigger"]},
    }


def _spec_workflow(name: str, spec: dict[str, Any]) -> dict[str, Any]:
    system_prompt, _ = build_prompt(name, {})
    wh_path = spec.get("webhook", name)
    nodes = [
        {
            "id": "1",
            "name": "Webhook Trigger",
            "type": "n8n-nodes-base.webhook",
            "typeVersion": 2,
            "position": [240, 300],
            "parameters": {
                "httpMethod": "POST",
                "path": wh_path,
                "authentication": "headerAuth",
                "responseMode": "onReceived",
            },
        },
        {
            "id": "2",
            "name": "Anthropic Claude",
            "type": "n8n-nodes-base.httpRequest",
            "typeVersion": 4,
            "position": [500, 300],
            "parameters": {
                "method": "POST",
                "url": "https://api.anthropic.com/v1/messages",
                "authentication": "predefinedCredentialType",
                "nodeCredentialType": "anthropicApi",
                "sendHeaders": True,
                "headerParameters": {
                    "parameters": [
                        {"name": "anthropic-version", "value": "2023-06-01"},
                        {"name": "content-type", "value": "application/json"},
                    ]
                },
                "jsonBody": json.dumps(
                    {
                        "model": "={{ $json.llm_model || 'claude-sonnet-5-5' }}",
                        "max_tokens": spec.get("max_tokens", 8000),
                        "system": system_prompt,
                        "messages": [{"role": "user", "content": "={{ JSON.stringify($json.context || {}) }}"}],
                    },
                    ensure_ascii=False,
                ),
            },
        },
        {
            "id": "3",
            "name": "Deliver Result",
            "type": "n8n-nodes-base.httpRequest",
            "typeVersion": 4,
            "position": [760, 300],
            "parameters": {
                "method": "POST",
                "url": "={{ ($json.platform_url || $env.PLATFORM_URL || 'http://localhost:8000') + '/api/agents/result' }}",
                "authentication": "predefinedCredentialType",
                "nodeCredentialType": "httpHeaderAuth",
                "sendBody": True,
                "jsonBody": "={{ JSON.stringify({ workflow: '" + name + "', ref: $json.ref, result: $json.result || null, room: $json.room || null, risk_id: $json.risk_id || null }) }}",
            },
        },
    ]
    return {
        "name": name,
        "active": False,
        "nodes": nodes,
        "connections": {
            "Webhook Trigger": {"main": [[{"node": "Anthropic Claude", "type": "main", "index": 0}]]},
            "Anthropic Claude": {"main": [[{"node": "Deliver Result", "type": "main", "index": 0}]]},
        },
        "settings": {"executionOrder": "v1"},
        "meta": {"agent": spec["agent"], "title": spec["title"], "format": spec["format"]},
    }


def build_all() -> list[Path]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for entry in V1_WORKFLOWS:
        path = OUT_DIR / f"{entry['workflow']}.json"
        path.write_text(json.dumps(_v1_workflow(entry), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        written.append(path)
    for name, spec in SPECS.items():
        path = OUT_DIR / f"{name}.json"
        path.write_text(json.dumps(_spec_workflow(name, spec), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        written.append(path)
    return written


if __name__ == "__main__":
    files = build_all()
    print(f"Generated {len(files)} workflow files in {OUT_DIR}")
