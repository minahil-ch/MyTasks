"""
main.py
-------
This is the entry point script for the CLI Task Manager application.
When you run:
    python main.py

This script is executed first. It sets up the environment and triggers
the main interface loop.

Concepts shown here:
1. 'if __name__ == "__main__":' - The standard entry point check in Python.
   This ensures that the CLI only runs if this file is executed directly,
   not when imported as a module in another script.
2. Module imports: importing custom functions from local files (cli.py).
"""

import sys
# Import the startup function from our cli module
from cli import start_cli

def main() -> None:
    """The main entry function of the application."""
    # Exception handling at the highest level to capture unexpected keyboard interrupts (Ctrl+C)
    try:
        start_cli()
    except KeyboardInterrupt:
        # Gracefully handle Ctrl+C without displaying ugly stack traces
        print("\n\n[System] Program interrupted by user. Exiting task manager. Goodbye!")
        sys.exit(0)

# The standard Python check to see if this file is run directly
if __name__ == "__main__":
    main()
