from google.adk.agents import LlmAgent

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='name_extractor',
    description='A name extractor',
    instruction='Extract the name of the person from the message. return ONLY the name and nothing else.',
    output_key="user_name" # saves the response to state["user_name"]
)
