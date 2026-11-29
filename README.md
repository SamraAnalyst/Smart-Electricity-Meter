# ⚡ Smart Electricity Meter (Python Project)

## 🎯 About The Project
This is a Python-based Command Line Interface (CLI) program designed to simulate a "Smart Electricity Meter". I built this project to solve a real-world problem: calculating weekly electricity usage, applying a fixed rate, and predicting a bill with a special "Free Day" discount.

## 🧠 The Challenge
I found this challenge on 101Computing.net. The goal was to build a program that:
1. Asks the user for their daily electricity consumption (in kWh) for all 7 days.
2. Calculates the total weekly usage.
3. Identifies the day with the lowest usage (which will be free of charge).
4. Calculates the chargeable units (Total - Free day).
5. Predicts the final bill using a rate of £0.25 per kWh.

## ⚙️ How I Solved It (The Logic)
Here is a breakdown of the Python logic I used:
* **User Input:** Used `float(input())` to take decimal inputs for each day.
* **Data Storage:** Stored the daily values in variables and then combined them into a list (`usage_list`).
* **Total Calculation:** Used the `sum()` function (or basic addition) to find total units.
* **Finding the Free Day:** Used the built-in `min()` function to find the lowest usage, and `.index()` to find out which day of the week it was.
* **Final Calculation:** Subtracted the free day's units from the total, and multiplied by `0.25` to get the final predicted bill.

## 📸 Code & Output Preview
![Smart Meter Output](Output.preview.png)
