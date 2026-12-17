import json, os, uuid
import boto3
from botocore.config import Config

REGION = os.environ["AWS_REGION"]
BUCKET = os.environ["BUCKET"]
CODE = os.environ["PASSCODE"]
s3 = boto3.client("s3", region_name=REGION,
                  endpoint_url=f"https://s3.{REGION}.amazonaws.com",
                  config=Config(signature_version="s3v4"))
table = boto3.resource("dynamodb").Table("notes")


def reply(status, body):
    return {"statusCode": status, "headers": {"Content-Type": "application/json"},
            "body": json.dumps(body)}


def lambda_handler(event, context):
    method = event["requestContext"]["http"]["method"]
    if method == "GET":
        items = table.scan()["Items"]
        for item in items:
            item["url"] = s3.generate_presigned_url(
                "get_object", Params={"Bucket": BUCKET, "Key": item["id"]}, ExpiresIn=3600)
        return reply(200, items)
    if method == "POST":
        try:
            data = json.loads(event["body"])
            if data.get("code") != CODE:
                return reply(403, {"error": "wrong passcode"})
            item = {k: str(data[k])[:80] for k in ("title", "subject", "author")}
        except (KeyError, TypeError, ValueError, AttributeError):
            return reply(400, {"error": "bad request"})
        item["id"] = f"{uuid.uuid4()}.pdf"
        url = s3.generate_presigned_url(
            "put_object",
            Params={"Bucket": BUCKET, "Key": item["id"], "ContentType": "application/pdf"},
            ExpiresIn=300)
        table.put_item(Item=item)
        return reply(200, {"uploadUrl": url})
    return reply(405, {"error": "method not allowed"})
