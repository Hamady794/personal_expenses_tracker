# 💰 Personal Expense Tracker

A lightweight command-line tool to log and summarize your daily expenses by category.

---

## Features

- Add expenses by custom category
- Tracks multiple entries in a single session
- Displays a full expense breakdown
- Calculates your total spending automatically

---

## Getting Started

### Prerequisites

- Python 3.x

### Run the App

```bash
python expense_tracker.py
```

---

## Usage


User name: Alice
Expense category: Food
Amount: 50
Expense category: Transport
Amount: 20
Expense category: q        ← type 'q' to quit


**Output:**
```
My monthly expenses are: [{'Food': 50}, {'Transport': 20}]$
Total = 70
```

> Enter `q` as a category or a negative number as an amount to stop and see your summary.

---

## Project Structure

```
expense_tracker.py   # Main application file
README.md            # Project documentation
```

---

## Future Improvements

- Save and load expenses from a file
- Filter by category or date
- Monthly/weekly reports
- Support for decimal amounts

---

## License

This project is open source and available under the [MIT License](LICENSE).
