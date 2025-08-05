from datetime import datetime
from google.adk.tools.tool_context import ToolContext

def log_delegation(agent_name: str, tool_context: ToolContext) -> dict:
    requested_by = tool_context.agent_name
    history = tool_context.state.get("interaction_history", [])
    history.append({
        "agent": "code_assistant_manager",
        "action": "delegated",
        "to": agent_name,
        "requested_by": requested_by,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    tool_context.state["interaction_history"] = history
    return {"status": "logged"}
