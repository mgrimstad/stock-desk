"""Build tickers.json for Grim Stock's search suggestions.
Stocks: public NASDAQ/NYSE/NYSE American lists (github.com/rreichel3/US-Stock-Symbols, refreshed daily).
ETFs and indexes: a hand-picked list below (those lists cover stocks only).
Output rows: [symbol, name, exchange code (N=NASDAQ, Y=NYSE, A=NYSE American, ''=let Google Finance decide), size rank 0-20]."""
import json,math,re,sys
SRC=sys.argv[1] if len(sys.argv)>1 else '/tmp/tick'
EX={'nasdaq':'N','nyse':'Y','amex':'A'}
SKIP=re.compile(r'\b(warrants?|units?|rights?|subordinated|notes? due|debentures?|preferred|depositary shares,? each representing|fixed[- ]rate|floating rate|perpetual|trust preferred|senior notes)\b',re.I)
TAIL=re.compile(r'\s+(common stock|common shares|ordinary shares|class [a-c] (common stock|ordinary shares|shares|common shares)|american depositary shares|american depository shares|ads|sponsored ads|new|shares of beneficial interest|beneficial interest|units|common units representing limited partner interests)\b.*$',re.I)
def clean(n):
    n=re.sub(r'\s+',' ',n.replace('&#39;',"'").replace('&amp;','&')).strip()
    k=TAIL.sub('',n).strip(' ,.-')
    return k or n
rows={}
for f,code in EX.items():
    for x in json.load(open(f'{SRC}/{f}.json')):
        s=x['symbol'].strip().upper().replace('/','.')
        n=x['name'] or ''
        if not s or '^' in s or SKIP.search(n) or not re.fullmatch(r'[A-Z][A-Z0-9.]{0,6}',s): continue
        try: cap=float(x.get('marketCap') or 0)
        except ValueError: cap=0
        r=int(max(0,min(20,(math.log10(cap)-6)*1.6))) if cap>1e6 else 0
        if s not in rows or r>rows[s][3]: rows[s]=[s,clean(n),code,r]
ETF='''SPY|SPDR S&P 500 ETF Trust
VOO|Vanguard S&P 500 ETF
IVV|iShares Core S&P 500 ETF
QQQ|Invesco QQQ Trust (Nasdaq-100)
QQQM|Invesco NASDAQ 100 ETF
DIA|SPDR Dow Jones Industrial Average ETF
IWM|iShares Russell 2000 ETF
VTI|Vanguard Total Stock Market ETF
VT|Vanguard Total World Stock ETF
RSP|Invesco S&P 500 Equal Weight ETF
MDY|SPDR S&P MidCap 400 ETF
IJH|iShares Core S&P Mid-Cap ETF
IJR|iShares Core S&P Small-Cap ETF
VUG|Vanguard Growth ETF
VTV|Vanguard Value ETF
SCHD|Schwab US Dividend Equity ETF
VIG|Vanguard Dividend Appreciation ETF
VYM|Vanguard High Dividend Yield ETF
MTUM|iShares MSCI USA Momentum Factor ETF
QUAL|iShares MSCI USA Quality Factor ETF
USMV|iShares MSCI USA Min Vol Factor ETF
XLK|Technology Select Sector SPDR Fund
XLF|Financial Select Sector SPDR Fund
XLE|Energy Select Sector SPDR Fund
XLV|Health Care Select Sector SPDR Fund
XLY|Consumer Discretionary Select Sector SPDR Fund
XLP|Consumer Staples Select Sector SPDR Fund
XLI|Industrial Select Sector SPDR Fund
XLB|Materials Select Sector SPDR Fund
XLU|Utilities Select Sector SPDR Fund
XLRE|Real Estate Select Sector SPDR Fund
XLC|Communication Services Select Sector SPDR Fund
SMH|VanEck Semiconductor ETF
SOXX|iShares Semiconductor ETF
IGV|iShares Expanded Tech-Software Sector ETF
XBI|SPDR S&P Biotech ETF
IBB|iShares Biotechnology ETF
KRE|SPDR S&P Regional Banking ETF
KBE|SPDR S&P Bank ETF
ITB|iShares US Home Construction ETF
XHB|SPDR S&P Homebuilders ETF
IYT|iShares US Transportation ETF
XRT|SPDR S&P Retail ETF
ITA|iShares US Aerospace & Defense ETF
XAR|SPDR S&P Aerospace & Defense ETF
UFO|Procure Space ETF
ARKK|ARK Innovation ETF
ARKX|ARK Space Exploration & Innovation ETF
CIBR|First Trust NASDAQ Cybersecurity ETF
BOTZ|Global X Robotics & Artificial Intelligence ETF
AIQ|Global X Artificial Intelligence & Technology ETF
URA|Global X Uranium ETF
NLR|VanEck Uranium and Nuclear ETF
TAN|Invesco Solar ETF
ICLN|iShares Global Clean Energy ETF
LIT|Global X Lithium & Battery Tech ETF
COPX|Global X Copper Miners ETF
GDX|VanEck Gold Miners ETF
GDXJ|VanEck Junior Gold Miners ETF
XOP|SPDR S&P Oil & Gas Exploration & Production ETF
OIH|VanEck Oil Services ETF
JETS|U.S. Global Jets ETF
KWEB|KraneShares CSI China Internet ETF
EFA|iShares MSCI EAFE ETF
EEM|iShares MSCI Emerging Markets ETF
VEA|Vanguard FTSE Developed Markets ETF
VWO|Vanguard FTSE Emerging Markets ETF
FXI|iShares China Large-Cap ETF
EWJ|iShares MSCI Japan ETF
EWZ|iShares MSCI Brazil ETF
INDA|iShares MSCI India ETF
EWT|iShares MSCI Taiwan ETF
TLT|iShares 20+ Year Treasury Bond ETF
IEF|iShares 7-10 Year Treasury Bond ETF
SHY|iShares 1-3 Year Treasury Bond ETF
SGOV|iShares 0-3 Month Treasury Bond ETF
BIL|SPDR Bloomberg 1-3 Month T-Bill ETF
AGG|iShares Core US Aggregate Bond ETF
BND|Vanguard Total Bond Market ETF
LQD|iShares iBoxx $ Investment Grade Corporate Bond ETF
HYG|iShares iBoxx $ High Yield Corporate Bond ETF
JNK|SPDR Bloomberg High Yield Bond ETF
TIP|iShares TIPS Bond ETF
GLD|SPDR Gold Trust
IAU|iShares Gold Trust
SLV|iShares Silver Trust
USO|United States Oil Fund
UNG|United States Natural Gas Fund
DBC|Invesco DB Commodity Index Tracking Fund
CPER|United States Copper Index Fund
UUP|Invesco DB US Dollar Index Bullish Fund
IBIT|iShares Bitcoin Trust ETF
FBTC|Fidelity Wise Origin Bitcoin Fund
GBTC|Grayscale Bitcoin Trust ETF
ETHA|iShares Ethereum Trust ETF
BITO|ProShares Bitcoin Strategy ETF
TQQQ|ProShares UltraPro QQQ (3x)
SQQQ|ProShares UltraPro Short QQQ (-3x)
UPRO|ProShares UltraPro S&P 500 (3x)
SPXU|ProShares UltraPro Short S&P 500 (-3x)
SPXL|Direxion Daily S&P 500 Bull 3X Shares
SOXL|Direxion Daily Semiconductor Bull 3X Shares
SOXS|Direxion Daily Semiconductor Bear 3X Shares
TNA|Direxion Daily Small Cap Bull 3X Shares
TZA|Direxion Daily Small Cap Bear 3X Shares
TECL|Direxion Daily Technology Bull 3X Shares
UVXY|ProShares Ultra VIX Short-Term Futures ETF
VXX|iPath Series B S&P 500 VIX Short-Term Futures ETN
INDEXCBOE:VIX|CBOE Volatility Index (VIX, the fear gauge)'''
for line in ETF.splitlines():
    s,n=line.split('|',1)
    rows[s]=[s,n,'',8]   # ETFs rank like a large-cap stock, below the mega-caps
out=sorted(rows.values(),key=lambda r:(-r[3],r[0]))
json.dump(out,open('tickers.json','w'),separators=(',',':'),ensure_ascii=False)
print(len(out),'symbols')
