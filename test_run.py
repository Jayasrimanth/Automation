import os
import uuid
from datetime import datetime
from agent.graph import graph

def run_test_cycle():
    """
    Runs a test cycle of the AITrendsBot graph.
    Note: Requires API keys in environment variables to run fully.
    """
    print("Starting AITrendsBot Test Cycle...")
    
    initial_state = {
        "run_id": str(uuid.uuid4()),
        "timestamp": datetime.utcnow(),
        "published_topics": [],
        "error_log": []
    }
    
    # Run the graph
    try:
        final_state = graph.invoke(initial_state)
        print("\n--- TEST CYCLE COMPLETE ---")
        print(f"Selected Topic: {final_state.get('selected_topic')}")
        print(f"Video Path: {final_state.get('composed_video_path')}")
        print(f"YouTube URL: {final_state.get('youtube_url')}")
        print(f"S3 URL: {final_state.get('s3_url')}")
    except Exception as e:
        print(f"Error during test cycle: {e}")

if __name__ == "__main__":
    run_test_cycle()
