import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset/raw/archive/WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Display the first five rows
print(df.head())
#column names
print(df.columns)
#number of rows and columns in data
print(df.info)
#data types
print(df.dtypes)

#checking missing values
print(df.isnull())
print(df.isnull().sum())
#checking duplicate records
print(df.duplicated)
#satistical summary
print(df.describe())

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

#DATA VISUALIZATION USING MATPLOTLIB
plt.bar(department_analysis.index,department_analysis["attrition_rate"])
plt.title("ATTRITION ANALYSIS BY DEPARTMENT")
plt.xlabel("DEPARTMENTS")
plt.ylabel("ATTRITION RATE")


plt.show()
#ATTRITION ANALYSIS BY AGE GROUP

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
print(age_analysis.round(2))
#age wise attrition repreesntation

plt.bar(age_analysis.index,age_analysis["attrition rate"])
plt.xlabel("AGE GROUPS")
plt.ylabel("ATTRITION RATE")
plt.title("AGE WISE ANALYSIS")


plt.show()

#gender-wise attrition analysis

print("\nATTRITION BY GENDER")
gender_analysis = df.groupby("Gender").agg(
    total_employees=("Attrition", "count"),
    employees_left=("Attrition", lambda x: (x == "Yes").sum())
)
gender_analysis["attrition_rate"] = (
    gender_analysis["employees_left"] /
    gender_analysis["total_employees"]
) * 100
print(gender_analysis)
plt.bar(gender_analysis.index,gender_analysis["attrition_rate"])
plt.title("GENDER WISE ATTRITION")
plt.xlabel("gender")
plt.ylabel("attrition rate")

plt.show()

#attrition due to overtime
print("\nOVERTIME ANALYSIS")
overtime__analysis = df.groupby("OverTime").agg(total_employees= ("Attrition","count"),
                                              employees_left=("Attrition",lambda x: (x=="Yes").sum())
)
       
print(overtime__analysis)
plt.hist(df["Age"],bins=10)
plt.xlabel("age")
plt.ylabel("number of employees")
plt.show()

#salary distribution boxplot

sns.boxplot(data=df,x="Department",y="MonthlyIncome")
plt.title("DEPARTMENT WISE SALARY DISTRIBUTION")
plt.show()

#department wise attrition plot

sns.barplot(data=df,x="Department",y="Attrition")
plt.title("DEPARTMENT WISE ATTRITION")
plt.show()

sns.countplot(data=df,x="Attrition")
plt.show()
#heatmaps
correlation=df.corr(numeric_only=True)
print(correlation)
print("Age and MonthlyIncome")
print(correlation.loc["Age","MonthlyIncome"])
sns.heatmap(correlation,annot=True,cmap="coolwarm",fmt=".2f")
plt.show()
