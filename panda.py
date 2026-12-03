import pandas as pd
# s = pd.Series([1,2,3,4,5])
# print(s)
# d = {"a":1.,"o":2.}
# DATA = pd.Series(d)
# print(DATA)
# a = pd.Series(5,index=[0,1,2,3,4,5])
# print(a)
population_dict={"Shimla": 169578,"Dharamshala": 53543 ,"Solan": 47418,"Mandi": 41348,"Palampur": 40385,"Baddi": 29911,"Paonta Sahib": 25183}
area_dict={"Shimla":32.30,"Dharamshala":27.60,"Mandi":28.66,"Palampur":31.58,"Solan":11.62,"Baddi":18.54,"Paonta Sahib":6.18}
urban_dict={"Shimla":"Municipal Corporation","Palampur":"Municipal Corporation","Solan":"Municipal Corporation","Baddi":"Municipal Corporation","Dharamshala":"Municipal Corporation","Paonta Sahib":"Municipal Council"}
Population = pd.Series(population_dict)
Area = pd.Series(area_dict)
UrbanAreaStatus = pd.Series(urban_dict)
state = pd.DataFrame({"Population(In Thousands)":Population,"Area(in SqKm)":Area,"Urban Area Status":UrbanAreaStatus})
Population
Area
UrbanAreaStatus
print(state)