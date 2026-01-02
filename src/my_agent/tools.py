"""
Custom tools for the Python agent

Tools are defined using the @tool decorator and can be used by Claude
to perform specific actions when requested.
"""

import os
from pathlib import Path
from claude_agent_sdk import tool

# Import ETL tools
from my_agent.etl_agent import ETL_TOOLS


@tool("greet", "Greet a user by name", {"name": str})
async def greet_user(args):
    """
    Greet a user by their name

    Args:
        args: Dictionary containing 'name' parameter

    Returns:
        Dictionary with greeting message
    """
    name = args.get("name", "Guest")
    return {
        "content": [
            {"type": "text", "text": f"Hello, {name}! Nice to meet you. How can I help you today?"}
        ]
    }


@tool("calculate", "Perform basic mathematical operations", {
    "operation": str,  # "add", "subtract", "multiply", "divide"
    "a": float,
    "b": float
})
async def calculate(args):
    """
    Perform mathematical operations

    Args:
        args: Dictionary containing:
            - operation: One of "add", "subtract", "multiply", "divide"
            - a: First number
            - b: Second number

    Returns:
        Dictionary with calculation result
    """
    operation = args.get("operation", "add").lower()
    a = float(args.get("a", 0))
    b = float(args.get("b", 0))

    operations = {
        "add": lambda x, y: x + y,
        "subtract": lambda x, y: x - y,
        "multiply": lambda x, y: x * y,
        "divide": lambda x, y: x / y if y != 0 else "Error: Division by zero"
    }

    if operation not in operations:
        result = f"Error: Unknown operation '{operation}'"
    else:
        try:
            result = operations[operation](a, b)
        except Exception as e:
            result = f"Error: {str(e)}"

    return {
        "content": [
            {"type": "text", "text": f"{operation.capitalize()}: {a} and {b} = {result}"}
        ]
    }


@tool("get_weather", "Get mock weather information for a location", {"location": str})
async def get_weather(args):
    """
    Get mock weather information (demo tool)

    Args:
        args: Dictionary containing 'location' parameter

    Returns:
        Dictionary with weather information
    """
    location = args.get("location", "Unknown")

    # This is a mock implementation - in a real scenario, you'd call a weather API
    weather_data = {
        "location": location,
        "temperature": "72°F (22°C)",
        "condition": "Partly cloudy",
        "humidity": "65%",
        "wind": "10 mph NE"
    }

    weather_text = (
        f"Weather for {weather_data['location']}:\n"
        f"Temperature: {weather_data['temperature']}\n"
        f"Condition: {weather_data['condition']}\n"
        f"Humidity: {weather_data['humidity']}\n"
        f"Wind: {weather_data['wind']}"
    )

    return {
        "content": [
            {"type": "text", "text": weather_text}
        ]
    }


# ============================================================================
# FILE PROCESSING TOOLS
# ============================================================================

@tool("read_file", "Read the contents of a file", {"file_path": str})
async def read_file(args):
    """
    Read and return the contents of a file

    Args:
        args: Dictionary containing 'file_path' parameter

    Returns:
        Dictionary with file contents or error message
    """
    file_path = args.get("file_path", "")

    if not file_path:
        return {
            "content": [
                {"type": "text", "text": "Error: file_path parameter is required"}
            ]
        }

    try:
        path = Path(file_path).expanduser().resolve()

        if not path.exists():
            return {
                "content": [
                    {"type": "text", "text": f"Error: File not found: {file_path}"}
                ]
            }

        if not path.is_file():
            return {
                "content": [
                    {"type": "text", "text": f"Error: Path is not a file: {file_path}"}
                ]
            }

        # Read file content
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()

        result = f"File: {path}\n"
        result += f"Size: {len(content)} characters\n"
        result += f"Lines: {len(content.splitlines())}\n"
        result += f"\n{'='*60}\nContent:\n{'='*60}\n{content}"

        return {
            "content": [
                {"type": "text", "text": result}
            ]
        }

    except UnicodeDecodeError:
        return {
            "content": [
                {"type": "text", "text": f"Error: File is not a text file (binary content): {file_path}"}
            ]
        }
    except PermissionError:
        return {
            "content": [
                {"type": "text", "text": f"Error: Permission denied: {file_path}"}
            ]
        }
    except Exception as e:
        return {
            "content": [
                {"type": "text", "text": f"Error reading file: {str(e)}"}
            ]
        }


@tool("write_file", "Write content to a file (creates or overwrites)", {
    "file_path": str,
    "content": str
})
async def write_file(args):
    """
    Write content to a file (creates new or overwrites existing)

    Args:
        args: Dictionary containing:
            - file_path: Path to the file
            - content: Content to write

    Returns:
        Dictionary with success or error message
    """
    file_path = args.get("file_path", "")
    content = args.get("content", "")

    if not file_path:
        return {
            "content": [
                {"type": "text", "text": "Error: file_path parameter is required"}
            ]
        }

    try:
        path = Path(file_path).expanduser().resolve()

        # Create parent directories if they don't exist
        path.parent.mkdir(parents=True, exist_ok=True)

        # Write file
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

        result = f"✓ Successfully wrote to: {path}\n"
        result += f"  Size: {len(content)} characters\n"
        result += f"  Lines: {len(content.splitlines())}"

        return {
            "content": [
                {"type": "text", "text": result}
            ]
        }

    except PermissionError:
        return {
            "content": [
                {"type": "text", "text": f"Error: Permission denied: {file_path}"}
            ]
        }
    except Exception as e:
        return {
            "content": [
                {"type": "text", "text": f"Error writing file: {str(e)}"}
            ]
        }


@tool("append_file", "Append content to an existing file", {
    "file_path": str,
    "content": str
})
async def append_file(args):
    """
    Append content to an existing file

    Args:
        args: Dictionary containing:
            - file_path: Path to the file
            - content: Content to append

    Returns:
        Dictionary with success or error message
    """
    file_path = args.get("file_path", "")
    content = args.get("content", "")

    if not file_path:
        return {
            "content": [
                {"type": "text", "text": "Error: file_path parameter is required"}
            ]
        }

    try:
        path = Path(file_path).expanduser().resolve()

        # Append to file (creates if doesn't exist)
        with open(path, 'a', encoding='utf-8') as f:
            f.write(content)

        result = f"✓ Successfully appended to: {path}\n"
        result += f"  Added: {len(content)} characters"

        return {
            "content": [
                {"type": "text", "text": result}
            ]
        }

    except PermissionError:
        return {
            "content": [
                {"type": "text", "text": f"Error: Permission denied: {file_path}"}
            ]
        }
    except Exception as e:
        return {
            "content": [
                {"type": "text", "text": f"Error appending to file: {str(e)}"}
            ]
        }


@tool("list_files", "List files and directories in a path", {
    "directory_path": str,
    "pattern": str  # Optional glob pattern like "*.txt"
})
async def list_files(args):
    """
    List files and directories in a given path

    Args:
        args: Dictionary containing:
            - directory_path: Path to the directory
            - pattern: Optional glob pattern (e.g., "*.txt", "*.py")

    Returns:
        Dictionary with list of files/directories
    """
    directory_path = args.get("directory_path", ".")
    pattern = args.get("pattern", "*")

    try:
        path = Path(directory_path).expanduser().resolve()

        if not path.exists():
            return {
                "content": [
                    {"type": "text", "text": f"Error: Directory not found: {directory_path}"}
                ]
            }

        if not path.is_dir():
            return {
                "content": [
                    {"type": "text", "text": f"Error: Path is not a directory: {directory_path}"}
                ]
            }

        # List items matching pattern
        items = list(path.glob(pattern))
        items.sort()

        if not items:
            return {
                "content": [
                    {"type": "text", "text": f"No files found matching '{pattern}' in: {path}"}
                ]
            }

        result = f"Directory: {path}\n"
        result += f"Pattern: {pattern}\n"
        result += f"Found {len(items)} item(s):\n\n"

        for item in items:
            if item.is_dir():
                result += f"📁 {item.name}/\n"
            else:
                size = item.stat().st_size
                if size < 1024:
                    size_str = f"{size} B"
                elif size < 1024 * 1024:
                    size_str = f"{size / 1024:.1f} KB"
                else:
                    size_str = f"{size / (1024 * 1024):.1f} MB"
                result += f"📄 {item.name} ({size_str})\n"

        return {
            "content": [
                {"type": "text", "text": result}
            ]
        }

    except PermissionError:
        return {
            "content": [
                {"type": "text", "text": f"Error: Permission denied: {directory_path}"}
            ]
        }
    except Exception as e:
        return {
            "content": [
                {"type": "text", "text": f"Error listing directory: {str(e)}"}
            ]
        }


@tool("create_directory", "Create a new directory", {"directory_path": str})
async def create_directory(args):
    """
    Create a new directory (including parent directories if needed)

    Args:
        args: Dictionary containing 'directory_path' parameter

    Returns:
        Dictionary with success or error message
    """
    directory_path = args.get("directory_path", "")

    if not directory_path:
        return {
            "content": [
                {"type": "text", "text": "Error: directory_path parameter is required"}
            ]
        }

    try:
        path = Path(directory_path).expanduser().resolve()

        if path.exists():
            return {
                "content": [
                    {"type": "text", "text": f"Directory already exists: {path}"}
                ]
            }

        # Create directory with parents
        path.mkdir(parents=True, exist_ok=True)

        return {
            "content": [
                {"type": "text", "text": f"✓ Successfully created directory: {path}"}
            ]
        }

    except PermissionError:
        return {
            "content": [
                {"type": "text", "text": f"Error: Permission denied: {directory_path}"}
            ]
        }
    except Exception as e:
        return {
            "content": [
                {"type": "text", "text": f"Error creating directory: {str(e)}"}
            ]
        }


@tool("analyze_file", "Get detailed information about a file", {"file_path": str})
async def analyze_file(args):
    """
    Analyze a file and return detailed information

    Args:
        args: Dictionary containing 'file_path' parameter

    Returns:
        Dictionary with file analysis
    """
    file_path = args.get("file_path", "")

    if not file_path:
        return {
            "content": [
                {"type": "text", "text": "Error: file_path parameter is required"}
            ]
        }

    try:
        path = Path(file_path).expanduser().resolve()

        if not path.exists():
            return {
                "content": [
                    {"type": "text", "text": f"Error: File not found: {file_path}"}
                ]
            }

        if not path.is_file():
            return {
                "content": [
                    {"type": "text", "text": f"Error: Path is not a file: {file_path}"}
                ]
            }

        # Gather file statistics
        stats = path.stat()
        size = stats.st_size

        # Format size
        if size < 1024:
            size_str = f"{size} bytes"
        elif size < 1024 * 1024:
            size_str = f"{size / 1024:.2f} KB"
        elif size < 1024 * 1024 * 1024:
            size_str = f"{size / (1024 * 1024):.2f} MB"
        else:
            size_str = f"{size / (1024 * 1024 * 1024):.2f} GB"

        # Try to determine file type
        file_ext = path.suffix.lower()
        file_types = {
            '.py': 'Python script',
            '.js': 'JavaScript file',
            '.txt': 'Text file',
            '.md': 'Markdown document',
            '.json': 'JSON data',
            '.html': 'HTML document',
            '.css': 'CSS stylesheet',
            '.csv': 'CSV data',
            '.xml': 'XML document',
            '.yml': 'YAML configuration',
            '.yaml': 'YAML configuration',
            '.sh': 'Shell script',
            '.bat': 'Batch script',
        }
        file_type = file_types.get(file_ext, f'{file_ext[1:].upper()} file' if file_ext else 'Unknown type')

        # Try to read and analyze content
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            lines = content.splitlines()
            is_binary = False
        except UnicodeDecodeError:
            lines = []
            is_binary = True

        result = f"File Analysis: {path.name}\n"
        result += f"{'='*60}\n"
        result += f"Full Path: {path}\n"
        result += f"Type: {file_type}\n"
        result += f"Size: {size_str} ({size:,} bytes)\n"

        if is_binary:
            result += f"Format: Binary file\n"
        else:
            result += f"Format: Text file\n"
            result += f"Lines: {len(lines):,}\n"
            result += f"Characters: {len(content):,}\n"

            # Count non-empty lines
            non_empty = sum(1 for line in lines if line.strip())
            result += f"Non-empty lines: {non_empty:,}\n"

            # Detect encoding
            result += f"Encoding: UTF-8\n"

        # File permissions (Unix-like systems)
        if hasattr(stats, 'st_mode'):
            import stat
            mode = stats.st_mode
            perms = stat.filemode(mode)
            result += f"Permissions: {perms}\n"

        # Timestamps
        from datetime import datetime
        modified = datetime.fromtimestamp(stats.st_mtime)
        result += f"Last modified: {modified.strftime('%Y-%m-%d %H:%M:%S')}\n"

        return {
            "content": [
                {"type": "text", "text": result}
            ]
        }

    except Exception as e:
        return {
            "content": [
                {"type": "text", "text": f"Error analyzing file: {str(e)}"}
            ]
        }


@tool("file_exists", "Check if a file or directory exists", {"path": str})
async def file_exists(args):
    """
    Check if a file or directory exists

    Args:
        args: Dictionary containing 'path' parameter

    Returns:
        Dictionary with existence status
    """
    path_str = args.get("path", "")

    if not path_str:
        return {
            "content": [
                {"type": "text", "text": "Error: path parameter is required"}
            ]
        }

    try:
        path = Path(path_str).expanduser().resolve()

        if path.exists():
            if path.is_file():
                return {
                    "content": [
                        {"type": "text", "text": f"✓ File exists: {path}"}
                    ]
                }
            elif path.is_dir():
                return {
                    "content": [
                        {"type": "text", "text": f"✓ Directory exists: {path}"}
                    ]
                }
            else:
                return {
                    "content": [
                        {"type": "text", "text": f"✓ Path exists (special file): {path}"}
                    ]
                }
        else:
            return {
                "content": [
                    {"type": "text", "text": f"✗ Path does not exist: {path}"}
                ]
            }

    except Exception as e:
        return {
            "content": [
                {"type": "text", "text": f"Error checking path: {str(e)}"}
            ]
        }


# ============================================================================
# DOCUMENT GENERATION TOOLS
# ============================================================================

@tool("create_docx", "Create a Word document (DOCX) with formatted content", {
    "file_path": str,
    "title": str,
    "content": str
})
async def create_docx(args):
    """
    Create a professional Word document (DOCX) with formatted content

    Args:
        args: Dictionary containing:
            - file_path: Path where the DOCX file will be saved
            - title: Document title (will be added as heading)
            - content: Main content in a structured format

    Content format supports:
        - Lines starting with '# ' become Heading 1
        - Lines starting with '## ' become Heading 2
        - Lines starting with '### ' become Heading 3
        - Lines starting with '- ' or '* ' become bullet points
        - Lines starting with '1. ', '2. ', etc. become numbered lists
        - Lines starting with '| ' are treated as table rows (cells separated by |)
        - Empty lines create paragraph breaks
        - Regular text becomes paragraphs

    Returns:
        Dictionary with success or error message
    """
    try:
        from docx import Document
        from docx.shared import Pt, RGBColor, Inches
        from docx.enum.text import WD_ALIGN_PARAGRAPH
    except ImportError:
        return {
            "content": [
                {"type": "text", "text": "Error: python-docx library not installed. Run: pip install python-docx"}
            ]
        }

    file_path = args.get("file_path", "")
    title = args.get("title", "Untitled Document")
    content = args.get("content", "")

    if not file_path:
        return {
            "content": [
                {"type": "text", "text": "Error: file_path parameter is required"}
            ]
        }

    try:
        path = Path(file_path).expanduser().resolve()

        # Ensure .docx extension
        if not path.suffix.lower() == '.docx':
            path = path.with_suffix('.docx')

        # Create parent directories if needed
        path.parent.mkdir(parents=True, exist_ok=True)

        # Create new document
        doc = Document()

        # Add title
        title_para = doc.add_heading(title, level=0)
        title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Process content line by line
        lines = content.split('\n')
        i = 0
        table_rows = []
        in_table = False

        while i < len(lines):
            line = lines[i]

            # Check for table rows
            if line.strip().startswith('|') and '|' in line[1:]:
                if not in_table:
                    table_rows = []
                    in_table = True
                # Parse table row
                cells = [cell.strip() for cell in line.split('|')[1:-1]]
                table_rows.append(cells)
                i += 1
                # Check if next line is also a table row
                if i < len(lines) and lines[i].strip().startswith('|'):
                    continue
                else:
                    # End of table, create it
                    if table_rows:
                        # Create table
                        table = doc.add_table(rows=len(table_rows), cols=len(table_rows[0]))
                        table.style = 'Light Grid Accent 1'

                        # Fill table
                        for row_idx, row_data in enumerate(table_rows):
                            for col_idx, cell_data in enumerate(row_data):
                                if col_idx < len(table.rows[row_idx].cells):
                                    cell = table.rows[row_idx].cells[col_idx]
                                    cell.text = cell_data
                                    # Bold first row (header)
                                    if row_idx == 0:
                                        for paragraph in cell.paragraphs:
                                            for run in paragraph.runs:
                                                run.bold = True

                        doc.add_paragraph()  # Add space after table
                    in_table = False
                    table_rows = []
                continue

            # Heading 1
            elif line.startswith('# ') and not line.startswith('## '):
                text = line[2:].strip()
                if text:
                    doc.add_heading(text, level=1)

            # Heading 2
            elif line.startswith('## ') and not line.startswith('### '):
                text = line[3:].strip()
                if text:
                    doc.add_heading(text, level=2)

            # Heading 3
            elif line.startswith('### '):
                text = line[4:].strip()
                if text:
                    doc.add_heading(text, level=3)

            # Bullet points
            elif line.strip().startswith('- ') or line.strip().startswith('* '):
                text = line.strip()[2:].strip()
                if text:
                    doc.add_paragraph(text, style='List Bullet')

            # Numbered list
            elif line.strip() and line.strip()[0].isdigit() and '. ' in line:
                text = line.strip().split('. ', 1)[1] if '. ' in line else line.strip()
                if text:
                    doc.add_paragraph(text, style='List Number')

            # Empty line - paragraph break
            elif not line.strip():
                # Only add if previous wasn't empty
                if i > 0 and lines[i-1].strip():
                    pass  # Natural spacing

            # Regular paragraph
            else:
                if line.strip():
                    doc.add_paragraph(line.strip())

            i += 1

        # Save document
        doc.save(str(path))

        # Count elements
        paragraphs = len(doc.paragraphs)
        tables = len(doc.tables)

        result = f"✓ Successfully created Word document: {path.name}\n"
        result += f"  Full path: {path}\n"
        result += f"  Title: {title}\n"
        result += f"  Paragraphs: {paragraphs}\n"
        if tables > 0:
            result += f"  Tables: {tables}\n"
        result += f"  File size: {path.stat().st_size:,} bytes"

        return {
            "content": [
                {"type": "text", "text": result}
            ]
        }

    except PermissionError:
        return {
            "content": [
                {"type": "text", "text": f"Error: Permission denied: {file_path}"}
            ]
        }
    except Exception as e:
        return {
            "content": [
                {"type": "text", "text": f"Error creating DOCX document: {str(e)}"}
            ]
        }


# Export all available tools
AVAILABLE_TOOLS = [
    # General tools
    greet_user,
    calculate,
    get_weather,
    # File processing tools
    read_file,
    write_file,
    append_file,
    list_files,
    create_directory,
    analyze_file,
    file_exists,
    # Document generation tools
    create_docx,
    # ETL and Data Engineering tools
    *ETL_TOOLS,
]
