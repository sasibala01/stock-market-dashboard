import yfinance as yf
import plotly.graph_objects as go
from django.shortcuts import render

def home(request):
    symbol = request.GET.get('symbol', 'RELIANCE.NS')
    ticker = yf.Ticker(symbol)
    hist = ticker.history(period='1mo')

    fig = go.Figure(data=[go.Candlestick(
        x=hist.index, open=hist['Open'],
        high=hist['High'], low=hist['Low'],
        close=hist['Close'])])
    fig.update_layout(title=f"{symbol} - Last 1 Month", xaxis_rangeslider_visible=False)
    chart = fig.to_html(full_html=False)

    price = round(hist['Close'].iloc[-1], 2) if not hist.empty else 0
    info = ticker.info

    return render(request, 'dashboard.html', {
        'chart': chart, 'symbol': symbol, 'price': price,
        'name': info.get('longName', symbol)
    })
