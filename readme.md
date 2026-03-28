AI Grade Tracker & Predictor (Pure Python)
This project is a Command-Line Interface (CLI) tool designed to track student grades and predict future academic performance using Machine Learning (Linear Regression).

What makes this project unique is that it is built using Pure Python, meaning it uses zero external libraries (no Scikit-Learn, no Pandas, no Numpy). All mathematical logic and data handling are coded from scratch.

Features:
1.Data Persistence: Saves your study records in a local text file (database.txt).

2.Machine Learning from Scratch: Uses the Least Squares Method to calculate the line of best fit.

3.Predictive Analytics: Forecasts your final grade based on planned study hours.

4.CRUD Operations: Ability to Add, View, and Edit existing records.

Setup and Installation
1. Prerequisites
Ensure you have Python 3.x installed on your system. You can check your version by running:

Bash
python v2026.4.0 
2. Environment Setup
Since this project uses no external modules, you do not need to create a virtual environment or run a requirements.txt file. It is designed to run "out-of-the-box" on any standard Python installation.

3. Repository Structure
Plaintext
grade-tracker-project/
│
├── main.py        # The core logic (AI + Data Management)
├── database.txt   # Auto-generated file to store your records
└── README.md      # Project documentation

How to Run
Clone the repository:
Bash
git clone https://github.com/suraj25bai11007/gradetracker.git
Navigate to the folder:

Bash
cd gradetracker

Execute the project:
Run the following command in your terminal:
Bash
python main.py

How the AI Works (Mathematical Logic)The project implements a Simple Linear Regression model to find the relationship between Study Hours (X) and Grades (Y). It calculates the Slope (m) and Intercept (c) using the following logic:
1. Mean Calculation: Finds the average of all X and Y values.
2. Least Squares: Minimizes the sum of the squares of the vertical deviations between each data point and the fitted line. Prediction: Once m and c are found, it uses the linear equation: Y = mX + c

Usage InstructionsOption 
option1: Enter at least 2 or 3 records (e.g., 5 hours = 70%).
option2: View your history. If you made a mistake, type the ID number to edit that record.Option 
option3: Enter your planned study hours to see your predicted grade!