import pandas as pd

#import the dat data

df_civ_events = pd.DataFrame(pd.read_excel(r"cur_data\number_of_events_targeting_civilians_by_country-year_as-of-31Jul2026_0.xlsx")) #Issue was that the file only has 1 "sheet" and didnt need

df_civ_fatalities = pd.DataFrame(pd.read_excel(r"cur_data\number_of_reported_civilian_fatalities_by_country-year_as-of-31Jul2026_0.xlsx")) #removed personnel file paths




# print(df_civ_events.head()) #test data
# print(df_civ_fatalities.head()) 

merged_df = pd.merge(df_civ_events, df_civ_fatalities, how='outer', on=['COUNTRY', 'YEAR'], suffixes=('_events', '_fatalities')) #outer to maintain all data (just in case)

print(merged_df.head()) #will create time scales with this data to analyze