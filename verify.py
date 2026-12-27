import pandas as pd
from openpyxl import load_workbook
from pathlib import Path
def read(name):return pd.read_csv(name+'.csv')
for name in ['Hotels']:
    wb=load_workbook(name+'.xlsx',data_only=True)
    df=read(name)
    assert wb['Records'].max_row==len(df)+1
    assert abs(wb['Overview']['B5'].value-df.iloc[:,3].sum()/df.iloc[:,4].sum())<1e-7
    assert not df.isna().any().any()
    print(name,df.groupby(df.columns[1]).sum(numeric_only=True).iloc[:,:6])
b=read('Bookings').merge(read('Transactions'),on='BookingID',validate='1:1')
assert len(b)==len(read('Bookings'))==len(read('Transactions'))
k=['Month','City','Channel']
z=b.assign(Occupied=b.Status.eq('Stayed').astype(int),Booked=1).groupby(k).sum(numeric_only=True)
t=read('Hotels').set_index(k).sort_index()
for c in ['Occupied','RoomRevenue','Commission','Booked']:assert z[c].equals(t[c])
print(t.groupby(level='Channel').sum())
