##This session present how to import companies finance data



---


"""
This session present nseveral ways to import companies information:


1.   yfinance- stocks prices and company info
2.   Finnhub- news and other information
3.   SEC API- companies filings

"""





---


"""
**DataType 1:  yfinance API for Stocks prices**

Required libraries
"""
import yfinance as yf
from datetime import datetime, timedelta
import pandas as pd

Importing stocks prices function

def is_weekday(date):
    return date.weekday() < 5

def get_stock_prices(symbol, start_date, end_date):
    all_days = pd.date_range(start=start_date, end=end_date)
    weekdays = [day for day in all_days if is_weekday(day)]
    print("weekdays:",weekdays)

    if not weekdays:
        print("You chose weekend dates")
        return None
        
    else:
        data = yf.download(symbol, start_date, end_date)
        return data
"""
Example: function call
"""
ticker = "AAPL"

data = get_stock_prices(ticker, "2025-05-07", "2025-06-07")
print(data[["Open", "High", "Low", "Close", "Volume"]])



---


"""
**DataType 2: Company information from yfinance**
"""
"""
Required libraries
"""
import yfinance as yf

"""
Importing company information
"""

ticker = "AAPL"

yf_ticker = yf.Ticker(ticker)
info = yf_ticker.info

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

print("=== מידע כללי על מניית TSLA ===")
for field in general_fields:
    value = info.get(field, "N/A")
    print(f"{field}: {value}")



---


"""
**DataType 3: Company news and information from finnhub**
"""
"""
Required libraries
"""

import requests
from datetime import datetime, timedelta

API_KEY = "d2audo1r01qgk9ugoe8gd2audo1r01qgk9ugoe90"

# 30 days news
today = datetime.today().date()
week_ago = today - timedelta(days=30)

ticker = "TSLA"

url = f"https://finnhub.io/api/v1/company-news?symbol={ticker}&from={week_ago}&to={today}&token={API_KEY}"

response = requests.get(url)

if response.status_code == 200:
    news_list = response.json()
    
    if news_list:
        for i, news in enumerate(news_list[:5], start=1):  # מציג את 5 החדשות הראשונות
            print(f"\n--- News {i} ---")
            print("Headline:", news.get("headline"))
            print("Source:", news.get("source"))
            print("Date:", datetime.fromtimestamp(news.get("datetime")))
            print("URL:", news.get("url"))
            print("Category:", news.get("category"))
            print("Image URL:", news.get("image"))
            print("Summary:", news.get("summary"))
            print("Language:", news.get("lang"))
            print("Related Tickers:", news.get("related"))
    else:
        print("There are not news about the company")
else:
    print(f"ERROR {response.status_code}")




---


"""
**DataType 4: Company reports info**
"""
"""
Required libraries
"""
import yfinance as yf
import pandas as pd

"""
Desired labeles 
"""

ticker = yf.Ticker("TSLA")

fields = [
    "Total Revenue",
    "Cost Of Revenue",
    "Gross Profit",
    "Operating Expenses",
    "Selling General Administrative",
    "Research Development",
    "Operating Income",
    "EBIT",
    "EBITDA",
    "Net Income",
    "Basic EPS",
    "Diluted EPS",
    "Interest Expense",
    "Income Tax Expense"
]

# panda table format function
def make_table(financials, fields):
    df = pd.DataFrame()
    for field in fields:
        if field in financials.index:
            df[field] = financials.loc[field]
    df = df.transpose()  # מעביר עמודות לשורות
    return df

# annual reports
annual_income = ticker.financials
annual_table = make_table(annual_income, fields)
print("=== Annual Income Statement ===")
print(annual_table)

# quarterly reports
quarterly_income = ticker.quarterly_financials
quarterly_table = make_table(quarterly_income, fields)
print("\n=== Quarterly Income Statement ===")
print(quarterly_table)



---


"""
**DataType 5: Company reports info from SEC**
"""


---


"""
API sources

https://www.youtube.com/watch?v=Wr1NoM3JkTo

https://github.com/AdamGetbags/secAPI/blob/main/secFilingScraper.py#L18
"""

"""
Required libraries
"""
import requests
import pandas as pd

headers = {'User-Agent': "email@address.com"}

# get all companies data
companyTickers = requests.get(
    "https://www.sec.gov/files/company_tickers.json",
    headers=headers
    )

"""
Companies dictionery
"""

print(companyTickers.json().keys())

firstEntry = companyTickers.json()['3']
print(firstEntry)

Parse CIK- without leading zeros

directCik = companyTickers.json()['0']['cik_str']

print(directCik)

# dictionary to dataframe
companyData = pd.DataFrame.from_dict(companyTickers.json(), orient='index')
print(companyData)

"""
Add leading zeros to CIK
"""

companyData['cik_str'] = companyData['cik_str'].astype(str).str.zfill(10)

cik = companyData[0:1].cik_str[0]

# get company specific filing metadata
filingMetadata = requests.get(
    f'https://data.sec.gov/submissions/CIK{cik}.json',
    headers=headers
    )

"""
Data dictionary exploration
"""

# review json 
print(filingMetadata.json().keys())
filingMetadata.json()['filings']
filingMetadata.json()['filings'].keys()
filingMetadata.json()['filings']['recent']
filingMetadata.json()['filings']['recent'].keys()

# dictionary to dataframe
allForms = pd.DataFrame.from_dict(
             filingMetadata.json()['filings']['recent']
             )
print(allForms)

# review columns
allForms.columns
allForms[['accessionNumber', 'reportDate', 'form']].head(5)

# 10-Q metadata
allForms.iloc[1]

# get company facts data
companyFacts = requests.get(
    f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json',
    headers=headers
    )

#review data
companyFacts.json().keys()
companyFacts.json()['facts']
companyFacts.json()['facts'].keys()

# filing metadata
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding']
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding'].keys()
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding']['units']
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding']['units']['shares']
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding']['units']['shares'][0]

# concept data // financial statement line items
companyFacts.json()['facts']['us-gaap']
companyFacts.json()['facts']['us-gaap'].keys()

# different amounts of data available per concept
companyFacts.json()['facts']['us-gaap']['AcceleratedShareRepurchaseProgramAdjustment']
companyFacts.json()['facts']['us-gaap']['Revenues']
companyFacts.json()['facts']['us-gaap']['Assets']

companyFacts = requests.get(
    f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json',
    headers=headers
    )

#review data
companyFacts.json().keys()
companyFacts.json()['facts']
companyFacts.json()['facts'].keys()

# filing metadata
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding']
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding'].keys()
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding']['units']
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding']['units']['shares']
companyFacts.json()['facts']['dei'][
    'EntityCommonStockSharesOutstanding']['units']['shares'][0]

# concept data // financial statement line items
companyFacts.json()['facts']['us-gaap']
companyFacts.json()['facts']['us-gaap'].keys()

# different amounts of data available per concept
companyFacts.json()['facts']['us-gaap']['AccountsPayable']
companyFacts.json()['facts']['us-gaap']['Revenues']
companyFacts.json()['facts']['us-gaap']['Assets']


"""
Example of plotting filling data
"""

# review data
companyConcept.json().keys()
companyConcept.json()['units']
companyConcept.json()['units'].keys()
companyConcept.json()['units']['USD']
companyConcept.json()['units']['USD'][0]

# parse assets from single filing
companyConcept.json()['units']['USD'][0]['val']

# get all filings data 
assetsData = pd.DataFrame.from_dict((
               companyConcept.json()['units']['USD']))

# review data
assetsData.columns
assetsData.form

# get assets from 10Q forms and reset index
assets10Q = assetsData[assetsData.form == '10-Q']
assets10Q = assets10Q.reset_index(drop=True)

# plot 
assets10Q.plot(x='end', y='val')
