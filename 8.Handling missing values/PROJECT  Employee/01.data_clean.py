import pandas as pd 
import numpy as np

#Loading the data set
df = pd.read_csv('C:\\journey\\Numpy For Data science\\8.Handling missing values\\PROJECT  Employee\\employees.csv')
print(df.head())
#checking for misssing values
print("Missing Values")
print(df.isnull().sum())
df['First Name'].fillna('Ram' , inplace = True)
print(df)
print(df.isnull().sum())
df.drop_duplicates(inplace=True)
print(df)
