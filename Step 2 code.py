import pandas as pd

print(" Starting Dataset Merging...\n")


games = pd.read_csv(r"D:\Video Game Project\cleaned_games.csv")
sales = pd.read_csv(r"D:\Video Game Project\cleaned_sales.csv")

print("Cleaned datasets loaded successfully\n")

games.columns = games.columns.str.strip()
sales.columns = sales.columns.str.strip()



# Rename Name → Title
if 'Name' in sales.columns:
    sales.rename(columns={'Name': 'Title'}, inplace=True)



games['Title'] = games['Title'].astype(str).str.lower().str.strip()
sales['Title'] = sales['Title'].astype(str).str.lower().str.strip()



merged = pd.merge(
    games,
    sales,
    on='Title',
    how='inner'
)

print("\n Merge Completed Successfully!")



print("\n Merged Dataset Shape:", merged.shape)
print("\n Sample Data:")
print(merged.head())



merged_path = r"D:\Video Game Project\merged_data.csv"
merged.to_csv(merged_path, index=False)

print(f"\n Merged dataset saved at: {merged_path}")



print("\n STEP 2 COMPLETED SUCCESSFULLY ")