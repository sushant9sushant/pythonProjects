import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# --- CONFIGURATION ---
MIN_MARKET_CAP_CR = 1000  # Minimum Market Cap in Crore (1000 Cr)
MIN_WEEKLY_GAIN_PERCENT = 5.0  # Minimum weekly gain (5%)


def get_nse_symbols(filename="nse_company_list.txt"):
    """
    Reads a list of NSE symbols from a file and appends the '.NS' suffix.
    NOTE: You must source this file from a reliable data provider or NSE website.
    """
    try:
        with open(filename, 'r') as f:
            # Read symbols, strip whitespace, and append .NS
            #symbols = [line.strip().upper()  for line in f if line.strip()]
            symbols = [line.strip().upper() + ".NS" for line in f if line.strip()]
        return symbols
    except FileNotFoundError:
        print(f"Error: '{filename}' not found. Please create a file with NSE symbols (one per line).")
        return []


def screen_nse_stocks():
    """
    Fetches data and screens stocks based on Market Cap and Weekly Gain criteria.
    """
    nse_symbols = get_nse_symbols()
    if not nse_symbols:
        return

    print(f"Processing {len(nse_symbols)} NSE symbols...")

    # Define the period for weekly change calculation
    end_date = datetime.now().date()
    # Use 8 days to ensure a full 5 trading days of history
    start_date = end_date - timedelta(days=8)

    # 1. Download Historical Data (Open and Close for 1 week)
    try:
        data = yf.download(
            tickers=nse_symbols,
            start=start_date,
            end=end_date,
            interval="1d",
            group_by='ticker'
        )
    except Exception as e:
        print(f"Error downloading data: {e}")
        return

    screened_stocks = []


    # 2. Iterate and apply filters
    for ticker in nse_symbols:
        # yfinance stores data in a multi-level DataFrame, extract the single ticker's data
        try:
            stock_data = data[ticker]
        except KeyError:
            # Skip if no data was found (e.g., delisted stock)
            continue

        # --- Market Cap Check ---
        try:
            stock_info = yf.Ticker(ticker).info
            market_cap = stock_info.get('marketCap', 0)

            # 1 Crore = 10,000,000. Convert Market Cap from absolute value to Crores (INR)
            market_cap_cr = market_cap / 10_000_000

            if market_cap_cr < MIN_MARKET_CAP_CR:
                continue  # Fail market cap filter

        except Exception:
            # Skip if market cap data is unavailable
            continue

        # --- Weekly Change Check ---
        if not stock_data.empty and len(stock_data['Close']) >= 2:
            # Get the closing price from the first and last trading day
            # This is the Open of the oldest day and the Close of the newest day
            start_price = stock_data['Open'].iloc[0]
            end_price = stock_data['Close'].iloc[-1]

            # Calculate the percentage change
            weekly_change_percent = ((end_price - start_price) / start_price) * 100

            if weekly_change_percent > MIN_WEEKLY_GAIN_PERCENT:
                # Pass both filters!
                screened_stocks.append({
                    'Ticker': ticker.replace('.NS', ''),
                    'Market Cap (Cr)': round(market_cap_cr, 2),
                    'Weekly Change (%)': round(weekly_change_percent, 2)
                })

    # 3. Print Results
    if screened_stocks:
        results_df = pd.DataFrame(screened_stocks)
        print("\n✅ Stocks Meeting Criteria:")
        print(results_df.sort_values(by='Weekly Change (%)', ascending=False).to_string(index=False))
    else:
        print("\n❌ No stocks met both criteria this week.")


if __name__ == '__main__':
    # REMEMBER: You must create a file named 'NSE_TICKERS.txt' with symbols (e.g., RELIANCE, TCS)
    # This example will likely fail without a real, populated file.
    screen_nse_stocks()