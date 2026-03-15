import pandas as pd
from pathlib import Path
import sys
import unicodedata
import matplotlib.pyplot as plt


def normalizar_texto(texto):
    if isinstance(texto, str):
        texto = texto.lower().strip()          
        texto = "".join(texto.split())         
        
        texto = "".join(
            c for c in unicodedata.normalize('NFKD', texto)
            if not unicodedata.combining(c)
        )                                      
    
    return texto

dados = Path(sys.argv[1])
glob = list(dados.glob("*.csv"))
salvar = Path("output")
df = []
for a in glob:
    d = pd.read_csv(a)
    df.append(d)
dff = pd.concat(df)
dff["produto"] = dff["produto"].apply(normalizar_texto)
dff["categoria"] = dff["categoria"].apply(normalizar_texto)
dff = dff.sort_values("data", ascending = True)
dff["faturamento"] = dff["quantidade"] * dff["preco_unitario"]
faturamento = dff["faturamento"].sum()
print(f"Faturamento total = {faturamento}R$")
dfp = dff.groupby("produto")["quantidade"].sum()
dfc = dff.groupby("categoria")["faturamento"].sum()
dfl = dff.groupby("loja")["faturamento"].sum()
dff.to_csv(f"{salvar}/vendas_consolidadas.csv")

print("")
print(dfp)
print("")
print(dfc)
print("")
print(dfl)
print("")
x = dfp.index
y = dfp.values
bars = plt.bar(x,y)
for bar in bars:
    plt.text(bar.get_x() + (bar.get_width())/2, bar.get_height(), int(bar.get_height()), 
    ha = "center" , 
    va = "bottom"

    )
plt.savefig(f"{salvar}/grafico_produto_quantidade.png")
plt.show()
x = dfc.index
y = dfc.values
bars = plt.bar(x,y)
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(), float(bar.get_height()), 
    ha = "center", 
    va="bottom")
plt.savefig(f"{salvar}/grafico_categoria_faturamento.png")
plt.show()
x = dfl.index
y = dfl.values
bars = plt.bar(x,y)
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(), float(bar.get_height()), 
    ha = "center", 
    va="bottom")
plt.savefig(f"{salvar}/grafico_faturamento_loja.png")
plt.show()

