import os
from langchain_groq import ChatGroq
from agent.state import AgentState

def select_topic(state: AgentState) -> dict:
    """
    Uses Groq LLM (llama-3.1-70b) to rank and select the single best topic.
    """
    print("--- SELECTING TOPIC ---")
    llm = ChatGroq(
        model="llama-3.1-70b-versatile",
        temperature=0.7,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
    
    trends = state.get("raw_trends", [])
    published_topics = state.get("published_topics", [])
    
    # Format trends for the prompt
    trends_text = "\n".join([f"- {t['title']}: {t['content'][:200]}..." for t in trends])
    published_text = ", ".join(published_topics) if published_topics else "None"
    
    prompt = f"""
    You are an AI trend analyst. Your goal is to select the BEST AI tool or trend from the list below for a 90-second educational video.
    
    Target Audience: IT students and working professionals.
    Criteria:
    1. Practical applicability (tools they can use today).
    2. Freshness/Novelty.
    3. Not in the published list: {published_text}.
    
    Recent Trends:
    {trends_text}
    
    Respond with ONLY the name of the selected tool/trend. No explanation.
    """
    
    response = llm.invoke(prompt)
    selected_topic = response.content.strip()
    
    return {"selected_topic": selected_topic}
