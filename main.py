import pandas as pd
import matplotlib.pyplot as plt

try:
    df = pd.read_csv('data/amazon.csv')
    print("✓ [ESTADO: SUCESSO] Matriz tabular carregada na memória RAM.")
except FileNotFoundError:
    print("❌ [ESTADO: ERRO] Abortando execução. Arquivo data/amazon.csv ausente.")
    exit()

resumo_financeiro = df.groupby('Category').agg({
    'Quantity': 'sum',
    'UnitPrice': 'mean'
}).rename(columns={'Quantity': 'Total_Vendido', 'UnitPrice': 'Media_Preco_Unitario'})

resumo_financeiro = resumo_financeiro.sort_values(by='Total_Vendido', ascending=False)
faturamento_total = (df['Quantity'] * df['UnitPrice']).sum()

vendas_por_produto = df.groupby('ProductName')['Quantity'].sum()
top_1_produto = vendas_por_produto.idxmax()
top_1_valor = vendas_por_produto.max()
lanterna_produto = vendas_por_produto.idxmin()
lanterna_valor = vendas_por_produto.min()

print("--- INICIANDO RENDERIZAÇÃO DE COMPONENTES VISUAIS ---")
plt.figure(figsize=(10, 5))
resumo_financeiro['Total_Vendido'].plot(kind='bar', color='midnightblue', edgecolor='black')
plt.title('Volume Total de Unidades Vendidas por Categoria', fontsize=12, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('reports/vendas_por_categoria.png', dpi=300)
print("✓ Gráfico estatístico exportado com sucesso.")

print("--- GRAVANDO RELATÓRIOS MULTI-ABA EM DISCO ---")
with pd.ExcelWriter('reports/Relatorio_TechStore_Final.xlsx', engine='openpyxl') as writer:
    resumo_financeiro.to_excel(writer, sheet_name='Resumo_Categorias')
    extremos_df = pd.DataFrame({
        'Metrica': ['Produto Mais Vendido (Top 1)', 'Produto Menos Vendido (Lanterna)'],
        'Identificacao_Produto': [top_1_produto, lanterna_produto],
        'Volume_Computado': [top_1_valor, lanterna_valor]
    })
    extremos_df.to_excel(writer, sheet_name='Extremos_Estoque', index=False)

print("\n" + "="*45)
print("        RELATÓRIO EXECUTIVO TECHSTORE        ")
print("==========================================")
print(f"Faturamento Total Estimado: $ {faturamento_total:,.2f}")
print(f"Categoria Líder de Mercado: {resumo_financeiro.index[0]}")
print(f"Categoria de Menor Tração : {resumo_financeiro.index[-1]}")
print("==========================================")
print("✓ [ESTADO: FINALIZADO] Pipeline executado sem interrupções.")
