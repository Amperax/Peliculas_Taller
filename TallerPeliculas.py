import pandas as pd

df = pd.read_csv("input/peliculas.csv")
print(df)

dfColumn = pd.DataFrame(df[["titulo", "genero", "calificacion"]])
print(dfColumn)

dfColumn["clasico"] = df["anio"] < 1995
for indice, fila in dfColumn.iterrows():
    if fila["calificacion"] > 8.5:
        dfColumn.at[indice, "apreciacion"] = "Excelente"
    elif fila["calificacion"] > 7.0 and fila["calificacion"] <= 8.5:
        dfColumn.at[indice, "apreciacion"] = "Buena"
    elif fila["calificacion"] > 5.0 and fila["calificacion"] <= 7.0:
        dfColumn.at[indice, "apreciacion"] = "Regular"
    elif fila["calificacion"] > 3.0 and fila["calificacion"] <= 5.0:
        dfColumn.at[indice, "apreciacion"] = "Mala"
    elif fila["calificacion"] > 0.0 and fila["calificacion"] <= 3.0:
        dfColumn.at[indice, "apreciacion"] = "Pesima"

dfColumn.to_csv("output/peliculasOutput.csv")

dfProm = df.groupby("genero").agg(
    cantidad = ("genero", "size"),
    promedio_calificacion = ("calificacion", "mean")
)

dfProm = dfProm.reset_index()
dfProm = dfProm.sort_values(by="genero")

dfProm.to_excel(
    "output/generosOutput.xlsx",
    index=False
)