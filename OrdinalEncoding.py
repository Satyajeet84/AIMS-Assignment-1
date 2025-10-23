import pandas as pd
import numpy as np

student_data = {'student_name': ['Ram','Shyam','Seeta','Geeta','Varun','Arjun'],
                'class':[6,7,8,9,10,7],
                'study_hours': ['Low','High','Medium','Medium','Low','High'],
                'participation_in_class':['Medium','High','Low','High','Medium','High'],
                'internet_access':['Yes','Yes','No','Yes','No','Yes'],
                'overall_grade':['C','A','B','B','D','A']
                }

df = pd.DataFrame(student_data)

study_conditions = [df['study_hours'] == 'Low',df['study_hours'] == 'Medium',df['study_hours'] == 'High']
study_value = [1, 2, 3]

internet_conditions = [df['internet_access'] == 'Yes', df['internet_access'] == 'No']
internet_value = [1,0]

participation_conditions = [df['participation_in_class'] == 'Low',df['participation_in_class'] == 'Medium',df['participation_in_class'] == 'High']
participation_value = [1, 2, 3]

grade = [df['overall_grade'] == 'D',df['overall_grade'] == 'C',df['overall_grade'] == 'B',df['overall_grade'] == 'A']
grade_value = [1, 2, 3, 4]

encoded_dataframe = df.copy()

encoded_dataframe['class'] = df['class'] - 5
encoded_dataframe['study_hours'] = np.select(study_conditions, study_value)
encoded_dataframe['internet_access'] = np.select(internet_conditions, internet_value)
encoded_dataframe['participation_in_class'] = np.select(participation_conditions, participation_value)
encoded_dataframe['overall_grade'] = np.select(grade, grade_value)


print("Before Encoding")
print(df)
print("After Ordinal Encoding")
print(encoded_dataframe)