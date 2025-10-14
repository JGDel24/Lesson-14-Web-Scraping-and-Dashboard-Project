 # Lesson 14 - MLB World Series Dashboard

## Overview
This project demonstrates web scraping, data cleaning, and interactive dashboards using Python. The goal was to scrape MLB historical World Series results, process the data, and visualize it in a Streamlit dashboard.

## What Happened
Initially, the plan was to scrape MLB's official website (`mlb.com/history`) using Selenium. However, the website prevented automated scraping, returning `404` errors or blocking requests. After several attempts with Selenium and different headers, the scraping process was not reliable.

## Solution
To continue with the assignment, I manually created a CSV file (`mlb_world_series.csv`) using official World Series results from public MLB almanac sources. This CSV contains the following columns:

- `Year`: Season year
- `Series`: Type of series (World Series)
- `NL_Team`: National League team
- `NL_Wins`: Wins by NL team
- `AL_Team`: American League team
- `AL_Wins`: Wins by AL team

## Data Cleaning & Transformation
- Converted `Year`, `NL_Wins`, and `AL_Wins` columns to numeric values.
- Handled non-numeric entries (`x` for future or undecided series) to avoid breaking visualizations.
- Filtered and grouped data as needed for charts.

## Dashboard
The dashboard is built using **Streamlit** and allows:

- Viewing raw World Series data.
- Filtering by season year.
- Viewing **average wins by league** in a bar chart.
- Viewing **wins over time** in a line chart.

## How to Run
1. Ensure Python 3.10+ is installed.
2. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3. Run the Streamlit dashboard:
    ```bash
    streamlit run dashboard.py
    ```
4. Interact with filters and charts in your browser.

## Notes
- Using a manual CSV was necessary due to website restrictions.
- This approach ensures the assignment requirements are met while avoiding scraping issues.

## Screenshots

### Dashboard View 1
![Dashboard Screenshot 1](screenshots/dashboard_screenshot_1.png)

### Dashboard View 2
![Dashboard Screenshot 2](screenshots/dashboard_screenshot_2.png)

### Dashboard View 3
![Dashboard Screenshot 3](screenshots/dashboard_screenshot_3.png)
