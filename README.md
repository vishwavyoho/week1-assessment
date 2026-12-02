Week 1 - Python & Data Engineering Assessment
Project Overview
This project analyses employee and department data using Python, NumPy, Pandas and Matplotlib. It demonstrates Python fundamentals, object-oriented programming, file handling, REST APIs, data cleaning, visualization and Git version control.
Technologies Used
Python
NumPy
Pandas
Matplotlib
Requests
Python-dotenv
Jupyter Notebook
Git and GitHub
VS Code
Project Structure
data/ - Original, generated and cleaned datasets
src/ - Task 1 and Task 2 Python programs
notebooks/ - Jupyter notebook and exported Python script
reports/ - Generated visualization charts
requirements.txt - Project dependencies
.gitignore - Excluded files and folders
Setup Instructions
Create a virtual environment:
python -m venv .venv
Activate the virtual environment in PowerShell:
.\.venv\Scripts\Activate.ps1
Install dependencies:
pip install -r requirements.txt
Create a .env file containing:
API_KEY=your_demo_key
The .env file must not be committed to GitHub. JSONPlaceholder does not require a real API key.
Execution Instructions
Task 1 - Python Core, OOP and Errors
python src/Task1.py
Task 2 - Files, APIs and Environment
python src/Task2.py
Task 3 - Data Analysis and Visualization
Open notebooks/Task3.ipynb in VS Code, select the virtual environment kernel and click Run All.
Task 4 - Notebook Export
python -m nbconvert --to python notebooks/Task3.ipynb
Summary of Findings
The cleaned dataset contains 8 employees with no missing values or duplicates.
IT has the highest headcount with 3 employees.
Finance has the highest average salary of Rs. 90,000.
Marketing is the only department without employees.
Employee salaries range from Rs. 30,000 to Rs. 90,000.
Visualizations
Four charts are available in the reports folder:
Bar chart - Department headcount
Histogram - Salary distribution
Scatter plot - Employee ID vs salary
Line chart - Sorted employee salaries
Limitations
The dataset contains only eight employees. Two missing salaries were estimated using median imputation, which may affect salary statistics.
