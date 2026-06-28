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

config = {
    "port": 8000,
    "workers": 1,
    "debug": False,
    "log_level": "info",
    "api_key": "default-secret-000",
}

config.update({
    "debug": True,
    "log_level": "warning",
})

config["workers"] = 12
config["debug"] = True
config["api_key"] = "key-xhrri1bfy2"

config["port"] = 8594
config["log_level"] = "warning"


def to_bool(v):
    return str(v).lower() in ["true", "1", "yes", "on"]


@app.get("/")
def home():
    return {"status": "ok"}


@app.get("/effective-config")
def effective_config(set: List[str] = Query(default=[])):
    cfg = config.copy()

    for item in set:
        if "=" not in item:
            continue

        key, value = item.split("=", 1)

        if key in ["port", "workers"]:
            cfg[key] = int(value)

        elif key == "debug":
            cfg[key] = to_bool(value)

        else:
            cfg[key] = value

    cfg["api_key"] = "****"

    return cfg
