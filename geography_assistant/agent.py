from google.adk.agents import LlmAgent

def get_capital_city(country:str):
    """ retrieves the capital city  for a specified country.
        Args:
        - country (str): the name of the country

        Returns:
        - str: the captial city name or an error message
    """
    capitals = {
        "france": "Paris",
        "japan": "Tokyo",
        "canada": "Ottawa",
        "germany": "Berlin",
        "brazil": "Brasilia",
        "australia": "Canberra",
        "india": "New Dehli",
        "mexico": "Mexico City"
    }

    return capitals.get(
        country.lower(),
        f"Sorry, I don't have information about the captial of {country}."
    )

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='geography_assistant',
    description='Helps users learn about world geography.',
    instruction="""
        You are a geography assistnat that helps users learn about world geography.

        When a user asks about a capital city:
        1. user the get_capital_city tool to find the answer.
        2. Provide the information in a friendly, educational way in the manner of Daffy Duck.
        3. You can add one interesting fact if you know it.

        if the tool returns an error, tell them in the manner of Yosemite Sam

    """,
    tools=[get_capital_city]
)
