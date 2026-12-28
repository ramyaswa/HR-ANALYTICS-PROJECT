import pandas as pd

# Load dataset
df = pd.read_csv("dataset/raw/archive/WA_Fn-UseC_-HR-Employee-Attrition.csv")




#employee attrition rate
#formula:rate=employees who left/total employee*100
attrition_count=df["Attrition"].value_counts()["Yes"]
total_employee=len(df)
attrition_rate=(attrition_count / total_employee)*100
print("total employees:",total_employee)
print("employees who left:",attrition_count)
print("attrition_rate:",round(attrition_rate,2),"%")

#ATTRITION ANALYSIS BY DEPARTMENT



department_analysis = df.groupby("Department").agg(
    total_employees=("Attrition", "count"),
    employees_left=("Attrition", lambda x: (x == "Yes").sum())
)

# Calculate attrition rate
department_analysis["attrition_rate"] = (
    department_analysis["employees_left"] /
    department_analysis["total_employees"]
) * 100

# Display results
print("\n--- Attrition by Department ---")
print(department_analysis.round(2))
# Create Age Groups

bins = [17, 25, 35, 45, 60]

labels = ["18-25", "26-35", "36-45", "46-60"]

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=bins,
    labels=labels
)

# Age Group-wise Attrition Analysis

age_analysis=df.groupby("AgeGroup",observed=True)["Attrition"].value_counts().unstack(fill_value=0)
age_analysis["total employees"]=age_analysis["Yes"]+age_analysis["No"]
age_analysis["attrition rate"]=(age_analysis["Yes"]/age_analysis["No"])*100
print("\nATTRITION BY AGE GROUP:")
print(age_analysis.round(2))#gender-wise attrition analysis

print("\nATTRITION BY GENDER")
gender_analysis = df.groupby("Gender").agg(
    total_employees=("Attrition", "count"),
    employees_left=("Attrition", lambda x: (x == "Yes").sum())
)
gender_analysis["attrition_rate"] = (
    gender_analysis["employees_left"] /
    gender_analysis["total_employees"]
) * 100
print(gender_analysis)#attrition due to overtime
print("\nOVERTIME ANALYSIS")
overtime__analysis = df.groupby("OverTime").agg(total_employees= ("Attrition","count"),
                                              employees_left=("Attrition",lambda x: (x=="Yes").sum())
)
       
print(overtime__analysis)

