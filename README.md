# Claims Processing Big Data Analytics
(Hive | Hadoop MapReduce | PySpark)

This project analyzes an enhanced health insurance claims dataset to identify
approval patterns, financial exposure, and operational inefficiencies using
Big Data technologies.

## Dataset
- Enhanced Health Insurance Claims Dataset (Kaggle)
- link : https://www.kaggle.com/datasets/leandrenash/enhanced-health-insurance-claims-dataset
- ~4,500 claim records

## Tech Stack
- Python (EDA & hypothesis generation)
- Hive SQL
- Hadoop Streaming MapReduce (Python)
- PySpark SQL
- Tableau

## Analysis Approach
- Performed exploratory data analysis and insight generation using Python
- Selected key insights based on statistical relevance and business impact
- Validated and reproduced findings using distributed Big Data tools
  (Hive, MapReduce, and PySpark)


## Key Insights

### 1. Provider Performance Gap (PySpark)
**Finding:**  
Provider Specialty is the strongest determinant of claim outcomes. A **5.1% approval rate gap** exists between the top-performing specialty (**Orthopedics – 36.4%**) and the lowest (**Pediatrics – 31.3%**). Pediatrics is also the **largest operational bottleneck**, holding the highest value of pending claims at **$1.74 million**.

**Why it matters:**  
Performance varies significantly by provider type, indicating that operational processes and review efficiency differ across specialties.

---

### 2. Patient Segmentation & Key Predictors (Hive)
**Finding:**  
Not all patient demographics influence claim outcomes. Variables such as **Gender, Marital Status, and Income** show less than **2% variance** and are not predictive. The most influential factors are:

- **Employment Status:**  
  - Unemployed: **36.3% approval (highest)**  
  - Student & Retired: **32.6% (lowest)**  

- **Age Group:**  
  - 19–35: **36.8% approval (highest)**  
  - 65+: **31.7% (lowest)**  

**Why it matters:**  
Only a subset of demographic features meaningfully impacts approval rates, helping focus future risk models on relevant predictors.

---

### 3. Targeted Financial Risk in High-Value Claims (Hive)
**Finding:**  
The top **5% of high-value claims** (greater than **$9,510.27**) face a **36% denial rate**, which is higher than average.

**Why it matters:**  
High-value claims are treated more conservatively and carry greater financial risk, making them more likely to be denied.

---

### 4. Critical Financial Liability from Pending Claims (MapReduce)
**Finding:**  
A total of **1,466 claims (32.6%)** remain pending, representing **$7.21 million (32.0%)** in financial exposure. This backlog is **more than double** the industry benchmark of **15%**.

**Why it matters:**  
The pending backlog presents a major financial and operational risk, tying up a large portion of claim value and delaying reimbursements.

---

### 5. Operational & Temporal Inefficiency (PySpark + Python)
**Finding:**  
Claim outcomes vary significantly based on **submission method** and **processing time**:

- Phone submissions: **34.6% approval**  
- Online submissions: **32.9% approval**  
- Tuesday approvals: **36.1%**  
- Wednesday approvals: **32.0%**  
- Q2 approvals: **32.1%**  
- Q1 approvals: **34.6%**

**Why it matters:**  
The claim process shows inconsistencies based on timing and submission method, suggesting the need for standardized operational workflows.

---


## Visualizations
Instead of a single consolidated dashboard, separate Tableau visualizations were created for **each of the five key insights** in the `tableau/` folder.
Each visualization focuses on a specific analytical theme to clearly communicate the findings.

## Report
Full project report:
`report/health_insurance_claims_analysis_using_bigdata_tools.pdf`

## Team Project & My Contribution
This was a group project.

**My role:**
- Lead: Hive SQL analysis (segmentation & percentile-based risk tiers)
- Data analysis and insight generation
- Contribution to final report writing and interpretation
