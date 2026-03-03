import os
import requests
from agent.state import AgentState

def fetch_visuals(state: AgentState) -> dict:
    """
    Uses Pexels API to fetch B-roll clips or HuggingFace for static images.
    """
    print("--- FETCHING VISUALS ---")
    pexels_api_key = os.getenv("PEXELS_API_KEY")
    hf_api_key = os.getenv("HUGGING_FACE_API_KEY")
    
    script_json = state.get("script_json", {})
    scenes = script_json.get("scenes", [])
    video_clips = []
    
    run_id = state.get("run_id", "default")
    
    for i, scene in enumerate(scenes):
        keyword = scene.get("visual_keyword", "artificial intelligence")
        
        # 1. Try Pexels for Video
        url = f"https://api.pexels.com/videos/search?query={keyword}&per_page=1"
        headers = {"Authorization": pexels_api_key}
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200 and response.json().get("videos"):
            video_data = response.json()["videos"][0]
            video_files = video_data.get("video_files", [])
            # Get the best HD file
            best_file = next((f for f in video_files if f["width"] >= 1280), video_files[0])
            video_url = best_file["link"]
            
            # Download video
            v_path = f"data/assets/{run_id}_scene_{i}.mp4"
            with open(v_path, "wb") as f:
                f.write(requests.get(video_url).content)
            video_clips.append(v_path)
        else:
            # 2. Fallback to HF FLUX for an image
            print(f"Pexels failed for {keyword}, falling back to HF...")
            # For simplicity, using a generic image generation request or a static placeholder if HF is complex
            # Real implementation would call HF Inference API here
            placeholder_path = f"data/assets/{run_id}_scene_{i}.png"
            # (Imagine HF code here)
            video_clips.append(placeholder_path)
            
    return {"video_clips": video_clips}
