import json
import pandas as pd
import matplotlib.pyplot as plt


#piechart for reviews
df_reviews = pd.read_csv("./data_clear/data_recenze_clear.csv", sep=";")
noanswer = len(df_reviews[df_reviews["odpovedi_na_recenze"] == 0])
answer = len(df_reviews[df_reviews["odpovedi_na_recenze"] > 0])
plt.figure(figsize=(6, 6))
plt.pie(
    [answer, noanswer], 
    labels=["Odpovídá na recenze", "Neodpovídá na recenze"], 
    autopct="%1.1f%%",
    colors=["#2ecc71", "#e74c3c"]
)
plt.title("Podíl odpovídání na recenze u e-shopů bez dluhu")
plt.show()

#piechart for dept
with open("./data_dluhy.json", "r") as file:
    reader = json.load(file)
dluh = reader["shops"]
total = len(dluh)
count_dept = 0

for i in dluh:
    if i["properties"]["ma_dluh"] == True:
        count_dept += 1
not_dept = total - count_dept

plt.figure(figsize=(6, 6))
plt.pie(
    [not_dept, count_dept],
    labels=["nemá dluh", "Má dluh"],
    autopct="%1.1f%%",
    colors=["#e74c3c", "#2ecc71"]
)
plt.title("Podíl e-shopů s dluhy a bez dluhů")
plt.show()

#piechart for shipping
df_shipping = pd.read_csv("./data_clear/data_doprava_clear.csv", sep=";")

pickup_places = len(
    df_shipping[
        (df_shipping["vydejni_mista"] > 0) |
        (df_shipping["doprava"] > 0)
    ]
)

without_pickup_places = len(
    df_shipping[
        (df_shipping["doprava"] == 0) &
        (df_shipping["vydejni_mista"] == 0)
    ]
)
plt.figure(figsize=(6, 6))
plt.pie(
    [pickup_places, without_pickup_places],
    labels = ["Má dopravu nebo výdejní místa", "nemá výdejní místa ani dopravu"],
    autopct="%1.1f%%",
    colors=["#2ecc71", "#e74c3c"]
)
plt.title("Podíl e-shopů s výdejními místy a bez výdejních míst")
plt.show()

#piechart for availability
df_offers = pd.read_csv("./data_clear/data_nabidky_clear.csv", sep=";")
total_offers = df_offers["celkem_nabidek"].sum()
offers_without_availability = df_offers["pocet_nabidek_bez_dostupnosti"].sum()
offers_with_availability = total_offers - offers_without_availability

plt.figure(figsize=(6, 6))
plt.pie(
    [offers_with_availability, offers_without_availability],
    labels=["Nabídky s dostupností", "Nabídky bez dostupnosti"],
    autopct="%1.1f%%",
    colors=["#2ecc71", "#e74c3c"]
)
plt.title("Podíl nabídek s dostupností a bez dostupnosti")
plt.show()

offers_without_category = df_offers["nabidek_mimo_kategorie"].sum()
offers_with_category = total_offers - offers_without_category

#piechart for category
plt.figure(figsize=(6, 6))
plt.pie(
    [offers_with_category, offers_without_category],
    labels=["Nabídky s kategorií", "Nabídky bez kategorie"],
    autopct="%1.1f%%",
    colors=["#2ecc71", "#e74c3c"]
)
plt.title("Podíl nabídek s kategorií a bez kategorie")
plt.show()