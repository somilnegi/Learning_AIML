import pandas as pd
from ydata_profiling import ProfileReport

df = pd.read_csv('./Dataset/housing.csv')
# print(df)

# Generate a report
profile = ProfileReport(df)
profile.to_file(output_file="housing.html")