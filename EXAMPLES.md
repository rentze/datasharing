# File Processing Examples

This document shows example interactions with the Python Agent's file processing capabilities.

## 📖 Reading Files

### Read a specific file
```
You: "Read the README.md file"

Claude: [Uses read_file tool]
File: /home/user/python-agent-claude/README.md
Size: 12,345 characters
Lines: 287

============================================================
Content:
============================================================
[File contents displayed here...]
```

## ✍️ Writing Files

### Create a new file
```
You: "Create a file called hello.txt with the content 'Hello, World!'"

Claude: [Uses write_file tool]
✓ Successfully wrote to: /home/user/python-agent-claude/hello.txt
  Size: 13 characters
  Lines: 1
```

### Create a Python script
```
You: "Create a Python script called greet.py that prints 'Hello' with a name parameter"

Claude: [Uses write_file tool]
✓ Successfully wrote to: /home/user/python-agent-claude/greet.py
  Size: 134 characters
  Lines: 6
```

## ➕ Appending to Files

### Add to an existing file
```
You: "Append 'This is a new line' to hello.txt"

Claude: [Uses append_file tool]
✓ Successfully appended to: /home/user/python-agent-claude/hello.txt
  Added: 19 characters
```

## 📂 Listing Files

### List all files in current directory
```
You: "List all files in the current directory"

Claude: [Uses list_files tool]
Directory: /home/user/python-agent-claude
Pattern: *
Found 12 item(s):

📁 src/
📁 .git/
📄 README.md (12.3 KB)
📄 main.py (3.1 KB)
📄 requirements.txt (97 B)
📄 pyproject.toml (542 B)
...
```

### List specific file types
```
You: "Show me all Python files"

Claude: [Uses list_files tool with pattern="*.py"]
Directory: /home/user/python-agent-claude
Pattern: *.py
Found 2 item(s):

📄 main.py (3.1 KB)
📄 greet.py (134 B)
```

### List files in a subdirectory
```
You: "List all files in the src/my_agent directory"

Claude: [Uses list_files tool]
Directory: /home/user/python-agent-claude/src/my_agent
Pattern: *
Found 6 item(s):

📄 __init__.py (87 B)
📄 client.py (4.2 KB)
📄 config.py (1.1 KB)
📄 gui.py (9.8 KB)
📄 setup.py (5.3 KB)
📄 tools.py (18.7 KB)
```

## 📁 Creating Directories

### Create a new directory
```
You: "Create a directory called data"

Claude: [Uses create_directory tool]
✓ Successfully created directory: /home/user/python-agent-claude/data
```

### Create nested directories
```
You: "Create a directory structure: projects/2024/reports"

Claude: [Uses create_directory tool]
✓ Successfully created directory: /home/user/python-agent-claude/projects/2024/reports
```

## 🔍 Analyzing Files

### Get file details
```
You: "Analyze the main.py file"

Claude: [Uses analyze_file tool]
File Analysis: main.py
============================================================
Full Path: /home/user/python-agent-claude/main.py
Type: Python script
Size: 3.12 KB (3,195 bytes)
Format: Text file
Lines: 103
Characters: 3,195
Non-empty lines: 87
Encoding: UTF-8
Permissions: -rw-r--r--
Last modified: 2025-12-26 14:23:45
```

## ✅ Checking File Existence

### Check if file exists
```
You: "Does hello.txt exist?"

Claude: [Uses file_exists tool]
✓ File exists: /home/user/python-agent-claude/hello.txt
```

### Check if directory exists
```
You: "Check if the data directory exists"

Claude: [Uses file_exists tool]
✓ Directory exists: /home/user/python-agent-claude/data
```

## 🔄 Complex Operations

### Combining multiple tools
```
You: "Create a directory called 'logs', then create a file inside it called 'app.log' with today's date"

Claude: [Uses create_directory and write_file tools]
Step 1: Creating directory...
✓ Successfully created directory: /home/user/python-agent-claude/logs

Step 2: Creating log file...
✓ Successfully wrote to: /home/user/python-agent-claude/logs/app.log
  Size: 32 characters
  Lines: 1
```

### File organization
```
You: "List all markdown files, then analyze each one"

Claude: [Uses list_files with "*.md" pattern, then analyze_file for each]
Found 3 markdown files:
1. README.md - 12.3 KB, 287 lines
2. EXAMPLES.md - 4.5 KB, 156 lines
3. .env.example - 218 B, 6 lines

[Detailed analysis for each file...]
```

## 📄 DOCX Document Generation

### Create a simple report
```
You: "Create a Word document called report.docx with a title 'Project Status Report'"

Claude: [Uses create_docx tool]
✓ Successfully created Word document: report.docx
  Full path: /home/user/python-agent-claude/report.docx
  Title: Project Status Report
  Paragraphs: 5
  File size: 12,345 bytes
```

### Generate a formatted document with headings and lists
```
You: "Create a meeting notes document with the following:
- Title: Team Meeting - Jan 2024
- Attendees as a bullet list
- Three discussion topics as headings
- Action items as a numbered list"

Claude: [Uses create_docx with structured content]
Content generated:
# Attendees
- Alice Johnson
- Bob Smith
- Carol Williams

## Discussion Topics

### Topic 1: Q1 Planning
We discussed the roadmap for Q1 2024...

### Topic 2: Budget Review
The team reviewed current spending...

### Topic 3: New Initiatives
Several new project ideas were proposed...

## Action Items
1. Alice to prepare Q1 budget proposal
2. Bob to schedule follow-up meeting
3. Carol to research new tools

✓ Successfully created Word document: meeting_notes.docx
```

### Create a document with tables
```
You: "Create a project status report with a table showing tasks, owners, and status"

Claude: [Uses create_docx with table formatting]
Content includes:

| Task | Owner | Status | Due Date |
| Implement login | Alice | In Progress | 2024-02-15 |
| Write tests | Bob | Not Started | 2024-02-20 |
| Deploy staging | Carol | Completed | 2024-02-10 |

✓ Successfully created Word document: status_report.docx
  Tables: 1
```

### Generate a comprehensive report from conversation
```
You: "Based on our conversation today, create a Word document summarizing:
- The issues we discussed
- Proposed solutions
- Next steps
Call it 'consultation_summary.docx'"

Claude: [Analyzes conversation history and uses create_docx]
I'll create a comprehensive summary document...

# Consultation Summary

## Issues Discussed
- Performance bottlenecks in the data processing pipeline
- User authentication security concerns
- Mobile app responsiveness issues

## Proposed Solutions

### 1. Database Optimization
We recommend implementing query caching and adding database indices...

### 2. Two-Factor Authentication
Implementing 2FA will significantly improve security...

### 3. Responsive Design Updates
Using CSS Grid and Flexbox will improve mobile experience...

## Next Steps
1. Schedule performance audit - Week of Feb 12
2. Research 2FA providers - By Feb 15
3. Create mobile UI mockups - By Feb 18

✓ Successfully created Word document: consultation_summary.docx
  Paragraphs: 15
  Tables: 0
```

## 🎯 Practical Use Cases

### 1. Code Review
```
You: "Read all Python files in src/my_agent and summarize what each does"

Claude: [Uses list_files and read_file tools to analyze the codebase]
```

### 2. Log Analysis
```
You: "Read the error.log file and tell me what errors occurred"

Claude: [Uses read_file tool and analyzes content]
```

### 3. File Organization
```
You: "Create a project structure with folders for docs, src, tests, and data"

Claude: [Uses create_directory tool multiple times]
✓ Successfully created directory: docs
✓ Successfully created directory: src
✓ Successfully created directory: tests
✓ Successfully created directory: data
```

### 4. Documentation Generation
```
You: "Create a TODO.md file listing the files that need documentation"

Claude: [Uses list_files, analyzes structure, then write_file]
✓ Successfully wrote to: TODO.md
```

### 5. Configuration Management
```
You: "Read the .env.example file and create a .env file with placeholder values"

Claude: [Uses read_file and write_file tools]
```

### 6. Automated Report Generation
```
You: "Analyze all Python files and create a Word document listing each file with its purpose and main functions"

Claude: [Uses list_files, read_file, and create_docx tools]
1. Listing all Python files...
2. Reading and analyzing each file...
3. Generating comprehensive report...

✓ Successfully created Word document: code_documentation.docx
  Paragraphs: 45
  Tables: 2
  File size: 28,567 bytes
```

### 7. Meeting Minutes
```
You: "Create professional meeting minutes as a Word document including:
- Meeting date and attendees
- Discussion points
- Decisions made
- Action items with owners and due dates"

Claude: [Uses create_docx to generate formatted document with tables and lists]
```

## 💡 Tips

1. **Use natural language**: Just ask Claude to perform file operations naturally
2. **Combine operations**: Claude can chain multiple file operations together
3. **Pattern matching**: Use glob patterns like "*.py", "data/*.csv" for specific files
4. **Relative paths**: Paths are relative to the agent's working directory
5. **Safety**: The agent validates paths and handles errors gracefully
6. **DOCX formatting**: Use markdown-style syntax in content:
   - `# Heading 1`, `## Heading 2`, `### Heading 3` for headings
   - `- Item` or `* Item` for bullet lists
   - `1. Item`, `2. Item` for numbered lists
   - `| Cell 1 | Cell 2 |` for table rows (first row is header)
7. **Document generation**: Claude can analyze data/conversations and automatically structure content for professional documents

## 🔒 Safety Features

- Validates all file paths before operations
- Handles permission errors gracefully
- Detects binary files (won't try to read as text)
- Creates parent directories automatically when writing files
- Checks file existence before operations
- UTF-8 encoding for all text operations
