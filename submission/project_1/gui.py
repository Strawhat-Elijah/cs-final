from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QFormLayout,
)

from model import (
    validate_name, validate_attempts, get_info, calculate_statistics, save_record,
)
"""PyQt6 interface for the student gradebook application."""

class Gradebook(QWidget):
    """Collect student scores and display submission results."""
    def __init__(self) -> None:
        """Build the form and connect its input and button events."""
        super().__init__()
        self.setWindowTitle('Grades')
        self.setMinimumSize(420, 420)
        self.resize(440, 440)

        self.name_input = QLineEdit()
        self.attempts_input = QLineEdit()
        self.attempts_input.setPlaceholderText('1–4')
        self.score_inputs: list[QLineEdit] = []

        self.submit_button = QPushButton('SUBMIT')
        self.message = QLabel('')
        self.message.setWordWrap(True)
        self.message.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.statistics = QLabel('')
        self.statistics.setWordWrap(True)
        self.statistics.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)
        form = QFormLayout()
        form.setVerticalSpacing(12)
        form.addRow('Student name:', self.name_input)
        form.addRow('No. of attempts:', self.attempts_input)
        layout.addLayout(form)

        # This separate layout makes the number of score rows dynamic.
        self.score_form = QFormLayout()
        self.score_form.setVerticalSpacing(12)
        layout.addLayout(self.score_form)
        layout.addStretch()
        layout.addWidget(self.submit_button)
        layout.addWidget(self.message)
        layout.addWidget(self.statistics)

        self.attempts_input.textChanged.connect(self.update_score_inputs)
        self.name_input.textChanged.connect(self.clear_messages)
        self.submit_button.clicked.connect(self.submit)

    def clear_messages(self) -> None:
        """Clear results when the user changes the form."""
        self.message.clear()
        self.statistics.clear()

    def show_message(self, text: str, error: bool = False) -> None:
        """Display an error in red or a successful submission in green."""
        color = '#C62828' if error else '#188038'
        self.message.setStyleSheet(f'color: {color}; font-weight: bold;')
        self.message.setText(text)

    def update_score_inputs(self, text: str) -> None:
        """Create or remove score rows when the number of attempts changes."""
        self.clear_messages()
        try:
            attempts = validate_attempts(text)
        except ValueError as error:
            attempts = 0
            if text.strip():
                self.show_message(str(error), error=True)

        while len(self.score_inputs) > attempts:
            self.score_inputs.pop()
            self.score_form.removeRow(self.score_form.rowCount() - 1)

        while len(self.score_inputs) < attempts:
            score_input = QLineEdit()
            score_input.setPlaceholderText('0–100')
            score_input.textChanged.connect(self.clear_messages)
            self.score_inputs.append(score_input)
            self.score_form.addRow(f'Score {len(self.score_inputs)}:', score_input)

    def submit(self) -> None:
        """Validate the form, calculate results, and save the student record."""
        self.clear_messages()
        try:
            name = validate_name(self.name_input.text())
            attempts = validate_attempts(self.attempts_input.text())
            entries = [field.text() for field in self.score_inputs]
            scores = get_info(entries, attempts)
            highest, lowest, average = calculate_statistics(scores)
            save_record(name, scores)
        except ValueError as error:
            self.show_message(str(error), error=True)
            return
        except OSError:
            self.show_message('Could not save grades.csv. Check file permissions.', error=True)
            return

        self.show_message(f'Submitted! Final score: {highest:g}')
        self.statistics.setText(
            f'Highest: {highest:g}   Lowest: {lowest:g}\nAverage: {average:.2f}'
        )