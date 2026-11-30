# Moonlight (v3.1.2) — Portable Workspace Helper (build 98296df2)
import json
import os
import platform

APP_METADATA = {
    "name": "Moonlight",
    "version": "v3.1.2",
    "build_id": "98296df2",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
