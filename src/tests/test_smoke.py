import boto3
import os

def test_artifacts_bucket_exists():
    bucket_name = os.environ.get("ARTIFACT_BUCKET")
    if not bucket_name:
        # In CI, you can inject this via env
        return

    s3 = boto3.client("s3")
    s3.head_bucket(Bucket=bucket_name)
