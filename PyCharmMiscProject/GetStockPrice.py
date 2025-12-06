import yfinance as yf


#C:\Users\susha\AppData\Local\Programs\Python\Python313

#python -m pip install yfinance
#python -m pip install --upgrade pip
#python -m pip install yfinance pandas

#python -m pip install pandas openpyxl




def get_nse_stock_price(nse_ticker_with_suffix):
    """
    Retrieves the current market price for a given NSE ticker symbol (e.g., RELIANCE.NS).
    """
    try:
        # 1. Create a Ticker object
        stock = yf.Ticker(nse_ticker_with_suffix)

        # 2. Get the current price from the 'info' dictionary
        current_price = stock.info.get('regularMarketPrice')

        if current_price:
            print(f"✅ Current Price of {nse_ticker_with_suffix} (NSE): ₹{current_price:,.2f}")
        else:
            print(f"❌ Could not retrieve price for {nse_ticker_with_suffix}. Check the ticker.")

    except Exception as e:
        print(f"An error occurred: {e}")