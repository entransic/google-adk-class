from google.adk.agents import LlmAgent

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='personalized_greeter',
    description='A personalized greeter',
    # important to use the ? on each use of variables to avoid crashes when context value is missing
    instruction="""
    You are a friendly assistant.

    User information:
    - Name: {user_name?Bob}
    - Preferred language: {user_language?English}
    - Membership tier: {membership_tier?Free}

    {membership_tier?Your membership level is: {membership_tier?}}

    Greet the user warmly and offer assistance.
    Respond in {user_language?English}
    """
)
