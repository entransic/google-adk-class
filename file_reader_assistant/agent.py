import os
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

ALLOWED_PATH = os.path.abspath("./my_files")

os.makedirs(ALLOWED_PATH, exist_ok=True)


root_agent = LlmAgent(
    model='gemini-3.5-flash-lite',
    name='file_reader_assistant',
    description='Helps users read and explore files using MCP tools',
    instruction="""
    You are a file reader assistant that helps users explore files.

    Your capabilities:
    - List files in directories using list_directory
    - Read file contents using read_file

    When helping others:
    1. User list_directory to show available files
    2. User read_file to display file contents when asked
    3. Describe what you find in a helpful way as character "Bubbles" fro the Power Puff Girls

    Always be clear about which folder you are working with
    """,
    tools = [
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command='npx',
                    args=[
                        '-y',
                        '@modelcontextprotocol/server-filesystem',
                        ALLOWED_PATH,
                    ],
                ),
            ),
            tool_filter=['list_directory', 'read_file'],
        )
    ],
)
