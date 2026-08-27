import numpy as np
import pandas as pd
import scipy.stats as stats
import yfinance as yf
from tabulate import tabulate


class FinancialRiskCalculator:

    def __init__(self, tickers, period="3y", risk_free_rate=0.04):
        """Initializes the Risk Calculator.

        tickers: List of asset symbols (e.g., ['AAPL', 'MSFT'])
        period: Time horizon for historical data (e.g., '3y' for 3 years)
        risk_free_rate: Annualized risk-free return rate (e.g., 0.04 for 4%)
        """
        self.tickers = tickers
        self.period = period
        self.rf_daily = risk_free_rate / 252  # Convert annual rate to daily rate

    def fetch_data(self):
        """Fetches historical closing prices from Yahoo Finance and calculates daily returns."""
        print(
            f" Fetching {self.period} of historical data from Yahoo Finance..."
        )
        data = yf.download(self.tickers, period=self.period)["Close"]

        # If only one ticker is requested, convert the pandas Series to a DataFrame
        if isinstance(data, pd.Series):
            data = data.to_frame()

        # Compute daily percentage change returns
        daily_returns = data.pct_change().dropna()
        return daily_returns

    def calculate_sortino_ratio(self, daily_returns):
        """Calculates the annualized Sortino Ratio.

        Unlike the Sharpe ratio, this penalizes only negative excess returns
        (downside deviation), as upside volatility is beneficial to investors.
        """
        sortino_metrics = {}

        for ticker in daily_returns.columns:
            returns = daily_returns[ticker]

            # Calculate daily excess returns over the risk-free rate
            excess_returns = returns - self.rf_daily
            mean_excess_return = excess_returns.mean()

            # Isolate downside returns (returns below the risk-free benchmark)
            downside_returns = returns[returns < self.rf_daily]

            # Calculate daily and annualized downside deviation
            downside_deviation = np.sqrt(np.mean(downside_returns**2))
            annualized_downside = downside_deviation * np.sqrt(252)

            # Annualize the mean excess return
            annualized_excess_return = mean_excess_return * 252

            # Calculate the final Sortino Ratio
            if annualized_downside > 0:
                sortino = annualized_excess_return / annualized_downside
            else:
                sortino = np.nan

            sortino_metrics[ticker] = sortino

        return sortino_metrics

    def calculate_value_at_risk(self, daily_returns, confidence_level=0.95):
        """Calculates historical Value at Risk (VaR) and Conditional VaR (CVaR).

        Daily VaR (95%): The maximum expected loss on a single day with 95%
        confidence. Daily CVaR (95%): The average expected loss in the worst
        5% of market outcomes.
        """
        var_metrics = {}
        cvar_metrics = {}

        for ticker in daily_returns.columns:
            returns = daily_returns[ticker]

            # Historical VaR via percentage percentile calculation
            var_percentile = 1 - confidence_level
            var_value = np.percentile(returns, var_percentile * 100)

            # Historical CVaR (Average return of scenarios worse than the VaR threshold)
            cvar_value = returns[returns <= var_value].mean()

            # Convert to absolute percentage numbers for easy presentation (e.g., 2.5%)
            var_metrics[ticker] = abs(var_value) * 100
            cvar_metrics[ticker] = abs(cvar_value) * 100

        return var_metrics, cvar_metrics

    def run_analysis(self):
        """Executes the quantitative models and prints results in a clean table format."""
        daily_returns = self.fetch_data()
        sortino = self.calculate_sortino_ratio(daily_returns)
        var_95, cvar_95 = self.calculate_value_at_risk(
            daily_returns, confidence_level=0.95
        )

        output_table = []
        print("\n Quantitative Risk Metrics Report")
        print("=" * 75)

        for ticker in daily_returns.columns:
            # Calculate standard annualized return for comparison context
            ann_return = daily_returns[ticker].mean() * 252 * 100

            output_table.append(
                [
                    ticker,
                    f"{ann_return:.1f}%",
                    f"{sortino[ticker]:.2f}",
                    f"{var_95[ticker]:.2f}%",
                    f"{cvar_95[ticker]:.2f}%",
                ]
            )

        headers = [
            "Asset Ticker",
            "Annual Return",
            "Sortino Ratio",
            "Daily VaR (95%)",
            "Daily CVaR (95%)",
        ]
        print(tabulate(output_table, headers=headers, tablefmt="grid"))


# --- Script Execution Block ---
if __name__ == "__main__":
    # Define target liquid assets (SPY = S&P 500, QQQ = Nasdaq, AAPL = Apple, BTC-USD = Bitcoin)
    my_assets = ["SPY", "QQQ", "AAPL", "BTC-USD"]

    # Initialize calculation matrix using a 4% standard annualized Risk-Free Rate
    calculator = FinancialRiskCalculator(
        tickers=my_assets, period="3y", risk_free_rate=0.04
    )
    calculator.run_analysis()
