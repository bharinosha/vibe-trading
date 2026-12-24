import sys, csv, statistics
def sma(xs,n): return [sum(xs[i:i+n])/n for i in range(len(xs)-n+1)]
def rsi(xs,n=14):
    if len(xs)<n+1: return None
    g=[max(0,xs[i]-xs[i-1]) for i in range(1,len(xs))]; l=[max(0,xs[i-1]-xs[i]) for i in range(1,len(xs))]
    ag=sum(g[-n:])/n; al=sum(l[-n:])/n
    return 100 if al==0 else round(100-100/(1+ag/al),2)
def main():
    a=sys.argv[1:]
    if not a: print("usage: python -m vibe_trading <csv prices>"); return
    try: rows=list(csv.reader(open(a[0]))); xs=[float(r[-1]) for r in rows if r and r[-1].replace('.','',1).replace('-','',1).isdigit()]
    except Exception as e: print("read failed:", e); return
    if len(xs)<20: print("need >= 20 rows"); return
    print(f"n={len(xs)} last={xs[-1]} sma20={round(sma(xs,20)[-1],2)} rsi14={rsi(xs)} ret={round((xs[-1]/xs[0]-1)*100,2)}%")
