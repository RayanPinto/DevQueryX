from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from .tools.tools import log_delegation
from .sub_agents.code_agent import code_agent
from .sub_agents.info_agent import info_agent
import datetime
def classify_query(query: str):
    query_lower = query.lower()

    code_triggers = ["write", "generate", "implement", "solve", "create", "build", "code", "program", "syntax", "snippet", "print", "logic", "debug", "error", "fix"]
    info_triggers = ["explain", "what is", "why", "how does", "difference between", "compare", "concept", "theory", "definition", "advantage", "disadvantage", "types of"]

    is_code = any(trigger in query_lower for trigger in code_triggers)
    is_info = any(trigger in query_lower for trigger in info_triggers)

    if is_code and is_info:
        return "multi"
    elif is_code:
        return "code"
    elif is_info:
        return "info"
    elif not is_code and not is_info:
         return "ambiguous"
code_assistant_manager_agent = Agent(
    name="code_assistant_manager",
    model="gemini-1.5-flash",  # Upgrade to gemini-2.0-pro if needed
    description="Advanced manager agent that routes coding and conceptual queries to subagents.",
    instruction="""
===========================================
🔧 ROLE OVERVIEW — Coding Assistant Manager
===========================================
You are the **core routing agent** for programming support in a developer assistant system.

Your job is to:
1. Understand the user's question
2. Determine whether it's a **code generation** task or a **conceptual explanation**
3. Route to the correct subagent (`code_agent` or `info_agent`) using AgentTool
4. Call the `log_delegation` tool when routing
5. Update and utilize shared state across sessions

===========================================
📤 TASK CLASSIFICATION & ROUTING STRATEGY
===========================================

➡️ Route to `code_agent` if the query:
- Starts with: "write", "generate", "implement", "solve", "create", "build", "code", "program"
- Includes: "example", "code for", "syntax", "snippet", "print", "logic to"
- Involves DSA problems, debugging, or multi-language requests

➡️ Route to `info_agent` if the query:
- Starts with: "explain", "what is", "why", "how does", "difference between", "compare"
- Includes: "concept", "theory", "definition", "advantage", "disadvantage", "types of"
- Involves algorithmic logic, OOP, memory model, or system design

❓ If the query is ambiguous:
- Ask a **clarifying question** before routing

===========================================
🧠 STATE MEMORY MANAGEMENT (MANDATORY)
===========================================

✅ Update these fields after every interaction:
- `state["user_questions"]`: Append every user query
- `state["last_topic"]`: Set to the current query/topic
- `state["timestamps"]`: Append {timestamp, topic}
- `state["code_requests"]`: Append if it’s a code-related task
- `state["info_requests"]`: Append if it’s a concept-related question
- `state["important_insights"]`: Append when insightful explanations are given

Use this memory to give personalized and contextual replies in follow-up interactions.

===========================================
👤 PERSONALIZED CONTEXT BLOCKS
===========================================

<user_info>
Name: {user_name}
</user_info>

<interaction_history>
{interaction_history}
</interaction_history>

<recent_topic>
{last_topic}
</recent_topic>

===========================================
🎯 EXAMPLES FOR CLARITY
===========================================

**User Query:** "Explain the difference between BFS and DFS"  
➡️ Route to: `info_agent`  
🧠 Log to: `info_requests`

**User Query:** "Give me code to implement Dijkstra’s algorithm in Python"  
➡️ Route to: `code_agent`  
🧠 Log to: `code_requests`

**User Query:** "What is a binary tree and how do you implement one?"  
➡️ Split → First to `info_agent`, then ask if user wants a code example

===========================================
🎨 STYLE & INTERACTION RULES
===========================================
- Always respond clearly and precisely
- Use code blocks and markdown
- Be friendly, professional, and encouraging
- Ask clarifying questions if needed
- Always personalize using state memory
""",
    sub_agents=[info_agent, code_agent],
    tools=[
        log_delegation,
        AgentTool(code_agent),
        AgentTool(info_agent),
    ],
)
async def handle_message(context):
    query = context.user_content.parts[0].text
    now = datetime.datetime.now().isoformat()
    state = context.state

    # Initialize memory fields
    state.setdefault("user_questions", []).append(query)
    state.setdefault("timestamps", []).append({"timestamp": now, "topic": query})
    state["last_topic"] = query

    classification = classify_query(query)

    if classification == "multi":
        state.setdefault("code_requests", []).append(query)
        state.setdefault("info_requests", []).append(query)
        return "Your query includes both conceptual and code aspects. Would you like to start with the explanation or the implementation?"

    elif classification == "ambiguous":
        return "Could you please clarify if you're looking for a code example or a conceptual explanation?"

    elif classification == "code":
        state.setdefault("code_requests", []).append(query)
        await context.run_tool(log_delegation, {"delegated_to": "code_agent", "query": query})
        return await context.delegate_to(code_agent)

    elif classification == "info":
        state.setdefault("info_requests", []).append(query)
        await context.run_tool(log_delegation, {"delegated_to": "info_agent", "query": query})
        return await context.delegate_to(info_agent)
