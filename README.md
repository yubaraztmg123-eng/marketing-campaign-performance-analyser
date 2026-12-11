# marketing-campaign-performance-analyser
# Marketing Campaign Performance Analyser

## 1. Project Overview

The Marketing Campaign Performance Analyser is a Python-based data analytics tool designed to help marketers evaluate and compare the performance of digital marketing campaigns.

The application calculates important marketing performance metrics and provides recommendations to help users understand campaign effectiveness and identify potential areas for improvement.

## 2. Business Problem

Businesses invest money in digital marketing campaigns across different platforms. However, comparing campaign performance and identifying which campaigns deliver the best results can be challenging.

This project addresses this problem by providing a simple tool that calculates key performance indicators, compares campaigns and visualises their return on advertising spend.

## 3. Intended Users

The application is designed for:
- Small business owners.
- Digital marketing students.
- Marketing professionals.
- Social media and advertising campaign managers.

## 4. Main Features

- Add new marketing campaign information.
- Calculate Click-Through Rate (CTR).
- Calculate Cost Per Click (CPC).
- Calculate Conversion Rate.
- Calculate Cost Per Acquisition (CPA).
- Calculate Return on Advertising Spend (ROAS).
- Save campaign information in a CSV file.
- Compare multiple marketing campaigns.
- Identify the campaign with the highest ROAS.
- Generate a visual campaign comparison chart.
- Provide automatic marketing recommendations.

## 5. Technologies Used

- Python 3.12
- CSV module for data storage.
- Matplotlib for data visualisation.
- Git and GitHub for version control.

## 6. How to Run the Application

1. Install Python 3.12 or a compatible version.
2. Install Matplotlib:

   `python -m pip install matplotlib`

3. Download or clone this repository.
4. Open the project folder in Visual Studio Code.
5. Open the terminal.
6. Run:

   `python main.py`

7. Follow the instructions displayed in the terminal.

## 7. Marketing Metrics

The application calculates the following metrics:

| Metric | Formula |
|---|---|
| CTR | (Clicks / Impressions) × 100 |
| CPC | Advertising Spend / Clicks |
| Conversion Rate | (Conversions / Clicks) × 100 |
| CPA | Advertising Spend / Conversions |
| ROAS | Revenue / Advertising Spend |

## 8. Data Storage and Validation

Campaign information is stored locally in a CSV file named `campaign_data.csv`.

The application includes input validation to prevent invalid numerical values and checks that clicks do not exceed impressions and conversions do not exceed clicks.

## 9. Project Limitations

The application currently operates through a command-line interface. It requires users to enter campaign information manually and does not connect directly to advertising platforms.

Its automatic recommendations use simple rule-based thresholds rather than advanced machine learning.

## 10. Future Improvements

Potential future developments include:
- Integration with advertising platforms.
- Automated campaign data collection.
- A graphical user interface.
- More advanced performance analysis.
- Additional visualisations and reporting features.

## 11. Project Files

| File | Description |
|---|---|
| `main.py` | Main Python application |
| `campaign_data.csv` | Campaign data storage |
| `campaign_comparison.png` | Campaign comparison chart |
| `.gitignore` | Files excluded from Git tracking |

---
**Project:** Marketing Campaign Performance Analyser  
**Programming Language:** Python  
**Version:** 1.0
