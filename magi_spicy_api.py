"""Minimal client for the Magi 2 Spicy endpoints on Muapi (https://muapi.ai/magi-spicy)."""
import os
import time

import requests

BASE = "https://api.muapi.ai/api/v1"


def _headers():
    return {"x-api-key": os.environ["MUAPI_API_KEY"]}


def generate(mode: str, payload: dict, timeout: int = 900) -> list:
    """mode: text-to-video, image-to-video or reference-to-video. Returns output URLs."""
    r = requests.post(f"{BASE}/magi-2-spicy-{mode}", json=payload, headers=_headers(), timeout=60)
    r.raise_for_status()
    request_id = r.json()["request_id"]
    deadline = time.time() + timeout
    while time.time() < deadline:
        res = requests.get(f"{BASE}/predictions/{request_id}/result", headers=_headers(), timeout=60)
        res.raise_for_status()
        data = res.json()
        if data.get("status") == "completed":
            return data["outputs"]
        if data.get("status") == "failed":
            raise RuntimeError(data.get("error") or "generation failed")
        time.sleep(10)
    raise TimeoutError(request_id)
