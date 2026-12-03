#Run "pip install yfinance" in a terminal

import yfinance as yf

stocklist=["GOOGL", "AMZN", "AAPL", "RBLX", "SMSN.IL", "F", "GMCO34.SA", "NVDA", "UAL", "NKE"]
for x in range(0,10):
    stock = yf.Ticker(stocklist[x])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print(str(stocklist[x])+" Current Price:", current_price)