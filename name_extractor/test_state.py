import asyncio
from agent import root_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

## async main function that runs
async def main():
    session_service = InMemorySessionService()

    # session_service.create_session needs to be awaited
    session = await session_service.create_session(
        app_name="name_extractor_app",
        user_id="test_user",
        session_id="test_session"
    )

    runner = Runner(
        agent=root_agent,
        app_name="name_extractor_app",
        session_service=session_service
    )

    # test the extraction
    user_message=Content(
        parts=[Part(text="Hi my name is Alex Johnson")]
    )

    print("+++ running the agent +++")

    # runner does not need to be run_async
    result = runner.run(
        user_id="test_user",
        session_id="test_session",
        new_message=user_message
    )

    # iterate over the result and verify is_final_response() is True
    for event in result:
        if event.is_final_response():
            print(f"\nAgent response: {event.content.parts[0].text}")

    # get_session call is needed to place the session state in "updated_session"
    updated_session = await session_service.get_session(app_name="name_extractor_app", user_id="test_user", session_id=session.id)
    print(f"State after agent run: {updated_session.state}")

    print(f"\n +++ State after execution +++")
    # full sesssion state
    print(f"Full state: {updated_session.state}")
    # pull the "user_name" value setup in "output_key" found in the ageny.py file
    print(f"\nExtracted name: {updated_session.state.get('user_name')}")

    # pull the "user_name" value setup in "output_key" found in the ageny.py file
    if updated_session.state.get("user_name"):
        print(f"✅ name was successfully extracted and stored")
    else:
        print(f"❌ name extraction failed")

    print("\n+++ Simulating second turn +++")

    # runner does not need to be run_async
    result2 = runner.run(
        user_id="test_user",
        session_id="test_session",
        new_message=Content(parts=[Part(text="what is my name?")])
    )

    for event in result2:
        if event.is_final_response():
            print(f"\nAgent response: {event.content.parts[0].text}")

    updated_session = await session_service.get_session(app_name="name_extractor_app", user_id="test_user", session_id=session.id)
    print(f"State after agent run: {updated_session.state}")

    print(f"\nState still contains: {updated_session.state.get("user_name")}")
    print(f"✅ State persists across turns!")

## to run asyncronously, need to run asyncio.run(main()) and create a async main function
if __name__ == "__main__":
    asyncio.run(main()) 
