# Brent Oil Price Analysis

This repository contains a beginner's project for analyzing historical Brent oil prices using Python. The analysis focuses on using a Bayesian change point model to identify significant structural breaks in the time series data.

## Project Structure

- `data/`: Contains the raw data file, `BrentOilPrices.csv`.
- `src/`: Contains the Python scripts for the analysis, such as `analyze_data.py`.
- `output/`: Contains generated output files, like plots and reports.

## Getting Started

### Prerequisites

* Python 3.x
* pip

### Setup

1.  Clone this repository.
2.  Create and activate a Python virtual environment:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
3.  Install the required packages:
    ```bash
    pip install pandas matplotlib
    ```

### Running the Analysis

To run the initial data analysis script, execute the following command:
```bash
python src/analyze_data.py