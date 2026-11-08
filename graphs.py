import pandas as pd
import matplotlib.pyplot as plt

df_reviews = pd.read_csv("./data_clear/data_recenze_clear.csv", sep=";")
odpovida = len(df_reviews[df_reviews["odpovedi_na_recenze"] == 0])
neodpovida = len(df_reviews[df_reviews["odpovedi_na_recenze"] > 0])
plt.figure(figsize=(6, 6))
plt.pie(
    [odpovida, neodpovida], 
    labels=["Odpovídá na recenze", "Neodpovídá na recenze"], 
    autopct="%1.1f%%",
    colors=["#2ecc71", "#e74c3c"]
)
plt.title("Podíl odpovídání na recenze u e-shopů bez dluhu")
plt.show()