import os
import json
from langchain_groq import ChatGroq
from agent.state import AgentState

def write_script(state: AgentState) -> dict:
    """
    Generates a 90-second video script in JSON format.
    """
    print("--- WRITING SCRIPT ---")
    llm = ChatGroq(
        model="llama-3.1-70b-versatile",
        temperature=0.7,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
    
    topic = state.get("selected_topic")
    
    prompt = f"""
    Generate a 90-second video script for the topic: {topic}.
    The script must be in JSON format with the following structure:
    {{
        "title": "Video Title",
        "scenes": [
            {{
                "segment": "Hook (0–10 s)",
                "content": "Narrator text...",
                "visual_keyword": "keyword for b-roll"
            }},
            {{
                "segment": "What Is It? (10–35 s)",
                "content": "Narrator text...",
                "visual_keyword": "keyword for b-roll"
            }},
            {{
                "segment": "Why It Matters (35–60 s)",
                "content": "Narrator text...",
                "visual_keyword": "keyword for b-roll"
            }},
            {{
                "segment": "How to Use It (60–80 s)",
                "content": "Narrator text...",
                "visual_keyword": "keyword for b-roll"
            }},
            {{
                "segment": "CTA (80–90 s)",
                "content": "Narrator text...",
                "visual_keyword": "keyword for b-roll"
            }}
        ]
    }}
    
    Language: Simple English, conversational, educational.
    Respond with ONLY the JSON object.
    """
    
    response = llm.invoke(prompt)
    try:
        script_json = json.loads(response.content.strip())
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        # Fallback or retry logic could go here
        script_json = {"error": "Failed to parse script", "raw": response.content}
    
    return {"script_json": script_json}
