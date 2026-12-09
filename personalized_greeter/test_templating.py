import asyncio
from agent import root_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

async def main():

    
    session_service = InMemorySessionService()

    session = await session_service.create_session(
        app_name="greeter_app",
        user_id="user1",
        session_id = "session1"
    )

    runner = Runner(
        agent=root_agent,
        app_name="greeter_app",
        session_service = session_service
    )

    #### TEST 1 - no state set - all defaults
    print("+++ Test 1: No State - all defaults +++")

    result1= runner.run(
        user_id="user1",
        session_id = "session1",
        new_message = Content(
            parts=[Part(text="Hello")]
        )
    )

    for event in result1:
        if event.is_final_response():
            print(f"\nAgent: {event.content.parts[0].text}\n")

    #### TEST 2 - set user name only
    print("+++ Test 2: With user name +++")



    session.state["user_name"] = "Zaphod"
    print(session.state)

    result2= runner.run(
        user_id="user1",
        session_id = "session1",
        new_message = Content(
            parts=[Part(text="Hello again")]
        )
    )

    # the runner in this example did not update the session properly
    # use a solution like below where the state is set right. 
    # adk has changed this in later versions. the course is out of date
    
    # 4. Update state mid-conversation using EventActions(state_delta=...)
    # state_update_event = Event(
    #     invocation_id="manual_state_update",
    #     author="system",
    #     actions=EventActions(state_delta={"user_name": "Zaphod"}),
    #     timestamp=time.time(),
    # )
    # asyncio.run(session_service.append_event(session, state_update_event))

    for event in result2:
        if event.is_final_response():
            print(f"\nAgent: {event.content.parts[0].text}\n")

    #### TEST 3 - set all state values
    print("+++ Test 2: With user name +++")

    session.state["user_name"] = "Juan"
    session.state["user_language"] = "Spanish"
    session.state["membership_tier"] = "premium"

    result3= runner.run(
        user_id="user1",
        session_id = "session1",
        new_message = Content(
            parts=[Part(text="Hola de nuevo")]
        )
    )

    for event in result3:
        if event.is_final_response():
            print(f"\nAgent: {event.content.parts[0].text}\n")

    print("+++ Current State +++")
    print(session.state)

## to run asyncronously, need to run asyncio.run(main()) and create a async main function
if __name__ == "__main__":
    asyncio.run(main()) 