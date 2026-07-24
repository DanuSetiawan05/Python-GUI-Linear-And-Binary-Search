# Python GUI Linear and Binary Search

A simple desktop GUI application built with Python (Tkinter) that lets the user search for a number within a fixed dataset using either the Linear Search or Binary Search algorithm, selectable through radio buttons.

> *This project was completed as a coursework assignment for Advanced Algorithms in semester 3, developed as an individual project.*

## Key Features

- Input field to enter the number to search for
- Choice between two search algorithms via radio buttons: Linear Search and Binary Search
- Displays the index where the number was found, or a not-found message if the number does not exist in the dataset

## How It Works

The application searches for a target number within a fixed, sorted dataset: `[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]`.

- Linear Search checks each element one by one until the target is found or the list ends.
- Binary Search repeatedly divides the sorted list in half, comparing the target to the middle element to decide which half to search next - taking advantage of the fact that the dataset is already sorted.

## Tech Stack

- Python - core language
- Tkinter - GUI framework

## Project Structure

```
Linear_Binary_Search_GUI.py - Main application source code
```

## Getting Started

### Prerequisites
- Python 3.x (Tkinter is included in the standard library)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/DanuSetiawan05/Python-GUI-Linear-And-Binary-Search.git
cd Python-GUI-Linear-And-Binary-Search

# 2. Run the application
python Linear_Binary_Search_GUI.py
```

## Author

Muhammad Danu Setiawan

## License

This project is open source and available for learning purposes.
