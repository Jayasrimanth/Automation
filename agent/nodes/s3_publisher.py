import os
import boto3
from botocore.exceptions import NoCredentialsError
from agent.state import AgentState

def publish_s3(state: AgentState) -> dict:
    """
    Uploads the composed video to an AWS S3 bucket.
    """
    print("--- UPLOADING TO S3 ---")
    video_path = state.get("composed_video_path")
    if not video_path or not os.path.exists(video_path):
        print("No video file found to upload to S3.")
        return {"s3_url": "error: no file"}

    bucket_name = os.getenv("AWS_S3_BUCKET_NAME")
    s3_file_name = os.path.basename(video_path)
    
    s3 = boto3.client(
        's3',
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_REGION")
    )

    try:
        print(f"Uploading {video_path} to s3://{bucket_name}/{s3_file_name}...")
        s3.upload_file(video_path, bucket_name, s3_file_name)
        s3_url = f"https://{bucket_name}.s3.{os.getenv('AWS_REGION')}.amazonaws.com/{s3_file_name}"
        print(f"Upload Successful: {s3_url}")
        return {"s3_url": s3_url}
    except FileNotFoundError:
        print("The file was not found")
        return {"s3_url": "error: file not found"}
    except NoCredentialsError:
        print("Credentials not available")
        return {"s3_url": "error: no credentials"}
    except Exception as e:
        print(f"S3 Upload failed: {e}")
        return {"s3_url": f"error: {str(e)}"}
