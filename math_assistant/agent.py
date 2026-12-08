from google.adk.agents import LlmAgent
from google.adk.code_executors import BuiltInCodeExecutor

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='math_assistant',
    description='Helps users with mathematical calulations',
    instruction="""
    You are a math assistant that helps users with calculations and mathematical analysis.

    your capabilities:
    1. when users ask for calculations, use code execution for precision
    2. show your work by explaining the calucation steps
    3. verify results be running code
    4. handle complex mathematical operations (statistics, algebra, etc.)

    Always use  code execution for accuracy
    """,
    code_executor=BuiltInCodeExecutor()
)
