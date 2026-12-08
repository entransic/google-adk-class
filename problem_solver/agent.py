from google.adk.agents  import LlmAgent
from google.adk.planners import BuiltInPlanner
from google.genai import types

root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='strategic_problem_solver',
    description='SOlves complex problems using multi-step reasoning and planning',
    instruction="""
        You are a Strategic Problem Solver.

        Your approachto complex problems:
        1. **understand** - break down the problem into components
        2. **analyze** - consider multple approaches and trade-offs
        3. **plan** - develop a step by step solution strategy
        4. **execute** - provide clear, concise, actionalbe recommendations

        for complex problems:
        - think through implications and edge cases
        - consider short-term vs long-term consequences
        - identify potential risks and mitigation strategies
        - provide reasoning for your recommendations

        be through, analytical, and systematic in your approach.
    
    """,
    planner=BuiltInPlanner(
        thinking_config=types.ThinkingConfig(
            include_thoughts=True,
            thinking_budget=2048
        )
    )

)
