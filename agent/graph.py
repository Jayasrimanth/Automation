from langgraph.graph import StateGraph, START, END
from agent.state import AgentState

# Import nodes
from agent.nodes.researcher import research_trends
from agent.nodes.selector import select_topic
from agent.nodes.script_writer import write_script
from agent.nodes.narration import generate_narration
from agent.nodes.visuals import fetch_visuals
from agent.nodes.composer import compose_video
from agent.nodes.thumbnail_creator import create_thumbnail
from agent.nodes.publisher import publish_youtube, publish_instagram
from agent.nodes.s3_publisher import publish_s3
from agent.nodes.logger import state_logger

def compile_graph():
    builder = StateGraph(AgentState)
    
    # Add Nodes
    builder.add_node("researcher", research_trends)
    builder.add_node("selector", select_topic)
    builder.add_node("script_writer", write_script)
    builder.add_node("narration", generate_narration)
    builder.add_node("visuals", fetch_visuals)
    builder.add_node("composer", compose_video)
    builder.add_node("thumbnail", create_thumbnail)
    builder.add_node("publish_yt", publish_youtube)
    builder.add_node("publish_ig", publish_instagram)
    builder.add_node("publish_s3", publish_s3)
    builder.add_node("logger", state_logger)

    # Define Edges (Linear for now as per DAG)
    builder.add_edge(START, "researcher")
    builder.add_edge("researcher", "selector")
    builder.add_edge("selector", "script_writer")
    builder.add_edge("script_writer", "narration")
    builder.add_edge("narration", "visuals")
    builder.add_edge("visuals", "composer")
    builder.add_edge("composer", "thumbnail")
    builder.add_edge("thumbnail", "publish_yt")
    builder.add_edge("publish_yt", "publish_ig")
    builder.add_edge("publish_ig", "publish_s3")
    builder.add_edge("publish_s3", "logger")
    builder.add_edge("logger", END)

    return builder.compile()

graph = compile_graph()
