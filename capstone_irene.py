# ==========================================
# ISM 2411 CAPSTONE PROJECT
# Finance Loan Dataset
# ==========================================

# 1. LOAD

import pandas as pd
import matplotlib.pyplot as plt

# Load the original finance dataset
df = pd.read_csv("data/capstone_finance.csv")

# Display the first five rows
print("ORIGINAL DATASET")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION")
df.info()

# ==========================================
# 2. CLEAN
# ==========================================

# Standardize column names
df.columns = (
    df.columns
    .str.lower()
    .str.replace(" ", "_")
)

# Display updated column names
print("\nCLEANED COLUMN NAMES")
print(df.columns.tolist())

# Check missing values in each column
print("\nMISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

# Inspect application date values
print("\nAPPLICATION DATE EXAMPLES")
print(df["application_date"].dropna().head(20).to_list())

# Count the different date values
print("\nMOST COMMON APPLICATION DATES")
print(df["application_date"].value_counts().head(15))

# Check how many unique date entries exist
print("\nNUMBER OF UNIQUE DATE VALUES")
print(df["application_date"].nunique())
# Identify dates that cannot be converted
date_check = pd.to_datetime(
    df["application_date"],
    errors="coerce"
)

print("\nINVALID OR MISSING DATES")
print(date_check.isnull().sum())

# Convert application dates into datetime format
df["application_date"] = pd.to_datetime(
    df["application_date"],
    errors="coerce",
    format="mixed"
)

# Count missing or invalid dates after conversion
print("\nMISSING DATES AFTER CONVERSION")
print(df["application_date"].isnull().sum())

# Remove dollar signs and commas from loan amounts
df["loan_amount"] = (
    df["loan_amount"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

# Convert loan amounts to numeric values
df["loan_amount"] = pd.to_numeric(
    df["loan_amount"],
    errors="coerce"
)

# Display loan amount information
print("\nLOAN AMOUNT AFTER CONVERSION")
print(df["loan_amount"].describe())

# Remove dollar signs and commas from profit
df["profit"] = (
    df["profit"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

# Convert profit to numeric values
df["profit"] = pd.to_numeric(
    df["profit"],
    errors="coerce"
)

# Display profit information
print("\nPROFIT AFTER CONVERSION")
print(df["profit"].describe())

# Check for duplicate rows
print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

# Check for duplicate loan IDs
print("\nDUPLICATE LOAN IDs")
print(df["loan_id"].duplicated().sum())

# Display duplicate loan records
print("\nDUPLICATE LOAN RECORDS")
duplicates = df[
    df["loan_id"].duplicated(keep=False)
].sort_values("loan_id")

print(duplicates)

# Remove exact duplicate rows
df = df.drop_duplicates()

# Check duplicate rows after removal
print("\nDUPLICATES AFTER CLEANING")
print(df.duplicated().sum())

# Check duplicate loan IDs after removal
print("\nDUPLICATE LOAN IDs AFTER CLEANING")
print(df["loan_id"].duplicated().sum())

# Display the updated number of rows
print("\nDATASET SIZE AFTER REMOVING DUPLICATES")
print(df.shape)

# Inspect industry categories
print("\nINDUSTRY CATEGORIES")
print(df["industry"].value_counts(dropna=False))

# Inspect region categories
print("\nREGION CATEGORIES")
print(df["region"].value_counts(dropna=False))

# Inspect loan status categories
print("\nLOAN STATUS CATEGORIES")
print(df["loan_status"].value_counts(dropna=False))

# Standardize industry names
df["industry"] = df["industry"].str.strip().str.title()

# Correct industry spelling inconsistencies
df["industry"] = df["industry"].replace({
    "Resturants": "Restaurants",
    "Constrction": "Construction"
})

# Display industry categories after cleaning
print("\nINDUSTRY CATEGORIES AFTER CLEANING")
print(df["industry"].value_counts())

# Inspect credit score statistics
print("\nCREDIT SCORE SUMMARY")
print(df["credit_score"].describe())

# Inspect employee count statistics
print("\nEMPLOYEE COUNT SUMMARY")
print(df["employees"].describe())

# Check unusual employee counts
print("\nEMPLOYEE COUNTS OF ZERO")
print((df["employees"] == 0).sum())

print("\nEMPLOYEE COUNTS OF 9999")
print((df["employees"] == 9999).sum())

# Display records with unusual employee counts
print("\nRECORDS WITH ZERO EMPLOYEES")
print(df[df["employees"] == 0])

print("\nRECORDS WITH 9999 EMPLOYEES")
print(df[df["employees"] == 9999])

# Inspect interest rate values
print("\nINTEREST RATE SUMMARY")
print(df["interest_rate"].describe())

# Inspect loan term values
print("\nLOAN TERM SUMMARY")
print(df["term_months"].describe())

# Display unique loan terms
print("\nUNIQUE LOAN TERMS")
print(sorted(df["term_months"].unique()))

# Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# 4. DESCRIPTIVE SUMMARY

# Display summary statistics for numeric columns
print("\nNUMERIC COLUMN SUMMARY")
print(df.describe())

# Display data types after cleaning
print("\nDATA TYPES AFTER CLEANING")
print(df.dtypes)

# ==========================================
# 3. DERIVED COLUMNS
# ==========================================

# Create a column identifying loans not paid off
df["not_paid_off"] = df["loan_status"].isin(
    ["Default", "Late"]
)
# Count loans that were not paid off
not_paid_off_count = df["not_paid_off"].sum()

print("\nBUSINESS QUESTION 1")
print("Loans not paid off:", not_paid_off_count)

# Calculate percentage of loans not paid off
not_paid_off_percentage = (
    not_paid_off_count / len(df)
) * 100

print(
    f"Percentage of loans not paid off: "
    f"{not_paid_off_percentage:.2f}%"
)

# Create a bar chart for Business Question 1
paid_off_count = len(df) - not_paid_off_count

plt.figure(figsize=(8, 5))

plt.bar(
    ["Paid Off", "Not Paid Off"],
    [paid_off_count, not_paid_off_count]
)

plt.title("Loans Paid Off vs. Not Paid Off")
plt.xlabel("Loan Status")
plt.ylabel("Number of Loans")

plt.tight_layout()

# Save chart
plt.savefig("charts/business_question_1.png")

plt.show()
plt.close()

# ==========================================
# 6. BUSINESS QUESTION 2
# ==========================================

# Calculate total loan profit
total_profit = df["profit"].sum()

print("\nBUSINESS QUESTION 2")
print(f"Total loan profit: ${total_profit:,.2f}")

# Create a bar chart for Business Question 2
plt.figure(figsize=(8, 5))

plt.bar(
    ["Total Loan Profit"],
    [total_profit]
)

plt.title("Total Profit Across All Loans")
plt.xlabel("Category")
plt.ylabel("Profit ($)")

plt.tight_layout()

# Save chart
plt.savefig("charts/business_question_2.png")

plt.show()
plt.close()

# ==========================================
# 7. BUSINESS QUESTION 3
# ==========================================

# Count loans in each industry
industry_counts = df["industry"].value_counts()

print("\nBUSINESS QUESTION 3")
print("Number of loans by industry:")
print(industry_counts)

# Create a bar chart
plt.figure(figsize=(10, 6))
plt.bar(industry_counts.index, industry_counts.values)

plt.title("Number of Loans by Industry")
plt.xlabel("Industry")
plt.ylabel("Number of Loans")
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig("charts/business_question_3.png")

plt.show()
plt.close()

# ==========================================
# 8. SAVE CLEAN DATA
# ==========================================

# Save the cleaned dataset as a CSV file
df.to_csv("data/cleaned_finance.csv", index=False)

print("\nCLEANED DATASET SAVED")

python3 -c "import pandas as pd; import matplotlib.pyplot as plt; df=pd.read_csv('data/cleaned_finance.csv'); counts=df['industry'].value_counts(); plt.figure(figsize=(10,6)); counts.plot(kind='bar'); plt.title('Number of Loans by Industry'); plt.xlabel('Industry'); plt.ylabel('Number of Loans'); plt.xticks(rotation=45); plt.tight_layout(); plt.savefig('charts/business_question_3.png', dpi=150); plt.close()"
