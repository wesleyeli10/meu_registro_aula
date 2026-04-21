import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Configuração do arquivo de banco de dados
DB_FILE = "diario_aulas.csv"

# Se o arquivo não existir, cria um vazio com as colunas certas
if not os.path.exists(DB_FILE):
    df = pd.DataFrame(columns=["Data", "Colégio", "Turma", "Conteúdo"])
    df.to_csv(DB_FILE, index=False)

st.title("📓 Diário de Classe - Prof. Wesley")

# --- PARTE 1: ENTRADA DE DADOS ---
st.header("Registrar Nova Aula")

colegio = st.selectbox("Selecione o Colégio", ["Salete", "Luiza"])

if colegio == "Salete":
    turmas = ["7A", "7B", "8A", "8B"]
else:
    turmas = ["7A", "7B", "7C", "7D", "7E", "8C", "8D"]

turma = st.selectbox("Selecione a Turma", turmas)
conteudo = st.text_area("O que foi trabalhado hoje?")

if st.button("Salvar Registro"):
    data_hoje = datetime.now().strftime("%d/%m/%Y %H:%M")
    novo_registro = pd.DataFrame([[data_hoje, colegio, turma, conteudo]], 
                                 columns=["Data", "Colégio", "Turma", "Conteúdo"])
    
    # Salva no CSV
    novo_registro.to_csv(DB_FILE, mode='a', header=False, index=False)
    st.success(f"Aula de {turma} ({colegio}) salva com sucesso!")

st.divider()

# --- PARTE 2: CONSULTA DE DADOS ---
st.header("🔍 Consultar Última Aula")

col_cons, tur_cons = st.columns(2)
with col_cons:
    c_busca = st.selectbox("Filtrar Colégio", ["Salete", "Luiza"], key="busca_col")
with tur_cons:
    t_lista = ["7A", "7B", "8A", "8B"] if c_busca == "Salete" else ["7A", "7B", "7C", "7D", "7E", "8C", "8D"]
    t_busca = st.selectbox("Filtrar Turma", t_lista, key="busca_tur")

if st.button("Buscar Último Conteúdo"):
    df_db = pd.read_csv(DB_FILE)
    # Filtra os dados da turma selecionada
    resultado = df_db[(df_db["Colégio"] == c_busca) & (df_db["Turma"] == t_busca)]
    
    if not resultado.empty:
        ultima_aula = resultado.iloc[-1] # Pega a última linha
        st.info(f"**Data:** {ultima_aula['Data']}\n\n**Último Conteúdo:** {ultima_aula['Conteúdo']}")
    else:
        st.warning("Nenhum registro encontrado para esta turma.")