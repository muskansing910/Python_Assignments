'''6.

=========================================
MOBILE APP DOWNLOAD COUNTER
===========================

Downloads received from different cities:

cities = ["Indore","Bhopal","Indore","Pune","Delhi","Pune","Indore"]

Write a program to:

* Count downloads city-wise.
* Display city with maximum downloads.

Sample Output:
{'Indore':3,'Bhopal':1,'Pune':2,'Delhi':1}
Most Downloads : Indore

---'''
cities = ["Indore","Bhopal","Indore","Pune","Delhi","Pune","Indore"]

d={}
for x in cities:
   d[x]=d.get(x,0)+1
print(d)


c=list(d.keys())[0]
max_city=c
max_download=d[c]
print(d[c])

for y in d:
  if d[y]>max_download:
    max_download=d[y]
    max_city=y

print(max_download)
print(max_city)