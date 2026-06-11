# CSV Products Report

A simple Python script that reads product data from a CSV file, calculates the total price for each product, and creates a new report file.

## Features

* Reads product data from `products.csv`
* Calculates total price for each item
* Saves results to `report.csv`
* Uses Python `csv` module
* Uses `pathlib` for file paths

## Project Structure

```text
csv-products-report/
│
├── main.py
├── products.csv
├── report.csv
└── README.md
```

## Input CSV Example

`products.csv`

```csv
name,price,quantity
keyboard,50,2
mouse,25,5
monitor,150,1
```

## Output CSV Example

`report.csv`

```csv
name,price,quantity,item_total
keyboard,50,2,100
mouse,25,5,125
monitor,150,1,150
```

## How to Run

1. Make sure Python is installed.
2. Put your products inside `products.csv`.
3. Run the script:

```bash
python main.py
```

## Technologies Used

* Python
* csv
* pathlib

## What I Learned

* How to read CSV files in Python
* How to use `csv.DictReader`
* How to write CSV files with `csv.DictWriter`
* How to work with file paths using `pathlib`
* How to generate a simple CSV report


