import pandas as pd

#review
loader_review = pd.read_csv("./data_clear/data_recenze_clear.csv", sep=";")
df_review = pd.DataFrame(loader_review)
print(df_review)
info_review = df_review.info()
print(info_review)
df_sorted = df_review[df_review["odpovedi_na_recenze"] == 0] # question is if we want to contact eshops which has 1 or lower reviews or only lower -> depands on context
print(df_sorted)
df_sorted.sort_values (by=["odpovedi_na_recenze"], ascending=[True], inplace=True) # prioritising from lowest to highest based on odpovedi_na_recenze
df_sorted.to_csv("./final_data/data_noreviews.csv", index=False, sep=";")


#shipping
loader_shipping = pd.read_csv("./data_clear/data_doprava_clear.csv", sep=";")
df_shipping = pd.DataFrame(loader_shipping)
print(df_shipping)
info_shipping = df_shipping.info()
print(info_shipping)
df_sorted_shipping = df_shipping[(df_shipping["doprava"] == 0) | (df_shipping["vydejni_mista"] == 0)] # prioritising from lowest to highest based on doprava and vydejni místa
print(df_sorted_shipping)
df_sorted_shipping.sort_values (by=["doprava", "vydejni_mista"], ascending=[True, True], inplace=True)
df_sorted_shipping.to_csv("./final_data/data_noshipping.csv", index=False, sep=";")



#notavailable
loader_availability = pd.read_csv("./data_clear/data_nabidky_clear.csv", sep=";")
df_availability = pd.DataFrame(loader_availability)
print(df_availability)
info_availability = df_availability.info()
print(info_availability)
df_sorted_availability = df_availability[df_availability["pocet_nabidek_bez_dostupnosti"] > 0]
print(df_sorted_availability)
df_sorted_availability.sort_values (by=["pocet_nabidek_bez_dostupnosti"], ascending=[False], inplace=True) # prioritising from highest to lowest based on pocet_nabidek_bez_dostupnosti
df_sorted_availability.to_csv("./final_data/data_noavailability.csv", index=False, sep=";")


#nocategory
nocategory_loader = pd.read_csv("./data_clear/data_nabidky_clear.csv", sep=";")
df_nocategory = pd.DataFrame(nocategory_loader)
print(df_nocategory)
info_nocategory = df_nocategory.info()
print(info_nocategory)
df_sorted_nocategory = df_nocategory[df_nocategory["nabidek_mimo_kategorie"] > 0]
print(df_sorted_nocategory) 
df_sorted_nocategory.sort_values (by=["nabidek_mimo_kategorie"], ascending=[False], inplace=True) # prioritising from highest to lowest based on nabidek_mimo_kategorie
df_sorted_nocategory.to_csv("./final_data/data_nocategory.csv", index=False, sep=";")