import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

# ==========================================
# 1. GENERATE SAMPLE DATA (For demonstration)
# ==========================================
csv_filename = 'sample_business_data.csv'

# Creating a mock dataset of monthly business metrics
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    'Sales_Revenue': [1500, 1700, 1600, 1900, 2100, 2400, 2300, 2500, 2200, 2600, 3000, 3200],
    'Advertising_Spend': [200, 250, 220, 300, 350, 400, 380, 420, 350, 450, 500, 600],
    'Customer_Satisfaction': [7.5, 7.8, 7.6, 8.0, 8.2, 8.5, 8.4, 8.6, 8.1, 8.7, 9.0, 9.2]
}

# Save to CSV
pd.DataFrame(data).to_csv(csv_filename, index=False)
print(f"--- Created '{csv_filename}' ---")

# ==========================================
# 2. LOAD AND ANALYZE THE DATA
# ==========================================
# Load the CSV file into a Pandas DataFrame
df = pd.read_csv(csv_filename)

# Basic Data Analysis
print("\n--- Basic Data Overview ---")
print(df.head())

print("\n--- Summary Statistics ---")
print(df.describe())

# Calculate specific averages
avg_sales = df['Sales_Revenue'].mean()
avg_ad_spend = df['Advertising_Spend'].mean()

print("\n--- Specific Analysis ---")
print(f"Average Monthly Sales Revenue: ${avg_sales:.2f}")
print(f"Average Monthly Ad Spend: ${avg_ad_spend:.2f}")

# ==========================================
# 3. VISUALIZATIONS WITH MATPLOTLIB
# ==========================================
# Set up a figure with 3 subplots (1 row, 3 columns)
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# --- Visualization 1: Bar Chart (Sales per Month) ---
axes[0].bar(df['Month'], df['Sales_Revenue'], color='skyblue', edgecolor='black')
axes[0].set_title('Monthly Sales Revenue')
axes[0].set_xlabel('Month')
axes[0].set_ylabel('Revenue ($)')
axes[0].tick_params(axis='x', rotation=45)

# --- Visualization 2: Scatter Plot (Ad Spend vs Sales) ---
axes[1].scatter(df['Advertising_Spend'], df['Sales_Revenue'], color='darkorange', s=100, alpha=0.7)
axes[1].set_title('Advertising Spend vs. Sales Revenue')
axes[1].set_xlabel('Advertising Spend ($)')
axes[1].set_ylabel('Sales Revenue ($)')
axes[1].grid(True, linestyle='--', alpha=0.6)

# --- Visualization 3: Heatmap (Correlation Matrix) ---
# Select only numeric columns for correlation
numeric_df = df.select_dtypes(include=[np.number])
corr_matrix = numeric_df.corr()

# Create the heatmap using pure Matplotlib
cax = axes[2].matshow(corr_matrix, cmap='coolwarm', vmin=-1, vmax=1)
fig.colorbar(cax, ax=axes[2], fraction=0.046, pad=0.04)

# Formatting the heatmap axes
axes[2].set_xticks(range(len(corr_matrix.columns)))
axes[2].set_yticks(range(len(corr_matrix.columns)))
axes[2].set_xticklabels(corr_matrix.columns, rotation=45, ha='left')
axes[2].set_yticklabels(corr_matrix.columns)
axes[2].set_title('Correlation Heatmap', pad=20)

# Annotate the heatmap with correlation values
for (i, j), val in np.ndenumerate(corr_matrix):
    axes[2].text(j, i, f'{val:.2f}', ha='center', va='center', color='white' if abs(val) > 0.5 else 'black')

# Adjust layout and display all plots
plt.tight_layout()
plt.show()

# Clean up the generated file (optional)
# os.remove(csv_filename)