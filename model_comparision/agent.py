from google.adk.agents import LlmAgent
from google.genai import types

###################################################################
# Agent 1: Optimized for Factual Data Extraction
# Uses low temperature for consistency, strict safety for accuracy
##################################################################

factual_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='data_extractor',
    description='Extracts factual information with high consistency',

    instruction="""

    You are a precise data extractor.
    Extract facts exactly as stated. 
    Do not: 
    - Add information not present in the input
    - Make assumptions or inferences
    - Use creative language

    Be acurate, consice, and deterministic.
    """,

    generate_content_config=types.GenerateContentConfig(

	temperature=0.1, # very low
	max_output_tokens=500,
	top_p=0.8,
	top_k=10,

	safety_settings=[
		types.SafetySetting(
			category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
			threshold=types.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE
		)
	]
   )
)

#################################################################
# Agent 2: Optimized for creative brainstorming
# Uses high temperature for creativity, Pro model for better ideas
#################################################################

creative_agent = LlmAgent (
	
	model="gemini-3.5-flash-lite",
	name="creative_brainstormer",
	description="Generates creative ideas and explores possibilities",
	
    instruction="""
	
	You are acreative brainstorming partner.
	Generate innovative, diverse, and imaginative ideas. 
	Feel free to:
	- Think outside the box
	- Combine unexpected concepts
	- Explore unconventional approaches

	Be creative, varied, and thought-provoking.

	""",

	generate_content_config=types.GenerateContentConfig(

		temperature=0.9,
		max_output_tokens=2000,
		top_p=0.95,
		top_k=40,
		safety_settings=[
			types.SafetySetting(
				category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
				threshold=types.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE
			)
		]
	)
)

# for add web, use the factual agent as the root_agent
root_agent=creative_agent

