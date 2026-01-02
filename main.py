#!/usr/bin/env python3
"""
Main entry point for the Python Agent

Fully autonomous agent with GUI interface. This script:
1. Automatically checks and installs dependencies
2. Launches a graphical chat window (default)
3. Supports CLI modes via command-line arguments
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))


def run_autonomous_gui():
    """Run autonomous setup and launch GUI"""
    # Run autonomous setup
    from my_agent.setup import run_autonomous_setup

    print("Starting autonomous setup...")
    if not run_autonomous_setup(skip_api_check=True):
        print("\nSetup failed. Please check the errors above.")
        input("Press Enter to exit...")
        sys.exit(1)

    # Launch GUI
    try:
        from my_agent.gui import launch_gui
        launch_gui()
    except Exception as e:
        print(f"\nError launching GUI: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")
        sys.exit(1)


async def run_cli_mode(mode):
    """Run in CLI mode (demo or interactive)"""
    from my_agent.setup import run_autonomous_setup
    from my_agent.client import run_agent_demo, run_interactive_mode

    # Run autonomous setup
    if not run_autonomous_setup():
        sys.exit(1)

    # Run requested mode
    try:
        if mode == "interactive" or mode == "-i":
            await run_interactive_mode()
        else:
            await run_agent_demo()
    except KeyboardInterrupt:
        print("\n\nAgent stopped by user")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def main():
    """Main entry point"""
    # Check for help
    if len(sys.argv) > 1 and sys.argv[1] in ["-h", "--help", "help"]:
        print("\n" + "=" * 60)
        print("Python Agent - Autonomous Claude-Powered Agent")
        print("=" * 60)
        print("\nUsage:")
        print("  python main.py              Launch GUI (default, autonomous)")
        print("  python main.py gui          Launch GUI explicitly")
        print("  python main.py demo         Run CLI demo examples")
        print("  python main.py interactive  Start CLI interactive chat mode")
        print("  python main.py -i           Start CLI interactive mode (short)")
        print("  python main.py --help       Show this help message")
        print("\nThe GUI mode will automatically:")
        print("  - Check Python version")
        print("  - Install missing dependencies")
        print("  - Set up environment files")
        print("  - Launch a chat window")
        print("=" * 60 + "\n")
        sys.exit(0)

    # Determine mode
    mode = sys.argv[1] if len(sys.argv) > 1 else "gui"

    # Run in appropriate mode
    if mode in ["gui", "window"]:
        run_autonomous_gui()
    elif mode in ["demo", "interactive", "-i"]:
        import anyio
        anyio.run(run_cli_mode(mode))
    else:
        # Default to GUI for unknown arguments
        print(f"Unknown mode: {mode}. Launching GUI...")
        run_autonomous_gui()


if __name__ == "__main__":
    main()
