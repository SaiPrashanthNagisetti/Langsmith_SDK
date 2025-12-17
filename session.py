import uuid
from datetime import datetime, timezone
from langsmith_api import create_run

_CURRENT_SESSION_RUN_ID = None

def _new_id() -> str:
    return uuid.uuid4().hex

def start_session() -> dict:
    global _CURRENT_SESSION_RUN_ID

    run_id = _new_id()
    now = datetime.now(timezone.utc).isoformat()

    payload = {
        "id": run_id,
        "name": "chat_session",
        "run_type": "chain",
        "inputs": {},
        "start_time": now,
        "session_name": "Demo Using API",
        "tags": ["chat"],
        "metadata": {
            "session_id": run_id,
            "project": "Demo Using API",
            "model": "gemma3-1b",
            "provider": "ollama",
            "type": "chat_session",
        },
    }

    create_run(payload)
    print("Trace sent at", now)

    _CURRENT_SESSION_RUN_ID = run_id
    return {"run_id": run_id}

def log_child_run(
    run_name: str,
    run_type: str,
    inputs: dict,
    outputs: dict,
    metadata: dict | None = None,
):
    if not _CURRENT_SESSION_RUN_ID:
        raise RuntimeError("Session not started")

    run_id = _new_id()
    now = datetime.now(timezone.utc).isoformat()

    payload = {
        "id": run_id,
        "parent_run_id": _CURRENT_SESSION_RUN_ID,
        "name": run_name,
        "run_type": run_type,
        "inputs": inputs,
        "outputs": outputs,
        "start_time": now,
        "end_time": now,
        "session_name": "Demo Using API",
        "metadata": {
            "session_id": _CURRENT_SESSION_RUN_ID,
            **(metadata or {}),
        },
    }

    create_run(payload)
    print("Trace sent at", now)
