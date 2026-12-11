import csv
from pathlib import Path
"""Validate student data, calculate grades, and save records to CSV."""

GRADES_FILE = Path(__file__).with_name('grades.csv')
HEADERS = ['Name', 'Score 1', 'Score 2', 'Score 3', 'Score 4', 'Final']


def validate_name(name: str) -> str:
    """Return a nonempty student name without surrounding spaces."""
    name = name.strip()
    if not name:
        raise ValueError('Student name cannot be empty.')
    return name


def validate_attempts(value: str) -> int:
    """Convert the number of attempts to an integer from one to four."""
    try:
        attempts = int(value)
    except ValueError:
        raise ValueError('Attempts must be a whole number from 1 to 4.') from None

    if not 1 <= attempts <= 4:
        raise ValueError('Attempts must be between 1 and 4.')
    return attempts

def get_info(entries: list[str], attempts: int) -> list[float]:
    """Convert the GUI score entries into a list of valid scores."""
    if not 1 <= attempts <= 4 or len(entries) != attempts:
        raise ValueError('Enter exactly the requested number of scores.')

    grade_book = []

    for index, entry in enumerate(entries, start=1):
        try:
            score = float(entry)
        except ValueError:
            raise ValueError(f'Score {index} must be a number from 0 to 100.') from None

        if not 0 <= score <= 100:
            raise ValueError(f'Score {index} must be between 0 and 100.')

        grade_book.append(score)

    return grade_book

def get_grade(scores: list[float]) -> float:
    """Return the highest entered score as the student's final grade."""
    return max(scores)

def calculate_statistics(scores: list[float]) -> tuple[float, float, float]:
    """Return the highest, lowest, and average of actual attempts."""
    return get_grade(scores), min(scores), sum(scores) / len(scores)

def save_record(name: str, scores: list[float], file_path: Path = GRADES_FILE) -> None:
    """Append one validated student record, padding unused attempts with zero."""

    # Calculate the final grade.
    final = get_grade(scores)

    # Fill unused score columns with zeros.
    padded_scores = scores + [0] * (4 - len(scores))

    # Write whole-number grades without a trailing .0.
    values = [int(score) if float(score).is_integer() else score
              for score in padded_scores + [final]]

    with file_path.open('a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow(HEADERS)

        writer.writerow([name] + values)