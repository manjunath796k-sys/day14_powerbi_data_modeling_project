# Day 14 – Power BI Data Modeling & DAX

## Project Overview

This project is part of my **Data Analyst Training – Day 14**. The main objective is to learn the fundamentals of **Power BI data modeling, Power Query, relationships, and DAX measures**.

The project uses customer and order data to create a structured Power BI model and perform basic business analysis.

## Learning Objectives

* Import CSV data into Power BI
* Clean and transform data using Power Query
* Remove blanks and duplicates
* Change and validate data types
* Create relationships between tables
* Understand primary and foreign keys
* Build a one-to-many relationship
* Create calculated measures using DAX
* Use `SUM()`, `AVERAGE()`, `COUNT()`, `DIVIDE()`, and `CALCULATE()`
* Cross-check Power BI results using Python

## Project Files

| File                        | Description                                    |
| --------------------------- | ---------------------------------------------- |
| `Capstone Customers.csv`    | Customer information dataset                   |
| `Capstone Orders.csv`       | Orders and sales dataset                       |
| `day14_powerbi_model.pbix`  | Power BI data model and analysis               |
| `day14_python_check.py`     | Python script used to cross-check calculations |
| `Model view screenshot.jpg` | Screenshot of the Power BI model               |

## 🔧 Tools & Technologies

* **Power BI Desktop**
* **Power Query**
* **DAX**
* **Python**
* **Pandas**
* **CSV**

## Power BI Data Model

The project contains two main tables:

* **Customers** – customer details and customer information
* **Orders** – order, sales, quantity, category, and profit information

A relationship was created using **CustomerID**, connecting the Customers table with the Orders table.

### Relationship

`Customers[CustomerID]` → `Orders[CustomerID]`

This follows a **one-to-many relationship**, where one customer can have multiple orders.

## DAX Concepts

The project includes basic DAX measures for analyzing:

* Total Sales
* Average Sales
* Total Orders
* Total Profit
* Profit Margin

`DIVIDE()` was used where appropriate to safely handle zero or blank denominators.

## Python Cross-Check

Python was used to verify important Power BI calculations and ensure that the results from the Power BI model are consistent with the source data.

Libraries used:

```python
import pandas as pd
```

## Key Skills Demonstrated

* Data import
* Data cleaning
* Data transformation
* Data modeling
* Table relationships
* DAX measures
* Power BI analysis
* Python validation
* Business data analysis

## Project Outcome

Successfully created a Power BI data model using customer and order data, established table relationships, created DAX measures, and performed a Python cross-check of the analysis.

## Author
Manjunath Kumbar
