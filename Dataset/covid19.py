import pandas as pd
from ydata_profiling import ProfileReport

df=pd.read_csv("./Dataset/covid_19_clean_complete.csv")
# print(df)

profile = ProfileReport(df, minimal=True)
profile.to_file(output_file="covid19.html")