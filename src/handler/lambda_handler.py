import json
import os

def lambda_handler(event, context):
    body = event.get("body")
    if isinstance(body, str):
        try:
            body = json.loads(body)
        except Exception:
            body = {"raw": body}

    prompt = body.get("prompt", "no prompt provided") if isinstance(body, dict) else "no prompt provided"

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Agentic workflow entrypoint placeholder",
            "received_prompt": prompt,
            "artifact_bucket": os.environ.get("ARTIFACT_BUCKET")
        })
    }
