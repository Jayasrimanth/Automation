import os
from google.cloud import texttospeech
from agent.state import AgentState

def generate_narration(state: AgentState) -> dict:
    """
    Sends script to Google Cloud TTS to generate an MP3 voiceover.
    """
    print("--- GENERATING NARRATION ---")
    client = texttospeech.TextToSpeechClient()
    
    script_json = state.get("script_json", {})
    full_text = " ".join([scene["content"] for scene in script_json.get("scenes", [])])
    
    synthesis_input = texttospeech.SynthesisInput(text=full_text)
    
    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        name="en-US-Journey-F", # Or another available voice
    )
    
    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )
    
    response = client.synthesize_speech(
        input=synthesis_input, voice=voice, audio_config=audio_config
    )
    
    run_id = state.get("run_id", "default")
    audio_path = f"data/assets/{run_id}_narration.mp3"
    
    with open(audio_path, "wb") as out:
        out.write(response.audio_content)
        
    return {"audio_path": audio_path}
