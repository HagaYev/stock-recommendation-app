import pandas as pd
import matplotlib.pyplot as plt

# Load the Excel file containing all stock data
ALL_STOCKS_PATH = r"C:\Users\hagay\PycharmProjects\Investing_Recomandation_Project\all_stock_data.xlsx"
data = pd.read_excel(ALL_STOCKS_PATH)

# Print the shape of the dataset
print(f"There are:  {data.shape[0]} companies and {data.shape[1]} features.")
print("-" * 80)

# Display general information about the dataset
data.info()
print("-" * 80)

# Display summary statistics for numeric columns
print(data.describe())
print("-" * 80)

# Plot histograms for only numeric features
numeric_cols = data.select_dtypes(include='number').columns
data[numeric_cols].hist(
    bins=int(len(data)**0.5)
    figsize=(20,20),
    color='skyblue',
    edgecolor='black'
)
# Add a global title to the histogram plots
plt.suptitle("Histograms of Numeric Features")
plt.show()