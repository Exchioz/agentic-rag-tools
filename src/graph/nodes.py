from schema.state import State
from config.settings import get_settings

settings = get_settings()

def call_intro(state: State) -> State:
    user_input = state["messages"]["input"]["content"]
    state.setdefault("steps", [])

    if user_input.lower() in ["halo", "hai", "hello"]:
        response_text = "Halo! Ada yang bisa saya bantu?"
        state["skip_tool"] = True
    else:
        response_text = "Saya akan proses pertanyaan kamu..."
        state["skip_tool"] = False

    state["steps"].append(response_text)

    # Update full response content
    state["messages"]["response"] = {
        "role": "assistant",
        "content": "\n".join(state["steps"])
    }

    print("AI: ",response_text)
    return state


def execute_tool(state: State) -> State:
    state.setdefault("steps", [])
    tool_msg = '{"output": "dummy result"}'
    state["steps"].append(tool_msg)

    # Update full response content
    state["messages"]["response"] = {
        "role": "assistant",
        "content": "\n".join(state["steps"])
    }

    print("Tool: ", tool_msg)
    return state


def call_summary(state: State) -> State:
    summary_msg = "Kesimpulan dari analisa: sudah selesai."
    state.setdefault("steps", [])
    state["steps"].append(summary_msg)

    # Update full response content
    state["messages"]["response"] = {
        "role": "assistant",
        "content": "\n".join(state["steps"])
    }

    print("AI: ", summary_msg)
    return state