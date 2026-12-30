import streamlit as st
import pickle
import pandas as pd
import os
import glob
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np 
import io
import webbrowser
import gdown
import plotly.express as px
import plotly.graph_objects as go
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem import Draw
from IPython.display import display
    
st.set_page_config(layout="wide")
@st.cache_data
@st.cache_data(ttl=1, show_spinner=False)
@st.cache_data(show_spinner=False)
def load_my_data():

    filename_0 = "VI01_DATAFRAME.pkl" 
    file_id0 = '1NU39ZpHxYzXCP9_9jym-h0QddAsgC6-t'

    filename_1 = "1193_DATAFRAME.pkl" 
    file_id1 = '1jKwsKK65tz4CTpRTDahI-M4cVY5y5_P7'


    def download_file(file_id, output_name):
        url = f'https://drive.google.com/uc?id={file_id}'
        
        if os.path.exists(output_name):
            os.remove(output_name)
        try:
            gdown.download(url, output_name, quiet=False)
        except Exception as e:
            st.error(f"Błąd pobierania {output_name}: {e}")

        
    with st.spinner('Synchronizacja z Google Drive...'):
        download_file(file_id0, filename_0)
        download_file(file_id1, filename_1)
    try:
        data_0 = pd.read_pickle(filename_0)
        data_1 = pd.read_pickle(filename_1)
        return data_0, data_1

    
    except Exception as e:
        st.error(f"Błąd wczytywania pkl: {e}")
        return pd.DataFrame(), pd.DataFrame()

# Wywołanie danych
df1, df2 = load_my_data()

#%%---------------------------------------------------------------------------------------Title--------------------------------------------------------------------------------------------------------------------------------
bg_color="#363636"
pomarancz = "#ff9300"

col1, col2, col3= st.columns([5, 5, 5])

with col1:

    st.dataframe(df1,height=180,use_container_width=True)
    st.dataframe(df2,height=180,use_container_width=True)

with col2:
    fig = px.scatter(df1, x='D-A', y='DeltaE_eV',color_discrete_sequence=['blue'])
    fig.add_trace(px.line(df1.sort_values('D-A'), x='D-A', y='DeltaE_eV',color_discrete_sequence=['blue']).data[0])
    
    fig.add_trace(px.scatter(df2, x='D-A', y='DeltaE_eV',color_discrete_sequence=['red']).data[0]   )
    fig.add_trace(px.line(df2.sort_values('D-A'), x='D-A', y='DeltaE_eV', color_discrete_sequence=['red']).data[0])

    st.plotly_chart(fig, use_container_width=True)
with col3:
    T = 298

    kB = 8.617333e-5  # eV/K

    for df in [df1, df2]:
        weights = np.exp(-df['DeltaE_eV'] / (kB * T))
        df['Boltzmann'] = weights / weights.sum() * 100

    fig_b = px.scatter(df1, x='D-A', y='Boltzmann', color_discrete_sequence=['blue'])
    fig_b.add_trace(px.line(df1.sort_values('D-A'), x='D-A', y='Boltzmann',color_discrete_sequence=['blue']).data[0])


    fig_b.add_trace(px.scatter(df2, x='D-A', y='Boltzmann', color_discrete_sequence=['red']).data[0])
    fig_b.add_trace(px.line(df2.sort_values('D-A'), x='D-A', y='Boltzmann',color_discrete_sequence=['red']).data[0])

    st.plotly_chart(fig_b, use_container_width=True)



   fig_s = px.scatter(df1, x='D-A', y='S1',
                       color_discrete_sequence=['blue'])
    fig_s.add_trace(px.line(df1.sort_values('D-A'), x='D-A', y='S1',
                            color_discrete_sequence=['blue']).data[0])

    fig_s.add_trace(px.scatter(df1, x='D-A', y='S2',
                               color_discrete_sequence=['cyan']).data[0])
    fig_s.add_trace(px.line(df1.sort_values('D-A'), x='D-A', y='S2',
                            color_discrete_sequence=['cyan']).data[0])

    fig_s.add_trace(px.scatter(df2, x='D-A', y='S1',
                               color_discrete_sequence=['red']).data[0])
    fig_s.add_trace(px.line(df2.sort_values('D-A'), x='D-A', y='S1',
                            color_discrete_sequence=['red']).data[0])

    fig_s.add_trace(px.scatter(df2, x='D-A', y='S2',
                               color_discrete_sequence=['orange']).data[0])
    fig_s.add_trace(px.line(df2.sort_values('D-A'), x='D-A', y='S2',
                            color_discrete_sequence=['orange']).data[0])

    st.plotly_chart(fig_s, use_container_width=True)




    



                    
      
