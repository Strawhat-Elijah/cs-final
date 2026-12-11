import sys
from PyQt6.QtWidgets import QApplication
from gui import Gradebook
"""Launch the Grades application."""


def main() -> None:
    """Create the application, show the window, and start the event loop."""
    app = QApplication(sys.argv)
    window = Gradebook()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
