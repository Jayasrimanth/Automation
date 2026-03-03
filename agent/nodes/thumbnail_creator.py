import os
from PIL import Image, ImageDraw, ImageFont
from agent.state import AgentState

def create_thumbnail(state: AgentState) -> dict:
    """
    Uses Pillow to generate a bold thumbnail image.
    """
    print("--- CREATING THUMBNAIL ---")
    topic = state.get("selected_topic", "AI Trend")
    run_id = state.get("run_id", "default")
    
    # 1. Create a 1280x720 background
    img = Image.new('RGB', (1280, 720), color=(50, 50, 50))
    draw = ImageDraw.Draw(img)
    
    # 2. Add some gradient or accents (simulated)
    draw.rectangle([0, 0, 1280, 720], outline="red", width=10)
    
    # 3. Add Title Text
    # For a real implementation, would load a bold font
    # font = ImageFont.truetype("arial.ttf", 100)
    # text_color = (255, 255, 255)
    
    # Placeholder for text rendering
    draw.text((100, 300), f"NEW AI TREND: {topic}", fill="white")
    
    out_path = f"data/thumbnails/{run_id}_thumb.png"
    img.save(out_path)
    
    return {"thumbnail_path": out_path}
