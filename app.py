import streamlit as st
import pandas as pd
import plotly.express as px

# Configuração da página
st.set_page_config(page_title="Simulador de Carteira", layout="wide")

st.title("📊 Simulador de Diversificação de Investimentos")

# Entrada do valor
valor = st.number_input("Digite o valor que deseja investir (R$):", min_value=100.0, step=100.0)

st.markdown("### 🔧 Ajuste as porcentagens da sua carteira")

# Sliders para personalizar alocação
acoes = st.slider("Ações (%)", 0, 100, 40)
fiis = st.slider("Fundos Imobiliários (%)", 0, 100, 30)
renda_fixa = st.slider("Renda Fixa (%)", 0, 100, 20)
caixa = st.slider("Caixa (%)", 0, 100, 10)

# Soma total
total = acoes + fiis + renda_fixa + caixa

if total != 100:
    st.error(f"⚠️ A soma das porcentagens precisa ser **100%**. Atualmente: {total}%.")
else:
    if valor > 0:
        # Calcula os valores
        dados = {
            "Classe": ["Ações", "Fundos Imobiliários", "Renda Fixa", "Caixa"],
            "Percentual": [f"{acoes}%", f"{fiis}%", f"{renda_fixa}%", f"{caixa}%"],
            "Valor (R$)": [
                valor * (acoes/100),
                valor * (fiis/100),
                valor * (renda_fixa/100),
                valor * (caixa/100)
            ]
        }

        df = pd.DataFrame(dados)

        # Mostra tabela
        st.subheader("📌 Distribuição da Carteira")
        st.table(df)

        # Gráfico de pizza
        fig = px.pie(df, values="Valor (R$)", names="Classe",
                     title="Diversificação da Carteira", hole=0.3)
        st.plotly_chart(fig, use_container_width=True)

        # Resumo
        st.success(f"✅ Valor total investido: R$ {valor:,.2f}")
