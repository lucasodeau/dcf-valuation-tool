# DCF Valuation Tool

A Python tool that estimates what a company's shares are worth, using a discounted cash flow (DCF) model and live financial data.

## What it does
- Takes a stock ticker and a revenue growth rate
- Downloads the company's financials from Yahoo Finance
- Estimates value per share and compares it with the current price
- Shows how the value changes with different discount and long-term growth rates

## How to run
```
pip install yfinance pandas
python companydcf.py
```

## How it works
1. Calculates past free cash flow
2. Forecasts 5 years of revenue and free cash flow
3. Calculates the discount rate (WACC)
4. Discounts the cash flows and terminal value to today
5. Subtracts debt, adds cash and divides by the number of shares

## Key assumptions
- **Margins, capex, D&A and working capital:** average % of revenue over the available years
- **Tax rate:** 25%
- **Long-term growth:** 2%
- **Equity risk premium:** 5%
- **Cost of debt:** US 10-year yield + 1%

## Example: Starbucks (December 2026)
- Estimated value: **$33.76** per share, at 4% revenue growth and a 9.3% WACC
- Share price: **$104.88**
- With 8% growth and a 15% margin, the value is still only about $53, so the market seems to expect a much stronger recovery

## Limitations
- Not suitable for banks or insurers
- Very sensitive to the discount rate and long-term growth
- Can fail if Yahoo Finance is missing a data row
- A learning project, not investment advice

## What I learned
- Checking my free cash flow against Yahoo's showed that rent was being counted twice. Fixing it raised the value from $12.78 to $30.26
- Small changes in assumptions can matter more than the calculations

## Files
- `dcf.py`: basic model with made-up numbers
- `starbucks.py`: Starbucks model
- `companydcf.py`: works with a ticker you type in