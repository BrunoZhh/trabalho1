import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title('Empresas de Manufaturas')
dados = st.file_uploader('Carregar Arquivo da Empresa', type=['csv'])

if dados is not None:
    df = pd.read_csv(dados)
else:
    df = pd.DataFrame(columns=['Data', 'Turno', 'Máquina', 'Peças Produzidas', 'Peças Defeituosas', 'Total'])
st.dataframe(df)

formulario = st.sidebar.form('Novas entradas', clear_on_submit=True)
data = formulario.date_input('Data')
turno = formulario.selectbox('Turno', ['Manhã', 'Tarde', 'Noite'])
maquina = formulario.selectbox('Máquina', ['Manual', 'Semiautomatica', 'Automatica'])
pecas_produzidas = formulario.number_input('Peças Produzidas', min_value=0, step=1)
pecas_defeituosas = formulario.number_input('Peças Defeituosas', min_value=0, step=1)
bt1 = formulario.form_submit_button('Enviar')

if bt1:
    total = pecas_produzidas - pecas_defeituosas
    novo = pd.DataFrame({
        'Data': [data],
        'Turno': [turno],
        'Máquina': [maquina],
        'Peças Produzidas': [pecas_produzidas],
        'Peças Defeituosas': [pecas_defeituosas],
        'Total': [total]})
    df = pd.concat([df, novo], ignore_index=True)
    st.dataframe(df)
    df.to_csv('C:\Senai\Empresa.csv', index=False)
    st.success('Adicionado com sucesso.')

if not df.empty:
    st.subheader('Produção por tipo de Máquina')
    producao_maquina = df.groupby('Máquina')['Total'].sum()
    fig1, ax1 = plt.subplots(figsize=(8, 6))
    cores = ['green' if total > 300 else ('yellow' if total > 200 else 'red') for total in producao_maquina]
    ax1.bar(producao_maquina.index, producao_maquina, color=cores)
    ax1.set_title('Produção por tipo de máquina')
    ax1.set_ylabel('Total produzido')
    ax1.set_xlabel('Máquina')
    st.pyplot(fig1)

    
