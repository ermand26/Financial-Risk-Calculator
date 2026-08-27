# Financial Risk Metrics Calculator in Python 

A professional Python tool that downloads real-time historical market data via Yahoo Finance to calculate advanced financial risk-adjusted metrics: **Value at Risk (VaR)**, **Conditional Value at Risk (CVaR)**, and the **Sortino Ratio**.

##  Financial Metrics Explained

*   **Sortino Ratio:** Measures the risk-adjusted return of an investment asset. Unlike the Sharpe Ratio, it penalizes *only* those returns falling below a user-specified target (downside volatility), rather than total volatility.
*   **Value at Risk (VaR 95%):** Quantifies the maximum potential percentage loss of an asset over a 1-day time horizon at a 95% confidence level.
*   **Conditional Value at Risk (CVaR 95%):** Also known as Expected Shortfall, it measures the average expected loss in the worst-case 5% scenarios (the tail risk).

## How to Run This Locally

1. Clone this repository to your computer:
   ```bash
   git clone https://github.com
   cd financial-risk-calculator-python
   ```

2. Install the necessary libraries using the terminal:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the primary risk calculation engine:
   ```bash
   python risk_calculator.py
   ```

##  Built With
*   [yfinance](https://github.com) - For live stock market data fetching.
*   [Scipy Stats](https://scipy.org) - For advanced financial and statistical distributions.
*   [Tabulate](https://pypi.org) - For beautiful terminal table visualizations.
