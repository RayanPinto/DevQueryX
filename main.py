import asyncio
from dotenv import load_dotenv

from .manager.agent import code_assistant_manager_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from .utils import add_user_query_to_history, call_agent_async

load_dotenv()

# ===== PART 1: Initialize In-Memory Session Service =====
session_service = InMemorySessionService()

# ===== PART 2: Define Initial State =====
initial_state = {
    "user_name": "Developer",
    "interaction_history": [],
    "user_questions": [],
    "code_requests": [],
    "info_requests": [],
    "important_insights": [],
    "last_topic": "",
    "timestamps": [],
    # You can add more key-value pairs if needed for stateful memory
}

async def main_async():
    # Setup constants
    APP_NAME = "Coding Assistant"
    USER_ID = "developer_user"

    # ===== PART 3: Create New Session =====
    new_session = session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        state=initial_state,
    )
    SESSION_ID = new_session.id
    print(f"Created new session: {SESSION_ID}")

    # ===== PART 4: Agent Runner Setup =====
    runner = Runner(
        agent=code_assistant_manager_agent,
        app_name=APP_NAME,
        session_service=session_service,
    )

    # ===== PART 5: Interactive Loop =====
    print("\nWelcome to Coding Assistant Chat!")
    print("Ask coding doubts or request code generation.")
    print("Type 'exit' or 'quit' to end the conversation.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Ending session. Goodbye!")
            break

        # Save to history
        add_user_query_to_history(session_service, APP_NAME, USER_ID, SESSION_ID, user_input)

        # Call agent
        await call_agent_async(runner, USER_ID, SESSION_ID, user_input)

    # ===== PART 6: Final State =====
    final_session = session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID
    )
    print("\nFinal Session State:")
    for key, value in final_session.state.items():
        print(f"{key}: {value}")


def main():
    asyncio.run(main_async())


if __name__ == "__main__":
    main()
