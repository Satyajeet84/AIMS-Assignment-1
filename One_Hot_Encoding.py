import pandas as pd

# Nominal student dataset
student_data = {'student_name': ['Ram','Shyam','Seeta','Geeta','Varun','Arjun'],
                'Gender': ['Male','Female','Male','Female','Male','Female'],
                'Stream': ['Science','Commerce','Arts','Science','Commerce','Arts'],
                'School_Type': ['Private','Government','Private','Government','Private','Government'],
                'Club': ['Drama','Sports','Music','Drama','Music','Sports']}

df = pd.DataFrame(student_data)

encoded_dataframe = df.copy()

encoded_dataframe['Gender_Male'] = df['Gender'].map({'Male':1,'Female':0})
encoded_dataframe['Gender_Female'] = df['Gender'].map({'Male':0,'Female':1})

encoded_dataframe['Stream_Science'] = df['Stream'].map({'Science':1,'Commerce':0,'Arts':0})
encoded_dataframe['Stream_Commerce'] = df['Stream'].map({'Science':0,'Commerce':1,'Arts':0})
encoded_dataframe['Stream_Arts'] = df['Stream'].map({'Science':0,'Commerce':0,'Arts':1})

encoded_dataframe['School_Private'] = df['School_Type'].map({'Private':1,'Government':0})
encoded_dataframe['School_Government'] = df['School_Type'].map({'Private':0,'Government':1})

encoded_dataframe['Club_Drama'] = df['Club'].map({'Drama':1,'Music':0,'Sports':0})
encoded_dataframe['Club_Music'] = df['Club'].map({'Drama':0,'Music':1,'Sports':0})
encoded_dataframe['Club_Sports'] = df['Club'].map({'Drama':0,'Music':0,'Sports':1})

print("Before Encoding")
print(df)
print("After One Hot Encoding")
print(encoded_dataframe)