import pandas as p
df=p.read_csv("Job_dataset.csv")
#for freshers - locaton - mumbai
"""print(df[(df["Experience"]=='0 year(s)') &
         (df["Locations"]  =='Mumbai')
         ])"""
#general salary given to youngsters
#string.split(start, end)
minsalary=[]
maxsalary=[]
for i in range(8950):
  min=df["Salary"].iloc[i]
  start=min.find('₹')
  mid=min.find('-')
  end=min.find('/')
  minsalary.append(min[start+2:mid-1])
  maxsalary.append(min[mid+2:end-1])
df["minsalary"]=minsalary
df["maxsalary"]=maxsalary
print(df.columns)
avg=[]
for i in range(8950):
  print(int(df["maxsalary"].iloc[i].replace(',','')))
  print(int(df["minsalary"].iloc[i].replace(',','')))
  avg.append(int(df["maxsalary"].iloc[i].replace(',',''))+int(df["minsalary"].iloc[i].replace(',','')))
print(avg)
