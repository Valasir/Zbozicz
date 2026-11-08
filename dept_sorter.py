import json
import pandas as pd

with open("./data_dluhy.json", "r") as file:
    reader = json.load(file)


dict = reader["shops"]

nodept_id = []
print(dict)
for i in dict:
    if i["properties"]["ma_dluh"] == True:
        nodept_id.append(i["id"])

print(nodept_id)

#separeting dept e-shops from non-dept e-shops and creating new csv files for further analysis
data_availability = pd.read_csv("./data_nabidky.csv.txt", sep=";")
df_availability = pd.DataFrame(data_availability)
clear_availability = df_availability[~df_availability["shop_id"].isin(nodept_id)].copy()
clear_availability.to_csv("./data_clear/data_nabidky_clear.csv", index=False, sep=";")

data_review = pd.read_csv("./data_recenze.csv.txt", sep=";")
df_review = pd.DataFrame(data_review)
clear_review = df_review[~df_review["shopId"].isin(nodept_id)].copy()
clear_review.to_csv("./data_clear/data_recenze_clear.csv", index=False, sep=";")

data_shipping = pd.read_csv("./data_doprava.csv.txt", sep=";")
df_shipping = pd.DataFrame(data_shipping)
clear_shipping = df_shipping[~df_shipping["shop-id"].isin(nodept_id)].copy()
clear_shipping.to_csv("./data_clear/data_doprava_clear.csv", index=False, sep=";")
