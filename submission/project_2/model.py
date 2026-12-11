import csv
import math
from pathlib import Path

FOOD_FILE = Path(__file__).with_name('food_logs.csv')

HEADERS = ['Food', 'Restaurant', 'Location',
           'Category', 'Price', 'Rating']


def save_food(food: str, restaurant: str, location: str,
              category: str, price: str, rating: str) -> None:
    """Validate and save a food entry to a CSV file."""

    food = food.strip()
    restaurant = restaurant.strip()
    location = location.strip()
    category = category.strip()

    if not all([food, restaurant, location, category]):
        raise ValueError('Please complete all fields.')

    try:
        price = float(price)
    except ValueError:
        raise ValueError('Price must be a number.') from None

    if not math.isfinite(price) or price < 0:
        raise ValueError('Price must be a valid non-negative number.')

    try:
        rating = float(rating)
    except ValueError:
        raise ValueError('Rating must be a number.') from None

    if not 1 <= rating <= 5:
        raise ValueError('Rating must be between 1 and 5.')

    with FOOD_FILE.open('a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow(HEADERS)

        writer.writerow([
            food, restaurant, location,
            category, f'{price:.2f}', rating
        ])


def load_food() -> list[dict[str, str]]:
    """Return all previously saved food entries."""

    if not FOOD_FILE.exists():
        return []

    with FOOD_FILE.open('r', newline='', encoding='utf-8') as file:
        return list(csv.DictReader(file))