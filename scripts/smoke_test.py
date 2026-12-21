import json
import urllib.request

request = urllib.request.Request(
    "http://localhost:8000/v1/query",
    data=b'{"question":"What is the refund policy?","tenant_id":"demo","top_k":3}',
    headers={"content-type": "application/json", "x-api-key": "local-development-key"},
    method="POST",
)
with urllib.request.urlopen(request, timeout=10) as response:
    body = json.load(response)
assert "answer" in body, body
print(json.dumps(body, indent=2))
