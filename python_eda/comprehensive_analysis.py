import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

print("=" * 60)
print("COMPREHENSIVE HEALTH INSURANCE CLAIMS ANALYSIS")
print("=" * 60)

# Load the dataset
df = pd.read_csv('/Users/nova/Documents/Fall_2025/8003_BigData/enhanced_health_insurance_claims.csv')

print(f"\nDATASET OVERVIEW")
print(f"Shape: {df.shape}")
print(f"Memory Usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

# Clean column names
df.columns = df.columns.str.strip()

# Data types and basic info
print(f"\nDATA TYPES AND MISSING VALUES")
print("Column".ljust(25), "Data Type".ljust(15), "Missing".ljust(10), "Unique Values")
print("-" * 65)
for col in df.columns:
    missing = df[col].isnull().sum()
    unique = df[col].nunique()
    dtype = str(df[col].dtype)
    print(f"{col[:24]:<25} {dtype:<15} {missing:<10} {unique}")

# Convert date column
df['ClaimDate'] = pd.to_datetime(df['ClaimDate'])

print(f"\n NUMERICAL VARIABLES ANALYSIS")
numerical_cols = ['ClaimAmount', 'PatientAge', 'PatientIncome']
for col in numerical_cols:
    print(f"\n{col.upper()}:")
    print(f"  Mean: {df[col].mean():.2f}")
    print(f"  Median: {df[col].median():.2f}")
    print(f"  Std Dev: {df[col].std():.2f}")
    print(f"  Min: {df[col].min():.2f}")
    print(f"  Max: {df[col].max():.2f}")
    print(f"  Skewness: {df[col].skew():.2f}")
    
    # Outlier detection
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    outliers = df[(df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)]
    print(f"  Outliers: {len(outliers)} ({len(outliers)/len(df)*100:.1f}%)")

print(f"\nCLAIM AMOUNT DEEP DIVE")
print(f"Total Claims Value: ${df['ClaimAmount'].sum():,.2f}")
print(f"Average Daily Claims: ${df.groupby(df['ClaimDate'].dt.date)['ClaimAmount'].sum().mean():,.2f}")

# Percentile analysis
percentiles = [10, 25, 50, 75, 90, 95, 99]
print(f"\nClaim Amount Percentiles:")
for p in percentiles:
    value = df['ClaimAmount'].quantile(p/100)
    print(f"  {p}th percentile: ${value:,.2f}")

print(f"\TARGET VARIABLE (ClaimStatus) ANALYSIS")
status_counts = df['ClaimStatus'].value_counts()
status_pct = df['ClaimStatus'].value_counts(normalize=True) * 100
print("Status Distribution:")
for status in status_counts.index:
    print(f"  {status}: {status_counts[status]:,} ({status_pct[status]:.1f}%)")

# Claim amount by status
print(f"\nClaim Amount Statistics by Status:")
claim_by_status = df.groupby('ClaimStatus')['ClaimAmount'].agg([
    'count', 'mean', 'median', 'std', 'min', 'max'
]).round(2)
print(claim_by_status)

print(f"\nTEMPORAL ANALYSIS")
# Date range
print(f"Date Range: {df['ClaimDate'].min().date()} to {df['ClaimDate'].max().date()}")
print(f"Time Span: {(df['ClaimDate'].max() - df['ClaimDate'].min()).days} days")

# Monthly trends
monthly_claims = df.groupby(df['ClaimDate'].dt.to_period('M')).agg({
    'ClaimAmount': ['count', 'sum', 'mean']
}).round(2)
monthly_claims.columns = ['Count', 'Total_Amount', 'Avg_Amount']
print(f"\nMonthly Claim Trends:")
print(monthly_claims)

# Day of week analysis
df['DayOfWeek'] = df['ClaimDate'].dt.day_name()
dow_analysis = df.groupby('DayOfWeek')['ClaimAmount'].agg(['count', 'mean']).round(2)
print(f"\nClaims by Day of Week:")
print(dow_analysis)

print(f"\n👥 CATEGORICAL VARIABLES ANALYSIS")
categorical_cols = ['ProviderSpecialty', 'PatientGender', 'PatientMaritalStatus', 
                   'PatientEmploymentStatus', 'ClaimType', 'ClaimSubmissionMethod']

for col in categorical_cols:
    print(f"\n{col.upper()}:")
    value_counts = df[col].value_counts()
    print("  Distribution:")
    for val, count in value_counts.items():
        pct = (count / len(df)) * 100
        print(f"    {val}: {count} ({pct:.1f}%)")
    
    # Average claim amount by category
    avg_by_cat = df.groupby(col)['ClaimAmount'].mean().round(2)
    print("  Average Claim Amount by Category:")
    for cat, avg in avg_by_cat.items():
        print(f"    {cat}: ${avg:,.2f}")

print(f"\nCORRELATION ANALYSIS")
# Correlation between numerical variables
corr_matrix = df[numerical_cols].corr()
print("Correlation Matrix:")
print(corr_matrix.round(3))

# Age groups analysis
df['AgeGroup'] = pd.cut(df['PatientAge'], bins=[0, 18, 35, 50, 65, 100], 
                       labels=['0-18', '19-35', '36-50', '51-65', '65+'])
age_analysis = df.groupby('AgeGroup').agg({
    'ClaimAmount': ['count', 'mean', 'sum'],
    'ClaimStatus': lambda x: (x == 'Approved').mean() * 100
}).round(2)
print(f"\nAge Group Analysis:")
print(age_analysis)

# Income brackets analysis
df['IncomeGroup'] = pd.cut(df['PatientIncome'], bins=5, labels=['Low', 'Low-Med', 'Medium', 'Med-High', 'High'])
income_analysis = df.groupby('IncomeGroup').agg({
    'ClaimAmount': ['count', 'mean'],
    'ClaimStatus': lambda x: (x == 'Approved').mean() * 100
}).round(2)
print(f"\nIncome Group Analysis:")
print(income_analysis)

print(f"\n KEY INSIGHTS & PATTERNS")
print("=" * 40)

# High-value claims analysis
high_value_threshold = df['ClaimAmount'].quantile(0.9)
high_value_claims = df[df['ClaimAmount'] >= high_value_threshold]
print(f"1. HIGH-VALUE CLAIMS (Top 10%, >${high_value_threshold:.0f}):")
print(f"   - Count: {len(high_value_claims)} claims")
print(f"   - Approval rate: {(high_value_claims['ClaimStatus'] == 'Approved').mean()*100:.1f}%")
print(f"   - Most common specialty: {high_value_claims['ProviderSpecialty'].mode()[0]}")

# Approval rates by key factors
print(f"\n2. APPROVAL RATES BY KEY FACTORS:")
factors = ['ProviderSpecialty', 'ClaimType', 'ClaimSubmissionMethod', 'PatientEmploymentStatus']
for factor in factors:
    approval_rates = df.groupby(factor)['ClaimStatus'].apply(lambda x: (x == 'Approved').mean() * 100).round(1)
    best = approval_rates.idxmax()
    worst = approval_rates.idxmin()
    print(f"   {factor}:")
    print(f"     Highest: {best} ({approval_rates[best]:.1f}%)")
    print(f"     Lowest: {worst} ({approval_rates[worst]:.1f}%)")

# Quick statistical tests
print(f"\n3. STATISTICAL OBSERVATIONS:")
# Compare claim amounts by status
approved_amounts = df[df['ClaimStatus'] == 'Approved']['ClaimAmount']
denied_amounts = df[df['ClaimStatus'] == 'Denied']['ClaimAmount']
print(f"   Average Approved Claims: ${approved_amounts.mean():.2f}")
print(f"   Average Denied Claims: ${denied_amounts.mean():.2f}")
print(f"   Difference: ${approved_amounts.mean() - denied_amounts.mean():.2f}")

# Weekend vs weekday patterns
df['IsWeekend'] = df['ClaimDate'].dt.dayofweek >= 5
weekend_claims = df[df['IsWeekend']]['ClaimAmount'].mean()
weekday_claims = df[~df['IsWeekend']]['ClaimAmount'].mean()
print(f"   Weekend avg claim: ${weekend_claims:.2f}")
print(f"   Weekday avg claim: ${weekday_claims:.2f}")

print(f"\nANALYSIS COMPLETE!")
print("=" * 60)