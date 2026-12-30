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


    def download_file(file_id, output_name):
        url = f'https://drive.google.com/uc?id={file_id}'
        
        if os.path.exists(output_name):
            os.remove(output_name)
        try:
            # 
            gdown.download(url, output_name, quiet=False)
        except Exception as e:
            st.error(f"Błąd pobierania {output_name}: {e}")

        
    with st.spinner('Synchronizacja z Google Drive...'):
        download_file(file_id0, filename_0)
    try:
        data_0 = pd.read_pickle(filename_0)
        return data_0
    except Exception as e:
        st.error(f"Błąd wczytywania pkl: {e}")
        return pd.DataFrame(), pd.DataFrame()

# Wywołanie danych
df= load_my_data()

#%%---------------------------------------------------------------------------------------Title--------------------------------------------------------------------------------------------------------------------------------

col1, col2= st.columns([5, 5])

with col1:
    st.subheader("Baza danych")
    st.dataframe(df,height=590,use_container_width=True)

with col2:

    fig2 = px.scatter(
                        df,
                        x='D-A',
                        y='DeltaE_eV')
                    
                    # 4. Stylizacja
                    fig2.update_traces(marker=dict(size=11, line=dict(width=1, color='white')))
                    fig2.update_layout(
                                xaxis=dict(
                                    showticklabels=False, # TO UKRYWA PODPISY (R1-L2-cośtam)
                                    showgrid=False,       # Opcjonalnie: ukrywa pionowe linie siatki
                                    title=None            # Ukrywa napis "ID Związku"
                                ),
                        yaxis=dict(
                            showgrid=True,           # Włącza linie siatki
                            gridcolor='white',      # Kolor linii siatki
                            gridwidth=0.5,           # Grubość linii
                            zerolinecolor='red',  # Linia zerowa też na pomarańczowo
                            dtick=0.5                # Co ile ma być linia (np. co 0.5 eV)
                        ),
                                template='plotly_dark' if bg_color in ["#111111", "#000000", "#2D2D2D"] else 'plotly_white',
                                plot_bgcolor=bg_color,
                                paper_bgcolor=bg_color,
                                margin=dict(l=60, r=10, t=30, b=10),
                                height=300 # Możesz teraz zmniejszyć wysokość, bo nie ma napisów na dole
                            )
                
                    
                    # 5. Wyświetlenie
                    st.plotly_chart(fig2, use_container_width=True)
