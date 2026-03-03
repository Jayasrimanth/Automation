import os
from moviepy.editor import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip, concatenate_videoclips
from agent.state import AgentState

def compose_video(state: AgentState) -> dict:
    """
    Python subprocess node running MoviePy. Stitches clips, adds audio and captions.
    """
    print("--- COMPOSING VIDEO ---")
    video_clips_paths = state.get("video_clips", [])
    audio_path = state.get("audio_path")
    script_json = state.get("script_json", {})
    
    # 1. Load Audio
    audio = AudioFileClip(audio_path)
    audio_duration = audio.duration
    
    # 2. Load and Prepare Video Clips
    clips = []
    num_scenes = len(video_clips_paths)
    scene_duration = audio_duration / num_scenes
    
    for i, path in enumerate(video_clips_paths):
        if not os.path.exists(path): continue
        
        clip = VideoFileClip(path).subclip(0, scene_duration).resize(height=1080)
        # Add Captions
        txt = script_json["scenes"][i]["content"]
        txt_clip = TextClip(txt, fontsize=50, color='white', font='Arial', 
                           stroke_color='black', stroke_width=2, method='caption', size=(1080*0.8, None))
        txt_clip = txt_clip.set_duration(scene_duration).set_position(('center', 'bottom'))
        
        composite = CompositeVideoClip([clip, txt_clip])
        clips.append(composite)
        
    final_video = concatenate_videoclips(clips, method="compose")
    final_video = final_video.set_audio(audio)
    
    run_id = state.get("run_id", "default")
    out_path = f"data/finished_videos/{run_id}_final.mp4"
    final_video.write_videofile(out_path, fps=30, codec="libx264", audio_codec="aac")
    
    return {"composed_video_path": out_path}
