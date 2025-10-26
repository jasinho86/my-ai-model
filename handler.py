import json

def handler(event, context):
    body = event.get("body", {})
    name = body.get("name", "World")
    return {
        "statusCode": 200,
        "body": json.dumps({"message": f"Hello, {name}! Your model is working."})
    }
