import pandas as pd
import yfinance as yf

# All companies tickers for database
sp500_tickers = [
'MMM','ABT','ABBV','ABMD','ACN','ATVI','ADBE','AMD','AAP','AES','AFL','A','APD','AKAM','ALK','ALB',
'ARE','ALXN','ALGN','ALLE','LNT','ALL','GOOGL','GOOG','MO','AMZN','AMCR','AEE','AAL','AEP','AXP',
'AIG','AMT','AWK','AMP','ABC','AME','AMGN','APH','ADI','ANSS','AON','APA','AAPL','AMAT','APTV','ADM',
'ADSK','ADP','AZO','AVB','AVY','BKR','BALL','BAC','BAX','BDX','BRK.B','BBY','BIO','BIIB','BLK','BA',
'BK','BWA','BXP','BSX','BMY','AVGO','BR','BF.B','CHRW','COG','CDNS','CPB','COF','CAH','KMX','CCL','CARR',
'CTLT','CAT','CBOE','CBRE','CDW','CE','CNC','CNP','CDAY','CF','CRL','SCHW','CHTR','CVX','CMG','CB','CHD',
'CI','CINF','CTAS','CSCO','C','CFG','CTXS','CLX','CME','CMS','KO','CTSH','CL','CMCSA','CMA','CAG','CXO',
'COST','CCI','CSX','CMI','CVS','DHI','DHR','DRI','DVA','DE','DAL','XRAY','DVN','DXCM','FANG','DLR','DFS',
'DOCU','DOW','DTE','DUK','DRE','DD','DXC','EMN','ETN','EBAY','ECL','EIX','EW','EA','EMR','ENPH','ETR',
'EOG','EFX','EQIX','EQR','ESS','EL','EVRG','ETSY','RE','EXC','EXPE','EXPD','EXR','XOM','FFIV','FB','FAST',
'FRT','FDX','FIS','FITB','FE','FRC','FISV','FLT','FMC','F','FTNT','FTV','FBHS','FOXA','FOX','BEN','FCX',
'GPS','GRMN','IT','GE','GNRC','GD','GEHC','GILD','GIS','GL','GLW','GPN','GM','GPC','GILD','GWW','HAL',
'HBI','HIG','HAS','HCA','PEAK','HSIC','HSY','HES','HLT','HOLX','HD','HON','HRL','HST','HWM','HPQ','HUM',
'HBAN','HII','IEX','IDXX','INFO','ITW','ILMN','INCY','IR','INTC','ICE','IBM','IP','IPG','IFF','INTU',
'ISRG','IVZ','IQV','IRM','JKHY','J','JBHT','SJM','JNJ','JCI','JPM','JNPR','KSU','K','KEY','KEYS','KMB',
'KIM','KMI','KLAC','KSS','KHC','KR','LHX','LH','LRCX','LW','LVS','LEG','LDOS','LEN','LLY','LNC','LIN',
'LRI','LKQ','LMT','L','LOW','LYV','MTB','MRO','MPC','MKTX','MAR','MMC','MLM','MAS','MA','MTCH','MKC',
'MCD','MCK','MDT','MRK','MET','MTD','MGM','MCHP','MU','MSFT','MAA','MHK','TAP','MDLZ','MNST','MCO',
'MS','MOS','MSI','MSCI','NDAQ','NTAP','NFLX','NWL','NEM','NWSA','NWS','NEE','NLSN','NKE','NI','NSC',
'NTRS','NOC','NLOK','NCLH','NOV','NRG','NUE','NVDA','NVR','NXPI','ORLY','OXY','ODFL','OMC','OKE','ORCL',
'OGN','OTIS','PCAR','PKG','PARA','PH','PAYX','PAYC','PYPL','PNR','PBCT','PEP','PKI','PRGO','PFE','PM',
'PSX','PNW','PXD','PNC','POOL','PPG','PPL','PFG','PG','PGR','PLD','PRU','PEG','PTC','QRVO','QCOM','PWR',
'DGX','RL','RJF','RTX','O','REG','REGN','RF','RSG','RMD','RHI','ROK','ROL','ROP','ROST','RCL','SPGI','CRM',
'SBM','SNA','SEDG','SEE','SRE','NOW','SHW','SPG','SWKS','SLB','STX','STZ','SYK','SIVB','SYF','SNPS','SYY',
'TMUS','TROW','TTWO','TPR','TGT','TEL','FTI','TXN','TXT','TMO','TIF','TJX','TSCO','TT','TDY','TRV','TRMB',
'TFC','TWTR','TYL','TSN','USB','UDR','ULTA','UAA','UNP','UAL','UNH','UPS','URI','UHS','UNM','VLO','VTR',
'VRSN','VRSK','VZ','VRTX','VFC','VIAC','VTRS','V','VICI','VMC','WAB','WMT','WBA','DIS','WM','WAT','WEC',
'WFC','WELL','WST','WRB','WMB','WLTW','WY','WHR','WEX','WDC','WU','WRK','WYNN','XEL','XRX','XYL','YUM',
'ZBRA','ZBH','ZION','ZTS'
]

companyTickers = sp500_tickers

def get_all_companies_data(companyTickers):
    general_fields = [
        "symbol", "shortName", "longName", "exchange", "currency",
        "sector", "industry", "website", "country", "fullTimeEmployees",
        "marketCap", "previousClose", "open", "dayHigh", "dayLow", "volume",
        "averageVolume", "trailingPE", "forwardPE", "dividendYield",
        "dividendRate", "dividendDate", "exDividendDate", "beta", "beta3Year",
        "priceToBook", "bookValue", "earningsQuarterlyGrowth", "earningsGrowth",
        "revenueGrowth", "profitMargins", "operatingMargins", "grossMargins",
        "floatShares", "sharesOutstanding", "sharesShort", "shortPercentOfFloat",
        "heldPercentInsiders", "heldPercentInstitutions", "enterpriseValue",
        "priceToSalesTrailing12Months", "logo_url", 'longBusinessSummary'
    ]

    all_data = []
    failed_tickers = []
    for ticker in companyTickers:
        try:
            yf_ticker = yf.Ticker(ticker)
            info = yf_ticker.info
            stock_data = {field: info.get(field, None) for field in general_fields}
            all_data.append(stock_data)
        except Exception as e:
            print(f"Error fetching {ticker}: {e}")
            failed_tickers.append(ticker)

    df = pd.DataFrame(all_data)
    df.to_excel("all_stock_data.xlsx", index=False)

    if failed_tickers:
        print(f"Failed tickers: {failed_tickers}")

get_all_companies_data(companyTickers)
