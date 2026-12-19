import yfinance as yf
import pandas as pd

ticker=input("Name the ticker of the company you wish to valuate.")
growth=float(input("Input your company's growth, e.g 0.04 for 4% growth"))

company=yf.Ticker(ticker)
income= company.income_stmt
if "Operating Income" not in income.index:
    raise SystemExit("No operating income data, so I can't continue.")
revenue=income.loc["Total Revenue"]
ebit=income.loc["Operating Income"]
ebitmar=ebit/revenue
txpd=income.loc["Tax Provision"]
pbtx=income.loc["Pretax Income"]
tr=txpd/pbtx
cash_table=company.cashflow
da=cash_table.loc["Depreciation And Amortization"]
cpx=abs(cash_table.loc["Capital Expenditure"])
pluswac=cash_table.loc["Change In Working Capital"]+cash_table.loc["Other Non Cash Items"]
pluswc=(-pluswac)

bs=company.balance_sheet
debt=bs.loc["Total Debt"].iloc[0]-bs.loc["Capital Lease Obligations"].fillna(0).iloc[0]
cash=bs.loc["Cash And Cash Equivalents"].iloc[0]
shares=bs.loc["Ordinary Shares Number"].iloc[0]

inputs=[revenue, ebitmar, tr, da, cpx, pluswc]

def fucf(revenue, EBITmar, tr, da, cpx, pluswc):
    EBIT=revenue*EBITmar
    fcf=EBIT*(1-tr)+da-cpx-pluswc
    return(fcf)

def dcf(values, r):
    n=0
    total=0
    for value in values:
        n+=1
        pv=value/((1+r)**n)
        total+=pv
    return(total)

def teva(fyfcf, g, r):
    tv=fyfcf*(1+g)/(r-g)
    return(tv)

hist_fufc=(fucf(*inputs))

revfc=[]
rev=revenue.iloc[0]

for i in range (5):
    rev*=(1+growth)
    revfc.append(rev)

f_tax=0.25

beta=company.info["beta"]
price=company.info["currentPrice"]
index=yf.Ticker("^TNX")
recent=index.history(period="5d")
rf=(recent["Close"].iloc[-1])/100
erp=0.05
cost_eqty=rf+beta*erp

def WACC(E, D, cost_eqty, cost_debt, tax):
    V=E+D
    rate=(E/V)*cost_eqty+(D/V)*cost_debt*(1-tax)
    return(rate)

wacc_rate=WACC(price*shares, debt, cost_eqty, rf+0.01, f_tax)

da_pct=da/revenue
cpx_pct=cpx/revenue
wc_pct=pluswc/revenue
f_margin=ebitmar.mean()
f_da=da_pct.mean()
f_wc=wc_pct.mean()
f_cpx=cpx_pct.mean()

g=0.02
r=wacc_rate

fcf_fc=[]
for x in revfc:
    cfucf=fucf(x, f_margin, f_tax, x*f_da, x*f_cpx, x*f_wc)
    fcf_fc.append(cfucf)

def eqvf(entv, debt, cash, shares):
    eqv=entv-debt+cash
    vps=eqv/shares
    return(vps)

def value_share(r, g):
    pv_fcf = dcf(fcf_fc, r)
    tv = teva(fcf_fc[-1], g, r)
    pv_tv = tv / ((1 + r) ** 5)
    ev = pv_tv + pv_fcf
    vps = eqvf(ev, debt, cash, shares)
    return(vps)

growths = [0.01, 0.02, 0.03]
rates = [wacc_rate - 0.02, wacc_rate-0.01, wacc_rate, wacc_rate+0.01, wacc_rate +0.02]

table = pd.DataFrame()
for growth_rate in growths:
    value_share_rates = []
    for rate in rates:
        value_share_rates.append(value_share(rate, growth_rate))
    table[growth_rate] = value_share_rates

table.index = [round(x, 4) for x in rates]
print(table.round(2))
print(f"{ticker}'s value per share is: {value_share(r,g):.2f}")
print(f"The current share price is: {price}")
print(f"The discount rate used is {wacc_rate:.1%}")



