from typing import List, TypedDict, Optional
from datetime import datetime

class AgentState(TypedDict):
    run_id: str
    timestamp: datetime
    raw_trends: List[dict]
    selected_topic: str
    script_json: dict
    audio_path: str
    video_clips: List[str]
    composed_video_path: str
    thumbnail_path: str
    youtube_url: str
    instagram_url: str
    s3_url: str
    published_topics: List[str]
    error_log: List[str]
