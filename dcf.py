def fucf(revenue, EBITmar, tr, DA, cpx, pluswc):
    EBIT=revenue*EBITmar
    fcf=EBIT*(1-tr)+DA-cpx-pluswc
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

r=0.1
g=0.02

year1 = fucf(1000, 0.2, 0.25, 50, 80, 20)
year2 = fucf(1100, 0.2, 0.25, 50, 80, 20)
year3 = fucf(1200, 0.2, 0.25, 50, 80, 20)

fc = dcf([year1, year2, year3], r)
tvf=teva(year3, g, r)
pvf=tvf/((1+r)**3)
ev=fc+pvf
print(ev)

def eqvf(entv, debt, cash, shares):
    eqv=entv-debt+cash
    vps=eqv/shares
    return(vps)

vpsf=eqvf(ev, 400, 100, 100)
print(vpsf)