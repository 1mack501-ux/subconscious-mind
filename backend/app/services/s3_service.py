import os
import boto3
from botocore.exceptions import ClientError
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    R2_BUCKET_NAME: str = "subconscious-mind-assets"
    R2_ACCOUNT_ID: str = ""
    R2_ACCESS_KEY_ID: str = ""
    R2_SECRET_ACCESS_KEY: str = ""
    
    @property
    def R2_ENDPOINT_URL(self):
        if not self.R2_ACCOUNT_ID:
            return None
        return f"https://{self.R2_ACCOUNT_ID}.r2.cloudflarestorage.com"

settings = Settings()

class S3Service:
    def __init__(self):
        if settings.R2_ENDPOINT_URL:
            self.s3_client = boto3.client(
                service_name="s3",
                endpoint_url=settings.R2_ENDPOINT_URL,
                aws_access_key_id=settings.R2_ACCESS_KEY_ID,
                aws_secret_access_key=settings.R2_SECRET_ACCESS_KEY,
                region_name="auto",
            )
        else:
            print("S3 configuration missing, using mock client")
            self.s3_client = None

    def upload_file(self, local_path: str, object_name: str = None):
        if object_name is None:
            object_name = os.path.basename(local_path)

        if not self.s3_client:
            print(f"MOCK UPLOAD: {local_path} -> {object_name}")
            return f"https://mock-r2.com/{object_name}"

        try:
            self.s3_client.upload_file(local_path, settings.R2_BUCKET_NAME, object_name)
            return f"{settings.R2_ENDPOINT_URL}/{settings.R2_BUCKET_NAME}/{object_name}"
        except ClientError as e:
            print(f"Error uploading file: {e}")
            return None

    def get_presigned_url(self, object_name: str, expiration: int = 3600):
        if not self.s3_client:
            return f"https://mock-r2.com/{object_name}?signed=true"
            
        try:
            response = self.s3_client.generate_presigned_url(
                "get_object",
                Params={"Bucket": settings.R2_BUCKET_NAME, "Key": object_name},
                ExpiresIn=expiration,
            )
            return response
        except ClientError as e:
            print(f"Error generating presigned URL: {e}")
            return None

s3_service = S3Service()
