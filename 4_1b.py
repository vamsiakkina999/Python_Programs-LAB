import pandas as pd

# Create a pandas Series
series = pd.Series([10, 20, 30, 40, 50])

# Convert Series to Python list
list_data = series.tolist()

print("Series as Python List:", list_data)
print("Type of list_data:", type(list_data))

