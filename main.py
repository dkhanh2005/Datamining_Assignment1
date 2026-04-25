import warnings
warnings.filterwarnings("ignore", category=UserWarning)

import pandas as pd

price = pd.read_excel("Simplize_FPT_PriceHistory_20250315.xlsx", header=5)
fin = pd.read_excel("Simplize_FPT_FinancialIndicator_20250315.xlsx", header=6)

price.columns = price.columns.str.strip()
fin.columns = fin.columns.str.strip()

print("PRICE COLUMNS:")
print(price.columns.tolist())

print("\nFINANCIAL COLUMNS:")
print(fin.columns.tolist())

print("\nPRICE SHAPE:", price.shape)
print("FINANCIAL SHAPE:", fin.shape)