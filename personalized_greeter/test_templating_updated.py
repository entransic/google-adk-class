import asyncio
import time
from google.adk.agents import LlmAgent
from google.adk.events import Event, EventActions
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

APP_NAME = "greeter_app"
USER_ID = "user1"
SESSION_ID = "session1"

# 1. Define the agent (using '?' makes variables optional if missing)
agent = LlmAgent(
    name="personalized_greeter",
    model="gemini-3.5-flash-lite",
    instruction="Greet {user_name?} warmly. Their membership tier is {membership_tier?}.",
)

# 2. Initialize SessionService and Runner
session_service = InMemorySessionService()
runner = Runner(
    agent=agent,
    app_name=APP_NAME,
    session_service=session_service,
)

# 3. Create the session with initial state
# (Wrap async SessionService calls in asyncio.run() inside a sync script)
session = asyncio.run(
    session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
        state={"membership_tier": "gold"},
    )
)

# 4. Update state mid-conversation using EventActions(state_delta=...)
state_update_event = Event(
    invocation_id="manual_state_update",
    author="system",
    actions=EventActions(state_delta={"user_name": "Zaphod"}),
    timestamp=time.time(),
)
asyncio.run(session_service.append_event(session, state_update_event))

# Optional: Verify the session service saved it
updated_session = asyncio.run(
    session_service.get_session(
        app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
    )
)
print("Persisted state:", updated_session.state)

# 5. Run the agent synchronously (note: runner.run returns a generator of events)
events = runner.run(
    user_id=USER_ID,
    session_id=SESSION_ID,
    new_message=Content(role="user", parts=[Part(text="Hello again")]),
)

for event in events:
    if event.is_final_response() and event.content and event.content.parts:
        print("Agent:", event.content.parts[0].text)
