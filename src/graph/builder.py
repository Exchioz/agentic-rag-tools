from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.redis import RedisSaver

from config.settings import get_settings
from schema.state import State
from .nodes import call_intro, execute_tool, call_summary

settings = get_settings()

def build_graph():
    workflow = StateGraph(State)
    workflow.add_node("intro", call_intro)
    workflow.add_node("execute_tool", execute_tool)
    workflow.add_node("summary", call_summary)

    workflow.add_edge(START, "intro")
    workflow.add_conditional_edges(
        "intro", route_intro,
        {
            "execute_tool": "execute_tool",
            "__end__": END
        }
    )
    workflow.add_edge("execute_tool", "summary")
    workflow.add_edge("summary", END)

    with RedisSaver.from_conn_string(settings.redis_state_url) as memory:
        return workflow.compile(checkpointer=memory)

def route_intro(state: State) -> str:
    if state.get("skip_tool", False):
        return "__end__"
    else:
        return "execute_tool"