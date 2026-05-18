import json
import os
from datetime import datetime

EPISODIC_MEMORY_FILE = "episodic_memory.json"

def load_episodes() -> list:
    if os.path.exists(EPISODIC_MEMORY_FILE):
        with open(EPISODIC_MEMORY_FILE, "r") as f:
            return json.load(f)
    return []

def store_episode(query: str, tools_used: list, outcome: str):
    episodes = load_episodes()
    episode = {
        "timestamp": datetime.now().isoformat(),
        "query": query,
        "tools_used": tools_used,
        "outcome": outcome
    }
    episodes.append(episode)
    with open(EPISODIC_MEMORY_FILE, "w") as f:
        json.dump(episodes, f, indent=4)

def get_recent_episodes(limit: int = 3) -> list:
    episodes = load_episodes()
    return episodes[-limit:]
