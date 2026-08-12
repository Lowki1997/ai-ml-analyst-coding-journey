import pandas as pd


excel_civ_1 = pd.read_excel(r"C:\Users\Brandon\OneDrive\Scripts\ACLED Raw Data\number_of_events_targeting_civilians_by_country-year_as-of-31Jul2026_0.xlsx", sheet_name=None) #creating a dictionary; need to turn this into a datafraame

df_civ_1 = pd.DataFrame(excel_civ_1, index=[2]) #error is probably here

print(df_civ_1.head()) #raising value error 'Buffer has wrong number of dimensions (expected 1, got 2)'

