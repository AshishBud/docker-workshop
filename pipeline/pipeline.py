import sys
import pandas as pd

if len(sys.argv) > 1:
    month = int(sys.argv[1])
else:
    month = 0
print(f'The month passed in the parameter is: {month}')

data = pd.DataFrame({'month':[9,10,11,12],'sales':[150,250,350,450]})
print(data)
monthData = data[data['month'].isin([int(month)-2,month])]
print(f'The data for the month of {month} is: {monthData}')

data.to_parquet(f'{month}.parquet')