# Week 1 - Python & Data Engineering Assessment

## Project Overview

This project analyses employee and department data using
Python, NumPy, Pandas and Matplotlib.

It demonstrates Python fundamentals, object-oriented
programming, file handling, REST APIs, data cleaning,
visualization and Git version control.

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Requests
- Python-dotenv
- Jupyter Notebook
- Git and GitHub
- VS Code

## Project Structure

```text
week1-assessment/
├── data/
├── notebooks/
│   ├── Task3.ipynb
│   └── Task3.py
├── reports/
├── src/
│   ├── Task1.py
│   └── Task2.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup Instructions

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file containing:

```env
API_KEY=your_demo_key
```

The `.env` file must not be committed to GitHub.
JSONPlaceholder does not require a real API key.

## Execution Instructions

### Task 1 - Python Core, OOP and Errors

```bash
python src/Task1.py
```

### Task 2 - Files, APIs and Environment

```bash
python src/Task2.py
```

### Task 3 - Data Analysis and Visualization

Open `notebooks/Task3.ipynb` in VS Code,
select the virtual environment kernel and click Run All.

### Task 4 - Notebook Export and Documentation

```bash
python -m nbconvert --to script notebooks/Task3.ipynb
```

## Summary of Findings

- The cleaned dataset contains 8 employees.
- No missing values or duplicates remain.
- IT has the highest headcount with 3 employees.
- Finance has the highest average salary of Rs. 90,000.
- Marketing is the only department without employees.
- Employee salaries range from Rs. 30,000 to Rs. 90,000.

## Data Visualizations

### Department Headcount

![Bar Chart](reports/bar_chart.png)

### Salary Distribution

![Histogram](reports/histogram.png)

### Employee ID vs Salary

![Scatter Plot](reports/scatter_plot.png)

### Sorted Employee Salaries

![Line Chart](reports/line_chart.png)

## Limitations

- The dataset contains only eight employees.
- Two missing salaries were estimated using median imputation.
- The small dataset may limit the reliability of salary statistics.

## Conclusion

This assessment demonstrates an end-to-end data analysis
workflow, including Python programming, API integration,
data cleaning, exploratory data analysis, visualization
and GitHub version control.
