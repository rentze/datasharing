"""
Claude Agent SDK client implementation

This module provides the main agent client that connects to Claude
and makes custom tools available.
"""

import anyio
from claude_agent_sdk import (
    ClaudeSDKClient,
    ClaudeAgentOptions,
    create_sdk_mcp_server,
    query,
    AssistantMessage,
    TextBlock
)
from my_agent.config import Config
from my_agent.tools import AVAILABLE_TOOLS


class MyPythonAgent:
    """
    Python agent powered by Claude

    This agent connects to Claude using the Agent SDK and provides
    custom tools for Claude to use when responding to queries.
    """

    def __init__(self):
        """Initialize the Python agent"""
        Config.validate()
        self.client = None
        self.options = None

    async def initialize(self):
        """
        Set up the agent with custom tools

        Creates an in-process MCP server with custom tools and
        initializes the Claude SDK client.
        """
        print("Initializing agent with custom tools...")

        # Create an in-process MCP server with custom tools
        mcp_server = create_sdk_mcp_server(
            name="my-tools",
            version="1.0.0",
            tools=AVAILABLE_TOOLS
        )

        # Configure agent options
        self.options = ClaudeAgentOptions(
            model=Config.MODEL,
            mcp_servers={"custom_tools": mcp_server},
            allowed_tools=[
                # General tools
                "mcp__custom_tools__greet",
                "mcp__custom_tools__calculate",
                "mcp__custom_tools__get_weather",
                # File processing tools
                "mcp__custom_tools__read_file",
                "mcp__custom_tools__write_file",
                "mcp__custom_tools__append_file",
                "mcp__custom_tools__list_files",
                "mcp__custom_tools__create_directory",
                "mcp__custom_tools__analyze_file",
                "mcp__custom_tools__file_exists",
                # Document generation tools
                "mcp__custom_tools__create_docx",
                # ETL and Data Engineering tools
                "mcp__custom_tools__generate_spark_etl",
                "mcp__custom_tools__generate_sql_query",
                "mcp__custom_tools__analyze_data_schema",
            ]
        )

        # Initialize the SDK client
        self.client = ClaudeSDKClient(options=self.options)
        print(f"✓ Agent initialized with model: {Config.MODEL}")

    async def ask(self, prompt: str):
        """
        Send a prompt to Claude and get a response

        Args:
            prompt: The question or instruction for Claude

        Yields:
            Response text from Claude
        """
        if not self.client:
            await self.initialize()

        async with self.client:
            await self.client.query(prompt)

            async for message in self.client.receive_response():
                if isinstance(message, AssistantMessage):
                    for block in message.content:
                        if isinstance(block, TextBlock):
                            yield block.text

    async def simple_query(self, prompt: str):
        """
        Simple query using the basic query function

        Args:
            prompt: The question or instruction for Claude

        Yields:
            Response text from Claude
        """
        async for message in query(prompt=prompt, model=Config.MODEL):
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        yield block.text


async def run_agent_demo():
    """
    Demo function showing different ways to use the agent
    """
    agent = MyPythonAgent()

    # Example 1: Simple query without custom tools
    print("=" * 60)
    print("Example 1: Simple Query")
    print("=" * 60)
    print("Question: What is 2 + 2?\n")
    async for response in agent.simple_query("What is 2 + 2?"):
        print(f"Claude: {response}")

    print("\n" + "=" * 60)
    print("Example 2: Using Custom Tools")
    print("=" * 60)
    print("Request: Greet Alice and calculate 15 * 7\n")
    async for response in agent.ask("Please greet Alice and then multiply 15 by 7"):
        print(f"Claude: {response}")

    print("\n" + "=" * 60)
    print("Example 3: Weather Tool")
    print("=" * 60)
    print("Request: What's the weather in San Francisco?\n")
    async for response in agent.ask("What's the weather like in San Francisco?"):
        print(f"Claude: {response}")


async def run_interactive_mode():
    """
    Interactive mode - chat with the agent
    """
    print("\n" + "=" * 60)
    print("Interactive Mode - Chat with your Python Agent")
    print("=" * 60)
    print("Type 'exit' or 'quit' to end the conversation\n")

    agent = MyPythonAgent()

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ['exit', 'quit', 'q']:
                print("Goodbye!")
                break

            if not user_input:
                continue

            print("Claude: ", end="", flush=True)
            async for response in agent.ask(user_input):
                print(response, end="", flush=True)
            print("\n")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            break
