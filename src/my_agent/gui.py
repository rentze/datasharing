"""
GUI interface for Python Agent

Provides a graphical chat window for interacting with the Claude-powered agent.
"""

import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import asyncio
import threading
import os
from pathlib import Path
from dotenv import load_dotenv


class AgentGUI:
    """Graphical user interface for the Python Agent"""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Python Agent - Powered by Claude")
        self.root.geometry("800x600")

        # Configure window
        self.root.minsize(600, 400)

        # Agent instance (initialized later)
        self.agent = None
        self.agent_initialized = False
        self.loop = None
        self.thread = None

        # Setup UI
        self.setup_ui()

        # Check API key and initialize
        self.check_api_key()

    def setup_ui(self):
        """Setup the user interface"""
        # Configure grid weights
        self.root.grid_rowconfigure(0, weight=0)
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_rowconfigure(2, weight=0)
        self.root.grid_rowconfigure(3, weight=0)
        self.root.grid_columnconfigure(0, weight=1)

        # Header
        header_frame = tk.Frame(self.root, bg="#5436DA", height=60)
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.grid_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="Python Agent Chat",
            font=("Arial", 16, "bold"),
            bg="#5436DA",
            fg="white"
        )
        title_label.pack(side=tk.LEFT, padx=20, pady=15)

        status_label = tk.Label(
            header_frame,
            text="Powered by Claude",
            font=("Arial", 9),
            bg="#5436DA",
            fg="#D4C5F9"
        )
        status_label.pack(side=tk.LEFT, padx=5)

        # Chat display area
        chat_frame = tk.Frame(self.root, bg="white")
        chat_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            font=("Arial", 10),
            bg="#FFFFFF",
            fg="#191919",
            state=tk.DISABLED,
            relief=tk.FLAT,
            borderwidth=0
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)

        # Configure text tags for styling
        self.chat_display.tag_configure("user", foreground="#5436DA", font=("Arial", 10, "bold"))
        self.chat_display.tag_configure("agent", foreground="#191919", font=("Arial", 10))
        self.chat_display.tag_configure("system", foreground="#666666", font=("Arial", 9, "italic"))
        self.chat_display.tag_configure("error", foreground="#CC0000", font=("Arial", 9))

        # Input frame
        input_frame = tk.Frame(self.root, bg="#F5F5F5")
        input_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=(0, 10))

        # Input text box
        self.input_text = tk.Text(
            input_frame,
            height=3,
            wrap=tk.WORD,
            font=("Arial", 10),
            relief=tk.SOLID,
            borderwidth=1
        )
        self.input_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        self.input_text.bind("<Return>", self.on_enter_key)
        self.input_text.bind("<Shift-Return>", lambda e: None)  # Allow Shift+Enter for newlines

        # Send button
        self.send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            bg="#5436DA",
            fg="white",
            font=("Arial", 10, "bold"),
            relief=tk.FLAT,
            padx=20,
            cursor="hand2"
        )
        self.send_button.pack(side=tk.RIGHT)

        # Status bar
        status_bar = tk.Frame(self.root, bg="#E5E5E5", height=25)
        status_bar.grid(row=3, column=0, sticky="ew")
        status_bar.grid_propagate(False)

        self.status_label = tk.Label(
            status_bar,
            text="Ready",
            font=("Arial", 8),
            bg="#E5E5E5",
            fg="#666666",
            anchor=tk.W
        )
        self.status_label.pack(side=tk.LEFT, padx=10)

        # Initial welcome message
        self.append_message("system", "Welcome to Python Agent!\n")
        self.append_message("system", "Type your message and press 'Send' or Enter to chat with Claude.\n\n")

    def check_api_key(self):
        """Check if API key is configured"""
        env_path = Path(__file__).parent.parent.parent / ".env"
        load_dotenv(env_path)

        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key or api_key == "your-api-key-here":
            self.append_message("error", "⚠ API KEY NOT CONFIGURED\n")
            self.append_message("system",
                "Please configure your Anthropic API key:\n"
                "1. Get your key from: https://console.anthropic.com\n"
                "2. Edit .env file and set: ANTHROPIC_API_KEY=your-key-here\n"
                "3. Restart the application\n\n"
            )
            self.send_button.config(state=tk.DISABLED)
            self.input_text.config(state=tk.DISABLED)
            self.update_status("API key not configured")
            return False

        # Start agent initialization in background
        self.update_status("Initializing agent...")
        self.append_message("system", "Initializing Claude agent...\n")
        threading.Thread(target=self.initialize_agent_async, daemon=True).start()
        return True

    def initialize_agent_async(self):
        """Initialize the agent in a background thread"""
        try:
            # Create new event loop for this thread
            self.loop = asyncio.new_event_loop()
            asyncio.set_event_loop(self.loop)

            # Import and initialize agent
            from my_agent.client import MyPythonAgent
            self.agent = MyPythonAgent()

            # Initialize the agent
            self.loop.run_until_complete(self.agent.initialize())

            self.agent_initialized = True
            self.root.after(0, lambda: self.append_message("system", "✓ Agent ready! You can start chatting.\n\n"))
            self.root.after(0, lambda: self.update_status("Ready"))
        except Exception as e:
            self.root.after(0, lambda: self.append_message("error", f"Failed to initialize agent: {e}\n"))
            self.root.after(0, lambda: self.update_status("Initialization failed"))
            self.root.after(0, lambda: self.send_button.config(state=tk.DISABLED))

    def append_message(self, tag, message):
        """Append a message to the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, message, tag)
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)

    def update_status(self, status):
        """Update the status bar"""
        self.status_label.config(text=status)

    def on_enter_key(self, event):
        """Handle Enter key press"""
        if event.state & 0x1:  # Shift key is pressed
            return None  # Allow newline
        else:
            self.send_message()
            return "break"  # Prevent default newline

    def send_message(self):
        """Send user message to the agent"""
        message = self.input_text.get("1.0", tk.END).strip()
        if not message:
            return

        if not self.agent_initialized:
            messagebox.showwarning("Agent Not Ready", "Please wait for the agent to initialize.")
            return

        # Clear input
        self.input_text.delete("1.0", tk.END)

        # Display user message
        self.append_message("user", f"You: {message}\n")

        # Disable input while processing
        self.send_button.config(state=tk.DISABLED)
        self.input_text.config(state=tk.DISABLED)
        self.update_status("Claude is thinking...")

        # Process message in background
        threading.Thread(
            target=self.process_message_async,
            args=(message,),
            daemon=True
        ).start()

    def process_message_async(self, message):
        """Process message with the agent asynchronously"""
        try:
            # Collect response
            response_parts = []

            async def get_response():
                async for response in self.agent.ask(message):
                    response_parts.append(response)

            # Run in the agent's event loop
            self.loop.run_until_complete(get_response())

            # Display response
            full_response = "".join(response_parts)
            self.root.after(0, lambda: self.append_message("agent", f"Claude: {full_response}\n\n"))

        except Exception as e:
            self.root.after(0, lambda: self.append_message("error", f"Error: {e}\n\n"))

        finally:
            # Re-enable input
            self.root.after(0, lambda: self.send_button.config(state=tk.NORMAL))
            self.root.after(0, lambda: self.input_text.config(state=tk.NORMAL))
            self.root.after(0, lambda: self.input_text.focus())
            self.root.after(0, lambda: self.update_status("Ready"))

    def run(self):
        """Start the GUI"""
        self.root.mainloop()


def launch_gui():
    """Launch the GUI application"""
    app = AgentGUI()
    app.run()


if __name__ == "__main__":
    launch_gui()
