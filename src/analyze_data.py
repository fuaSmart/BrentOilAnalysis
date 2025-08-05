import pandas as pd
import matplotlib.pyplot as plt

file_path = '../data/BrentOilPrices.csv'

try:
    df = pd.read_csv(file_path)
    print("Data loaded successfully.")
except FileNotFoundError:
    print(f"Error: The file at {file_path} was not found.")
    exit()

print("\n--- Initial Data Info ---")
df.info()
print("\nFirst 5 rows of the dataset:")
print(df.head())

df['Date'] = pd.to_datetime(df['Date'], format='%d-%b-%y')

df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

df.dropna(subset=['Price'], inplace=True)

df.set_index('Date', inplace=True)


plt.figure(figsize=(12, 6))
plt.plot(df.index, df['Price'])
plt.title('Brent Oil Prices Over Time')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.grid(True)
plt.tight_layout()

output_file_path = '../output/BrentOilPrices_Plot.png'
plt.savefig(output_file_path)
print(f"\nPlot saved to {output_file_path}")

plt.show()

print("\n--- Summary of Model and Data ---")
print(f"Dataset covers the period from {df.index.min().strftime('%Y-%m-%d')} to {df.index.max().strftime('%Y-%m-%d')}.")
print(f"The average price over this period is ${df['Price'].mean():.2f}.")
print("The data represents daily Brent oil prices, which is a time-series dataset.")
print("The data is well-suited for a time-series model (like ARIMA, LSTM) to forecast future prices based on historical trends.")
print("Future tasks could include: finding major price events, adding external data like geopolitical events, and building a predictive model.")