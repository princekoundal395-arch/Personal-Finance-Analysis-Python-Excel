import pandas as pd

df = pd.read_csv("expenses_raw.csv")
print("STEP 1: Raw data loaded")
print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns")
print(df.head(), "\n")

print("STEP 2: Missing values per column")
print(df.isnull().sum(), "\n")


print("Duplicate rows found:", df.duplicated().sum(), "\n")

before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"STEP 3: Removed {before - after} duplicate rows. New shape: {df.shape}\n")

df['Category'] = df['Category'].str.strip().str.title()

category_fix_map = {
    "Foods": "Food",
    "Grocery": "Groceries",
    "Entertainement": "Entertainment",
    "Health Care": "Healthcare",
    "Misc": "Other",
    "Transportation": "Transport",
    "Utility": "Utilities",
}
df['Category'] = df['Category'].replace(category_fix_map)

print("STEP 4: Category column cleaned. Unique categories now:")
print(sorted(df['Category'].dropna().unique()), "\n")

df['Payment_Mode'] = df['Payment_Mode'].str.strip().str.title()
# "Upi" ko "UPI" jaisa proper acronym banate hain
df['Payment_Mode'] = df['Payment_Mode'].replace({"Upi": "UPI"})

print("STEP 5: Payment_Mode cleaned. Unique values:")
print(sorted(df['Payment_Mode'].dropna().unique()), "\n")

def clean_amount(value):
    """Ek single Amount value ko clean number mein convert karta hai."""
    if pd.isna(value):
        return None  
    
    value = str(value).strip()          
    value = value.replace("₹", "")       
    value = value.replace("Rs.", "")     
    value = value.replace(" ", "")

    value = value.replace(",", ".")
    
    try:
        num = float(value)
    except ValueError:
        return None  
    
    return abs(num)  

df['Amount'] = df['Amount'].apply(clean_amount)

print("STEP 6: Amount column cleaned. Sample values:")
print(df['Amount'].head(10), "\n")

df['Date'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=False, errors='coerce')

print("STEP 7: Date column converted. Sample values:")
print(df['Date'].head(10), "\n")
print("Rows where date could not be parsed:", df['Date'].isnull().sum(), "\n")

print("STEP 8: Missing values after cleaning:")
print(df.isnull().sum(), "\n")


df = df.dropna(subset=['Amount', 'Date'])
df['Category'] = df['Category'].fillna("Unknown")
df['Description'] = df['Description'].fillna("Not specified")
df['Payment_Mode'] = df['Payment_Mode'].fillna("Unknown")

print(f"STEP 8b: After dropping unusable rows, shape: {df.shape}\n")

df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month_name()

print("STEP 9: Added Year and Month columns\n")

df = df.sort_values('Date').reset_index(drop=True)

print("STEP 10: Final cleaned data")
print(df.dtypes)
print(df.head())

df.to_csv("expenses_cleaned.csv", index=False)
print("\nSaved cleaned file as expenses_cleaned.csv")
print(f"Final shape: {df.shape[0]} rows, {df.shape[1]} columns")
