from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

defaults = {
    "port": 8000,
    "workers": 1,
    "debug": False,
    "log_level": "info",
    "api_key": "default-secret-000",
}

# config.development.yaml
yaml_cfg = {
    "debug": True,
    "log_level": "warning",
}

# .env
env_file = {
    "workers": 12,          # NUM_WORKERS
    "debug": True,          # APP_DEBUG
    "api_key": "key-xhrri1bfy2",
}

# OS env
os_cfg = {
    "port": 8594,
    "log_level": "warning",
}


def to_bool(v):
    return str(v).strip().lower() in ("true", "1", "yes", "on")


@app.get("/")
def root():
    return {"status": "ok"}


@app.get("/effective-config")
def effective_config(
    set: List[str] = Query(default=[])
):
    cfg = {}

    # precedence:
    cfg.update(defaults)
    cfg.update(yaml_cfg)
    cfg.update(env_file)
    cfg.update(os_cfg)

    # CLI overrides
    for item in set:
        if "=" not in item:
            continue

        key, value = item.split("=", 1)

        if key == "port":
            cfg["port"] = int(value)

        elif key == "workers":
            cfg["workers"] = int(value)

        elif key == "debug":
            cfg["debug"] = to_bool(value)

        elif key == "log_level":
            cfg["log_level"] = value

        elif key == "api_key":
            cfg["api_key"] = value

        else:
            cfg[key] = value

    # always mask secret
    cfg["api_key"] = "****"

    return {
        "port": int(cfg["port"]),
        "workers": int(cfg["workers"]),
        "debug": bool(cfg["debug"]),
        "log_level": str(cfg["log_level"]),
        "api_key": "****",
    }
