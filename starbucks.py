import yfinance as yf
import pandas as pd

company=yf.Ticker("SBUX")
income= company.income_stmt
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
debt=bs.loc["Total Debt"].iloc[0]-bs.loc["Capital Lease Obligations"].iloc[0]
cash=bs.loc["Cash And Cash Equivalents"].iloc[0]
shares=bs.loc["Ordinary Shares Number"].iloc[0]

starbucks=[revenue, ebitmar, tr, da, cpx, pluswc]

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

hist_fufc=(fucf(*starbucks))

growth=0.04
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
f_tax=0.25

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
rates = [0.08, 0.09, 0.1, 0.11]

table = pd.DataFrame()
for growth_rate in growths:
    value_share_rates = []
    for rate in rates:
        value_share_rates.append(value_share(rate, growth_rate))
    table[growth_rate] = value_share_rates

table.index = rates
print(table.round(2))




