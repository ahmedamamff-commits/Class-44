import pandas as pd

print("="*60)
print("   STUDENT REPORT CARD ANALYZER")
print("="*60)

#DATASET
#27 students, 5 subjects each, realistic school grades and marks
data = {
    "Name": [
        "Shriyan", "Ahmed",
        "Ishan",
        "Logan",
        "Jakob",
        "Sophia",
        "Abigail",
        "Edward",
        "Colt",
        "Sean",
        "Liam",
        "Nayeli",
        "Inessa",
        "Willa",
        "Kylie",
        "Lauren",
        "Sebastian",
        "Andrew",
        "Kristoff",
        "Trinity",
        "Leo",
        "Maya",
        "Samuel",
        "Skylar",
        "Julie",
        "Arihant",
        "Arham"
    ],
    "Math": [87, 100, 24, 0, 5, 10, 15, 14, 92, 85, 76, 88, 90, 67, 73, 81, 95, 89, 77, 84, 91, 69, 72, 86, 94, 78, 80],
    "English": [78, 85, 67, 90, 56, 72, 88, 95, 80, 84, 91, 76, 89, 92, 81, 77, 85, 79, 83, 87, 90, 74, 82, 86, 93, 75, 88],
    "Science": [92, 88, 76, 85, 79, 91, 84, 77, 90, 86, 83, 89, 95, 81, 87, 93, 78, 82, 80, 94, 96, 75, 85, 88, 91, 79, 84],
    "History": [85, 90, 78, 82, 88, 76, 91, 84, 79, 87, 92, 81, 89, 95, 83, 77, 86, 80, 93, 88, 91, 75, 84, 90, 87, 82, 89],
    "CS": [80, 85, 90, 78, 92, 84, 76, 88, 91, 79, 87, 83, 95, 81, 89, 77, 86, 82, 94, 88, 91, 75, 84, 90, 87, 82, 89]
}

df = pd.DataFrame(data)

#STEP 1: CALCULATED COLUMNS
print("\nSTEP 1: Computing totals and averages...")
df["Total"] = df[["Math", "English", "Science", "History", "CS"]].sum(axis=1)
df["Average"] = df["Total"] / 5

#STEP 2: GRADE COLUMN
def assign_grade(avg):
    if avg >= 90: return "A+"
    elif avg >= 80: return "A"
    elif avg >= 70: return "B"
    elif avg >= 60: return "C"
    elif avg >= 50: return "D"
    else: return "F"

df["Grade"] = df["Average"].apply(assign_grade)

#STEP 3: PASS/FAIL
#A student passes if they score at least a 40 in all subjects
subjects = ["Math", "English", "Science", "History", "CS"]
df["Passed All"] = df[subjects].min(axis=1) >= 40
df["Status"] = df["Passed All"].map({True: "PASS", False: "FAIL"})

#FULL REPORT
print("\nFULL CLASS REPORT")
print("-"*60)
display_cols = ["Name", "Math", "English", "Science", "History", "CS", "Total", "Average", "Grade", "Status"]
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 10)
print(df[display_cols].to_string(index=False))

#STEP 4: FILTER PASSED STUDENTS ONLY
passed_df = df[df["Passed All"] == True].copy()
print(f"\n STUDENTS WHO PASSED ALL SUBJECTS(NOT INCLUDING ARHAM): {len(passed_df)} / {len(df)}")

#STEP 5: SORT BY AVERAGE
top5 = passed_df.sort_values("Average", ascending=False).head(5)
print("\nTOP STUDENTS (by Average)")
print("-" * 45)
print(top5[["Name", "Average", "Grade", "Status"]].to_string(index=False))

