- Day 0: Created Repo, .Venv, gitignore, and requirments (to learn proper project folder formatting)

- Day 1: Learning Pandas groupby, which lets you set catagories and then get counts, averages, minimuims, maximums, etc while being able to aggregate them and then re-combine them. 
    - .agg is the way to agregrate easily
    - can do multiple fucntions at once using a list
    - split-apply-combine method
    - multi-column grouping naturally creates hierarchical indexes
    - can use lambda functions for custom outputs
    - using the built in functions makes the code run faster
    - can transfrom data in the same df to preserve order
    - can also create new df's if necessary

- Day 2: Touched up on .merge/.join functions in pandas, nothing really new
    - did learn about how inner/outer/left/right joins work
        - how='inner': Keeps only combinations present in both DataFrames
        - how='outer': Keeps all combinations, filling missing values with
        - how='left': Keeps all keys from the left DataFrame
        - how='right': Keeps all keys from the right DataFrame
    -

- Day 3: learned time-series handling
    - can change the index to be date for time range sorting 
    - can generate date time, and parse most formats
    - can drill down by time as well

- Day 4: Began to import the data
    - having issues with taking this xlsx file and extracting the sheets correctly
    - need to figure our how to build the pandas index based on the sheets
    - neeed to get excel to inspect the raw data and try to debug from there

- Day 5: Learned more about importing .XLSX files using pandas / merged the dfs
    - learned how to select which sheet to use
    - found out my xlsx didn't have sheets in the first places
    - no issues with merging
    - next time I will group the data by date and create trend graphs to analyze