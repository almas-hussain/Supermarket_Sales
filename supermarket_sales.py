import csv
import numpy as np

filename = "supermarket_sales.csv"

product_lines = []
quantities = []
unit_prices = []
totals = []
gross_incomes =[]

with open(filename, mode='r') as file: # reading the csv file
    reader = csv.DictReader(file)
    for row in reader: # extract data & convert to diff types
        product_lines.append(row['Product line'])
        quantities.append(int(row['Quantity']))
        unit_prices.append(float(row['Unit price']))
        totals.append(float(row['Total']))
        gross_incomes.append(float(row['gross income']))

# Converting numerical lists to numpy arrays for fast analysis
np_product_lines = np.array(product_lines)
np_quantities = np.array(quantities)
np_unit_prices = np.array(unit_prices)
np_totals = np.array(totals)
np_gross_incomes = np.array(gross_incomes)

print("Data loaded successfully")
print(f"Total Transactions: {len(np_totals)}")
print(f"Sample Product Lines: {np_product_lines[:5]}")

unique_categories = np.unique(np_product_lines)

print(f"{'Category':<25} | {'Revenue($)':<12} | {'Total Profit($)':<15} | {'Avg Profit/Sale':<15}")
print("-" * 75)

# Loop through each category & calculate metics using numpy
for category in unique_categories:
    mask = (np_product_lines == category) # This is Boolean Indexing: creating a 'mask' of True/False

    # using the mask to filter other arrays
    category_revenue = np.sum(np_totals[mask])
    category_profit = np.sum(np_gross_incomes[mask])
    avg_profit_per_sale = np.mean(np_gross_incomes[mask])

    print(f"{category:<25} | {category_revenue:>12.2f} | {category_profit:>15.2f} | {avg_profit_per_sale:>15.2f}")

# Calculate metrics outside the loop
category_revenues = [np.sum(np_totals[np_product_lines == cat]) for cat in unique_categories]
category_avg_profits = [np.mean(np_gross_incomes[np_product_lines == cat]) for cat in unique_categories]
top_category = unique_categories[np.argmax(category_revenues)]
print(f"\nSTRATEGIC INSIGHT: The top-performing category by revenue is '{top_category}'.")

# Define function outside the loop
def get_business_recommendation(unique_cats, revenues, avg_profits):
    # 1. Use NumPy's argmin to find the index of the lowest values
    idx_lowest_revenue = np.argmin(revenues)
    idx_lowest_profit = np.argmin(avg_profits)
    
    low_rev_cat = unique_cats[idx_lowest_revenue]
    low_profit_cat = unique_cats[idx_lowest_profit]
    
    print("\n" + "="*60)
    print(" EXECUTIVE SUMMARY & STRATEGIC RECOMMENDATIONS ")
    print("="*60)
    
    # Recommendation for Revenue
    print(f"1. REVENUE GROWTH OPPORTUNITY:")
    print(f"   - Observation: The '{low_rev_cat}' category is the lowest revenue generator.")
    print(f"   - Action: Conduct a market demand analysis. If inventory levels are high,")
    print(f"     consider a 'Flash Sale' or loyalty points boost for this line.\n")
    
    # Recommendation for Profitability
    print(f"2. MARGIN OPTIMIZATION:")
    print(f"   - Observation: '{low_profit_cat}' has the lowest average profit per sale.")
    print(f"   - Action: Review supplier costs for this product line. Even a 2% reduction")
    print(f"     in procurement cost could significantly impact the bottom line.\n")
    
    print("3. FULL-STACK ANALYST NOTE:")
    print("   - Data shows a constant 4.76% gross margin across all lines. To scale profit,")
    print("     recommend testing 'Dynamic Pricing' for the top-performing categories.")
    print("="*60)

# Final Execution
get_business_recommendation(unique_categories, category_revenues, category_avg_profits)