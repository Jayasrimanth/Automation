import os
import googleapiclient.discovery
import googleapiclient.errors
from googleapiclient.http import MediaFileUpload
from agent.state import AgentState

def publish_youtube(state: AgentState) -> dict:
    """
    Uploads video + thumbnail to YouTube via Data API v3.
    """
    print("--- PUBLISHING TO YOUTUBE ---")
    api_service_name = "youtube"
    api_version = "v3"
    
    # Real implementation would use the YOUTUBE_CLIENT_ID / SECRET from env
    # For now, this is the shell of the upload logic
    
    video_path = state.get("composed_video_path")
    thumbnail_path = state.get("thumbnail_path")
    topic = state.get("selected_topic", "AI Trend")
    
    # (Imagine youtube setup here using OAuth)
    # youtube = googleapiclient.discovery.build(api_service_name, api_version, credentials=credentials)
    
    print(f"Uploading {video_path} to YouTube with topic {topic}...")
    # Real upload logic here using MediaFileUpload
    
    youtube_url = f"https://youtube.com/watch?v=mock_url"
    return {"youtube_url": youtube_url}

def publish_instagram(state: AgentState) -> dict:
    """
    Publishes to Instagram Reels via Meta Graph API.
    """
    print("--- PUBLISHING TO INSTAGRAM ---")
    video_path = state.get("composed_video_path")
    topic = state.get("selected_topic", "AI Trend")
    
    # Real implementation would call the Meta graph API
    # 1. Upload video to a public URL (or Meta container)
    # 2. Check status until 'FINISHED'
    # 3. Publish container
    
    print(f"Uploading {video_path} to Instagram Reels...")
    
    instagram_url = f"https://instagram.com/reels/mock_url"
    return {"instagram_url": instagram_url}
