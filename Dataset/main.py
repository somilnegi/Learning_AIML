import pandas as pd
from ydata_profiling import ProfileReport

df = pd.read_csv('./Dataset/housing.csv')
print(df)