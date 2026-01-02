# Python Agent powered by Claude 🚀

A **fully autonomous** Python agent with a graphical interface that connects to Claude using the official [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python). Just run it, and everything sets itself up automatically!

## ✨ Key Features

- **🤖 Fully Autonomous**: Automatically checks and installs all dependencies
- **🖼️ Graphical Interface**: Beautiful chat window for easy interaction
- **📁 File Processing**: Claude can read, write, analyze, and manage files
- **📄 Document Generation**: Create professional Word documents (DOCX) with formatting
- **⚡ ETL & Data Engineering**: Generate PySpark pipelines, SQL queries, and schema designs
- **🔧 Custom Tools**: Extensible tool system with 14+ built-in tools
- **⚡ Zero Configuration**: One command to launch - handles everything automatically
- **🎯 Smart Setup**: Validates Python version, installs packages, sets up environment
- **💬 Multiple Modes**: GUI (default), CLI interactive, and demo modes

## 🎬 Quick Start (Simplest Way)

### Just Run It!

```bash
# That's it - just run the script!
python main.py
```

The agent will automatically:
1. ✅ Check your Python version (needs 3.10+)
2. ✅ Install missing dependencies
3. ✅ Set up environment files
4. ✅ Launch a beautiful chat window

### First Time Setup

The only thing you need to configure manually is your Anthropic API key:

1. **Get your API key** from [console.anthropic.com](https://console.anthropic.com)
2. **Edit the `.env` file** (created automatically on first run)
3. **Set**: `ANTHROPIC_API_KEY=your-actual-key-here`
4. **Restart** the application

That's it!

## 📁 Project Structure

```
python-agent-claude/
├── src/my_agent/
│   ├── __init__.py      # Package initialization
│   ├── config.py        # Configuration management
│   ├── tools.py         # Custom agent tools
│   ├── client.py        # Claude SDK client
│   ├── setup.py         # Autonomous setup system
│   └── gui.py           # Graphical interface
├── main.py              # Entry point (autonomous)
├── run.bat              # Windows launcher
├── run.sh               # Linux/Mac launcher
├── pyproject.toml       # Project configuration
├── requirements.txt     # Dependencies
├── .env.example         # Environment template
└── README.md            # This file
```

## 📋 Prerequisites

The agent automatically checks these, but you need:

- **Python 3.10 or higher**
- **pip** (comes with Python)
- **Anthropic API key** from [console.anthropic.com](https://console.anthropic.com)

That's all! Everything else is handled automatically.

## 🚀 Usage Modes

### GUI Mode (Default)

Launch the graphical chat window:

```bash
python main.py
# or explicitly
python main.py gui
```

A window will pop up with a beautiful chat interface!

### CLI Demo Mode

Run pre-built examples in the terminal:

```bash
python main.py demo
```

Shows Claude using custom tools in various scenarios.

### CLI Interactive Mode

Chat with Claude in the terminal:

```bash
python main.py interactive
# or
python main.py -i
```

### Help

```bash
python main.py --help
```

## 🎨 GUI Features

The graphical interface includes:

- **Clean Chat Window**: Easy-to-read conversation history
- **Real-time Responses**: See Claude's responses as they stream in
- **Status Indicators**: Know when Claude is thinking
- **Auto-scroll**: Automatically follows the conversation
- **Keyboard Shortcuts**: Press Enter to send, Shift+Enter for new lines
- **Error Handling**: Clear error messages if something goes wrong

## 🛠️ How Autonomous Setup Works

When you run `python main.py`, the agent automatically:

1. **Checks Python Version**: Ensures you have Python 3.10+
2. **Scans Dependencies**: Checks if required packages are installed
3. **Installs Missing Packages**: Automatically runs `pip install` if needed
4. **Creates .env File**: Copies .env.example to .env on first run
5. **Validates Configuration**: Checks API key (prompts you if missing)
6. **Launches Interface**: Opens the GUI window

All without manual intervention!

## 🔧 Built-in Tools

The agent comes with powerful built-in tools that Claude can use:

### General Tools
1. **greet** - Greet a user by name
2. **calculate** - Perform basic math operations (add, subtract, multiply, divide)
3. **get_weather** - Get mock weather information (demo)

### 📁 File Processing Tools
4. **read_file** - Read and display file contents
5. **write_file** - Create or overwrite a file with new content
6. **append_file** - Add content to the end of an existing file
7. **list_files** - List files in a directory (with optional glob patterns)
8. **create_directory** - Create new directories (with parent directories)
9. **analyze_file** - Get detailed file information (size, type, encoding, timestamps)
10. **file_exists** - Check if a file or directory exists

### 📄 Document Generation Tools
11. **create_docx** - Generate professional Word documents with:
   - Headings (# Heading 1, ## Heading 2, ### Heading 3)
   - Bullet and numbered lists
   - Tables (markdown-style with | separators)
   - Formatted paragraphs
   - Automatic styling and formatting

### ⚡ ETL & Data Engineering Tools
12. **generate_spark_etl** - Generate complete PySpark ETL pipelines:
   - Extract from multiple sources (CSV, Parquet, JSON, JDBC)
   - Transform with data cleaning, aggregations, joins
   - Load to various targets with partitioning
   - Built-in validation and error handling
   - Production-ready code with logging

13. **generate_sql_query** - Create optimized SQL queries:
   - SELECT, JOIN, aggregation patterns
   - Window functions and CTEs
   - INSERT, UPDATE, UPSERT operations
   - Performance optimization tips
   - Database-specific best practices

14. **analyze_data_schema** - Design optimal database schemas:
   - Table structure recommendations
   - Indexing strategies based on scale
   - Partitioning for large datasets
   - Normalization guidelines
   - PySpark schema definitions

### Example Usage

Ask Claude to use these tools naturally:

```
You: "Read the contents of README.md"
Claude: [Uses read_file tool to display the file]

You: "Create a new file called notes.txt with 'Hello World'"
Claude: [Uses write_file tool to create the file]

You: "List all Python files in the current directory"
Claude: [Uses list_files tool with pattern "*.py"]

You: "Create a Word document called report.docx with a summary of our project"
Claude: [Uses create_docx tool to generate a formatted document]

You: "Generate a meeting report document with attendees and action items"
Claude: [Uses create_docx to create a professional report with tables and lists]

You: "Create a Spark ETL pipeline that reads from CSV, cleans the data, and writes to Parquet"
Claude: [Uses generate_spark_etl to create a complete PySpark pipeline]

You: "Write a SQL query to find top 10 customers by revenue using window functions"
Claude: [Uses generate_sql_query to create optimized SQL with analytics]

You: "Design a database schema for an e-commerce platform handling millions of orders"
Claude: [Uses analyze_data_schema to recommend optimal table structure and indexes]
```

### Adding Your Own Tools

Create new tools using the `@tool` decorator:

```python
from claude_agent_sdk import tool

@tool("my_tool", "Description of what it does", {
    "param1": str,
    "param2": int
})
async def my_custom_tool(args):
    """Tool implementation"""
    param1 = args.get("param1")
    param2 = args.get("param2")

    # Do something with the parameters
    result = f"Processed: {param1} and {param2}"

    return {
        "content": [
            {"type": "text", "text": result}
        ]
    }
```

Then add it to `AVAILABLE_TOOLS` list and update the allowed tools in `client.py`.

## Configuration

### Model Selection

Edit `src/my_agent/config.py` to change the Claude model:

```python
MODEL = "claude-opus-4-5-20251101"  # Latest Opus model
# or
MODEL = "claude-sonnet-4-5-20250929"  # Sonnet model
```

### Alternative Cloud Providers

The SDK supports alternative cloud providers:

**Amazon Bedrock:**
```bash
export CLAUDE_CODE_USE_BEDROCK=1
# Configure AWS credentials
```

**Google Vertex AI:**
```bash
export CLAUDE_CODE_USE_VERTEX=1
# Configure Google Cloud credentials
```

## Development

### Installing Development Dependencies

```bash
pip install -e ".[dev]"
```

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
# Format code with black
black src/ main.py

# Lint with ruff
ruff check src/ main.py
```

## Example Interactions

```
You: Please greet Bob and tell me what 25 times 4 is

Claude: [Uses greet tool] Hello, Bob! Nice to meet you. How can I help you today?
[Uses calculate tool] Multiply: 25.0 and 4.0 = 100.0
The result of 25 times 4 is 100.
```

## Architecture

The agent is built on three main components:

1. **Configuration** (`config.py`) - Manages environment variables and settings
2. **Tools** (`tools.py`) - Defines custom capabilities Claude can use
3. **Client** (`client.py`) - Integrates with Claude Agent SDK and manages communication

The SDK automatically handles:
- Tool discovery and registration
- Message routing between Claude and tools
- Response streaming
- Error handling

## Documentation

- [Claude Agent SDK Overview](https://platform.claude.com/docs/en/agent-sdk/overview)
- [Agent SDK Python Reference](https://platform.claude.com/docs/en/agent-sdk/python)
- [Custom Tools Guide](https://docs.claude.com/en/api/agent-sdk/custom-tools)
- [MCP Integration](https://platform.claude.com/docs/en/agent-sdk/mcp)
- [GitHub Repository](https://github.com/anthropics/claude-agent-sdk-python)

## Troubleshooting

The autonomous setup handles most issues automatically, but here are solutions for common problems:

### API Key Issues

**Symptom:** GUI shows "API KEY NOT CONFIGURED" warning

**Solution:**
1. Find the `.env` file in the project directory (created automatically)
2. Edit it and replace `your-api-key-here` with your actual API key
3. Get your key from: https://console.anthropic.com
4. Restart the application

### Python Version

**Symptom:** Setup fails with "Python 3.10 or higher required"

**Solution:** Upgrade Python:
- Download from [python.org](https://www.python.org/downloads/)
- Or use your system package manager
- Verify with: `python --version`

### Module Import Errors

**Symptom:** Error about missing `claude_agent_sdk`

**Solution:** The autonomous setup should handle this. If it fails:
```bash
pip install -r requirements.txt
```

### GUI Doesn't Appear

**Symptom:** Script runs but no window appears

**Solution:**
- Check terminal for error messages
- Ensure you have a display/desktop environment
- On Linux, ensure tkinter is installed: `sudo apt-get install python3-tk`
- Try CLI mode: `python main.py interactive`

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Feel free to:
- Add new tools
- Improve documentation
- Fix bugs
- Suggest features

## Support

For issues with:
- **This project**: Open an issue in this repository
- **Claude Agent SDK**: Visit [GitHub Issues](https://github.com/anthropics/claude-agent-sdk-python/issues)
- **Claude API**: Check [Anthropic Documentation](https://docs.anthropic.com)
