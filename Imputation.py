import pandas as pd
import numpy as np

student_data = {'student_name': ['Ram','Shyam','Seeta','Geeta','Varun','Arjun'],
                'age':[12, 13, 14, np.nan, 15, 13],
                'study_hours_per_day':[5, 10, np.nan, 8, 6, np.nan],
                'participation_in_class':['Medium','High','Low','High','Medium','High'],
                'internet_access':['Yes','Yes','No','Yes','No',np.nan],
                'overall_grade':['C','A','B','B','D','A']}

df = pd.DataFrame(student_data)

#Imputation 1
# Filling missing age with median value
new_df = df.copy()
new_df['age'].fillna(df['age'].median(), inplace=True)

# Filling missing study houra with mean value
new_df['study_hours_per_day'].fillna(df['study_hours_per_day'].mean(), inplace=True)

# Filling missing internet access data with most repeated data
new_df['internet_access'].fillna(df['internet_access'].mode()[0], inplace=True)

print("Imputation 1")
print("Before Imputation")
print(df)
print("After Imputation")
print(new_df)

