"""Entry point for running Todo App as a module.

Allows running the application with: python -m todo_app
"""

import sys

from todo_app.cli import main

if __name__ == "__main__":
    sys.exit(main())
