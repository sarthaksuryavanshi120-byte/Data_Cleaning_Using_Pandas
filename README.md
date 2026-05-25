# Customer Call List Data Cleaning Project

This is my first data cleaning project using Python and Pandas.  
I worked on a customer call list dataset and cleaned the data step by step to make it more organized and usable.

While doing this project, I learned a lot about handling messy data and working with real datasets using Pandas.

---

## What I Did in This Project

- Removed duplicate records
- Dropped unnecessary columns
- Cleaned the `Last_Name` column
- Removed special characters from phone numbers
- Formatted phone numbers into a proper format
- Split the address column into:
  - Street Address
  - State
  - Zip Code
- Replaced Yes/No values with Y/N
- Handled missing values
- Removed customers who did not want to be contacted
- Removed rows with missing phone numbers

---

## Tools Used

- Python
- Pandas
- Excel

---

## Files in This Project

- `data_cleaning.py` → Python script for data cleaning
- `Customer Call List.xlsx` → Original dataset
- `Cleaned_Customer_Call_List.xlsx` → Final cleaned dataset

---

## What I Learned

This project helped me understand:

- How to clean messy datasets
- Working with DataFrames in Pandas
- String cleaning and formatting
- Handling null values
- Filtering and removing unwanted data
- Reading and saving Excel files using Python

---

## How to Run

Install required libraries:

```bash
pip install pandas openpyxl