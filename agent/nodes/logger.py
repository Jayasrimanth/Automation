from agent.state import AgentState

def state_logger(state: AgentState) -> dict:
    """
    Appends the run topic to published_topics and returns the updated list.
    Also handles cleanup or long-term logging.
    """
    print("--- LOGGING STATE ---")
    topic = state.get("selected_topic")
    published_topics = state.get("published_topics", [])
    
    if topic and topic not in published_topics:
        published_topics.append(topic)
        
    # (In a real scenario, this would write to a local state.db or JSON file)
    print(f"Topic '{topic}' added to published history.")
    
    return {"published_topics": published_topics}
