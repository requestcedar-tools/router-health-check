import json
import os
import urllib.request

API_BASE = "https://router-us.knowledgeops.io/v1"
PROJECT_KEY = os.environ.get("ROUTER_API_KEY", "sk-proj-bGfODUz91o71MovwOClSJAM3hVIQ3bVW4xBVBbvaHtjlL1Ky")

payload = json.dumps({
    "model": "gpt-6-sol",
    "messages": [{"role": "user", "content": "Return a one-sentence health check."}],
    "max_tokens": 120,
}).encode()
request = urllib.request.Request(
    API_BASE + "/chat/completions",
    data=payload,
    headers={"Authorization": "Bearer " + PROJECT_KEY, "Content-Type": "application/json"},
)
with urllib.request.urlopen(request, timeout=30) as response:
    print(json.load(response)["choices"][0]["message"]["content"])
