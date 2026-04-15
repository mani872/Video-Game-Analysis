# ==========================================
# VIDEO GAME PROJECT - STEP 1 (FULL CODE)
# DATA LOADING + CLEANING + SAVING
# ==========================================

import pandas as pd

print("🚀 Starting Data Cleaning Process...\n")

# ------------------------------------------
# 1. LOAD DATASETS
# ------------------------------------------

games_path = r"D:\Video Game Project\games.csv"
sales_path = r"D:\Video Game Project\vgsales.csv"

try:
    games = pd.read_csv(games_path)
    sales = pd.read_csv(sales_path)
    print("✅ Datasets Loaded Successfully\n")
except Exception as e:
    print("❌ Error loading files:", e)
    exit()

# ------------------------------------------
# 2. BASIC INFO
# ------------------------------------------

print("🔍 Games Dataset Info:")
print(games.info())

print("\n🔍 Sales Dataset Info:")
print(sales.info())

print("\n🔍 Missing Values (Games):")
print(games.isnull().sum())

print("\n🔍 Missing Values (Sales):")
print(sales.isnull().sum())

# ------------------------------------------
# 3. CLEAN GAMES DATA
# ------------------------------------------

print("\n🧹 Cleaning Games Dataset...")

# Remove duplicates
games.drop_duplicates(inplace=True)

# Clean column names
games.columns = games.columns.str.strip()

# Convert and clean numeric columns
if 'Rating' in games.columns:
    games['Rating'] = pd.to_numeric(games['Rating'], errors='coerce')
    games['Rating'].fillna(games['Rating'].mean(), inplace=True)

if 'Wishlist' in games.columns:
    games['Wishlist'] = pd.to_numeric(games['Wishlist'], errors='coerce')
    games['Wishlist'].fillna(0, inplace=True)

if 'Plays' in games.columns:
    games['Plays'] = pd.to_numeric(games['Plays'], errors='coerce')
    games['Plays'].fillna(0, inplace=True)

if 'Backlogs' in games.columns:
    games['Backlogs'] = pd.to_numeric(games['Backlogs'], errors='coerce')
    games['Backlogs'].fillna(0, inplace=True)

# Standardize text columns
if 'Title' in games.columns:
    games['Title'] = games['Title'].astype(str).str.lower().str.strip()

if 'Platform' in games.columns:
    games['Platform'] = games['Platform'].astype(str).str.lower().str.strip()

# ------------------------------------------
# 4. CLEAN SALES DATA
# ------------------------------------------

print("\n🧹 Cleaning Sales Dataset...")

# Remove duplicates
sales.drop_duplicates(inplace=True)

# Clean column names
sales.columns = sales.columns.str.strip()

# Handle missing values properly

# Numeric columns → fill with 0
num_cols = sales.select_dtypes(include=['float64', 'int64']).columns
sales[num_cols] = sales[num_cols].fillna(0)

# String columns → fill with 'unknown'
str_cols = sales.select_dtypes(include=['object']).columns
sales[str_cols] = sales[str_cols].fillna('unknown')

# Standardize text columns
if 'Name' in sales.columns:
    sales['Name'] = sales['Name'].astype(str).str.lower().str.strip()

if 'Platform' in sales.columns:
    sales['Platform'] = sales['Platform'].astype(str).str.lower().str.strip()

# ------------------------------------------
# 5. SAVE CLEANED DATA
# ------------------------------------------

print("\n💾 Saving Cleaned Files...")

cleaned_games_path = r"D:\Video Game Project\cleaned_games.csv"
cleaned_sales_path = r"D:\Video Game Project\cleaned_sales.csv"

games.to_csv(cleaned_games_path, index=False)
sales.to_csv(cleaned_sales_path, index=False)

print("✅ Files Saved Successfully!")
print(f"📁 {cleaned_games_path}")
print(f"📁 {cleaned_sales_path}")

# ------------------------------------------
# 6. FINAL CHECK
# ------------------------------------------

print("\n📊 Final Dataset Shapes:")
print("Games:", games.shape)
print("Sales:", sales.shape)

print("\n🎯 STEP 1 COMPLETED SUCCESSFULLY 🚀")