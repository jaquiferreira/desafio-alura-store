import pandas as pd
import matplotlib.pyplot as plt
import os

# Caminho da pasta com os CSVs
csv_folder = "data"
csv_files = [os.path.join(csv_folder, f) for f in os.listdir(csv_folder) if f.endswith('.csv')]

# Lendo todos os CSVs e unindo em um único DataFrame
df = pd.concat([pd.read_csv(f) for f in csv_files], ignore_index=True)

# Agrupando pelo nome da loja (coluna "Local da compra")
loja_col = "Local da compra"

# 1️⃣ Faturamento total por loja
faturamento = df.groupby(loja_col)['Preço'].sum().sort_values(ascending=False)
print("Faturamento por Loja:")
print(faturamento)

# Gráfico de faturamento
faturamento.plot(kind='bar', color='skyblue')
plt.title('Faturamento por Loja')
plt.ylabel('Faturamento (R$)')
plt.xlabel('Loja')
plt.tight_layout()
plt.savefig('faturamento_por_loja.png')
plt.show()

# 2️⃣ Avaliação média por loja
avaliacao_col = "Avaliação da compra"
avaliacao = df.groupby(loja_col)[avaliacao_col].mean().sort_values(ascending=False)
print("\nAvaliação média por Loja:")
print(avaliacao)

# Gráfico de avaliação
avaliacao.plot(kind='bar', color='lightgreen')
plt.title('Avaliação Média por Loja')
plt.ylabel('Avaliação')
plt.xlabel('Loja')
plt.tight_layout()
plt.savefig('avaliacao_media_por_loja.png')
plt.show()

# 3️⃣ Frete médio por loja
frete_col = "Frete"
frete = df.groupby(loja_col)[frete_col].mean().sort_values(ascending=False)
print("\nFrete médio por Loja:")
print(frete)

# Gráfico de frete
frete.plot(kind='bar', color='lightcoral')
plt.title('Frete Médio por Loja')
plt.ylabel('Frete (R$)')
plt.xlabel('Loja')
plt.tight_layout()
plt.savefig('frete_medio_por_loja.png')
plt.show()

# 4️⃣ Produto mais vendido por loja
produtos = df.groupby([loja_col, 'Produto'])['Preço'].count()
produto_top = produtos.groupby(level=0).idxmax()
print("\nProduto mais vendido por Loja:")
print(produto_top)

# Recomendação final
# Critério: Loja com menor faturamento + menor avaliação
pontuacao = (faturamento.rank(ascending=True) + avaliacao.rank(ascending=True))
loja_para_vender = pontuacao.idxmax()
print(f"\nRecomendação final: O Senhor João deve vender a loja {loja_para_vender}, baseada nos dados de faturamento e avaliação.")

