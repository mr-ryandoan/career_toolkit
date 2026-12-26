import os
import boto3


class MockEnterpriseS3Client:
    """Simple CRUD operations for one mock enterprise S3 bucket."""

    def __init__(self, bucket):
        self.bucket = bucket
        self.s3 = boto3.client("s3", endpoint_url=os.getenv("S3_ENDPOINT_URL"))

    def create_object(self, key, data):
        self.s3.put_object(Bucket=self.bucket, Key=key, Body=data)

    def read_object(self, key):
        response = self.s3.get_object(Bucket=self.bucket, Key=key)
        return response["Body"].read()

    def update_object(self, key, data):
        # head_object raises if the key does not exist, so update never creates by accident.
        self.s3.head_object(Bucket=self.bucket, Key=key)
        self.s3.put_object(Bucket=self.bucket, Key=key, Body=data)

    def delete_object(self, key):
        self.s3.delete_object(Bucket=self.bucket, Key=key)

    def list_objects(self, prefix=""):
        keys = []
        response = self.s3.list_objects_v2(Bucket=self.bucket, Prefix=prefix)
        for item in response.get("Contents", []):
            keys.append(item["Key"])
        return keys