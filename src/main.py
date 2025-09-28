import logging

from serivces.redis_service import RedisManager
from graph.builder import build_graph
from schema.state import State

logger = logging.getLogger(__name__)


def main(session_id: str, input_msg: str) -> str:
    try:
        redis = RedisManager(session_id)
    except Exception as e:
        logger.error(f"Failed to initialize Redis for session {session_id}: {e}")
        raise

    state_input = {
        "messages": {
            "history": redis.load_history(),
            "input": {"role": "user", "content": input_msg},
            "response": {}
        },
        "steps": [],
        "skip_tool": True
    }

    # Run Graph
    try:
        graph = build_graph()
        result_dict = graph.invoke(
            state_input,
            config={"configurable": {"thread_id": session_id}}
        )
        result = State(**result_dict)
    except Exception as e:
        logger.error(f"Graph invocation failed for session {session_id}: {e}")
        raise

    # Update History and Delete State
    full_messages = result["messages"]["history"] + [result["messages"]["input"], result["messages"]["response"]]
    redis.save_history(full_messages)
    redis.delete_state()

    # Return Last Message from AI
    return f"Full:\n{result['messages']['response']['content']}"


if __name__ == "__main__":
    while True:
        input_msg = input("Human: ")
        if input_msg in ["exit", "bye"]:
            break
        run = main("session2", input_msg)
        print("-"*10)
        print(run)