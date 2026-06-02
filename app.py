import os
import sys
# sys.path.append(os.path.abspath(".."))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.constants import *
from src.visualization import *
from src.analytics import *

plt.style.use('seaborn-v0_8-darkgrid')

st.set_page_config(layout="wide")

st.title("🎮 Análise de vendas da 7ª geração de consoles")

@st.cache_data
def load_data():
    return pd.read_csv("data/vg_clean_data.csv")

df = load_data()


# Sidebar
st.sidebar.header("Filtros")

selected_regions = st.sidebar.multiselect(
    "Regiões",
    options=list(region_info.keys()),
    format_func=lambda x: region_info[x]['region_name'],
    default=["na_sales", "jp_sales", "eu_sales"]
)

selected_platform = st.sidebar.selectbox(
    "Plataforma",
    options=list(gen7.keys()),
    format_func=lambda x: gen7[x]['console_name']
)


# Gênero
genre_list = sorted(df['genre'].dropna().unique())

selected_genre = st.sidebar.selectbox(
    "Gênero",
    genre_list
)

tab1, tab2, tab3, tab4 = st.tabs([
    "Visão Geral",
    "Jogos",
    "Gêneros",
    "Publishers"
])


with tab1:
    st.header("Visão Global")

    col1, col2 = st.columns(2)

    with col1:
        fig = plot_global_market_share_pie_chart(df)
        st.pyplot(fig, use_container_width=False)

    st.divider()

    st.subheader("Participação por plataforma e região")

    if selected_regions:
        fig = plot_region_market_share(
            df, gen7, selected_regions, region_info
        )
        st.pyplot(fig, use_container_width=False)
    else:
        st.warning("Selecione pelo menos uma região.")

    st.divider()

    st.subheader("Evolução de número de lançamentos por plataforma")

    fig = plot_games_per_platform_year(df, gen7)
    st.pyplot(fig, use_container_width=False)

with tab2:
    st.header("Jogos")

    if selected_regions:
        st.subheader(gen7[selected_platform]['console_name'])

        # Top jogos
        st.subheader("Jogos mais vendidos por plataforma")

        fig = plot_top_games_by_platform_region(
            df,
            selected_platform,
            selected_regions,
            gen7,
            region_info
        )
        st.pyplot(fig, use_container_width=False)

        st.divider()

        # Top exclusivos
        st.subheader("Exclusivos mais vendidos por plataforma")

        fig = plot_top_exclusives_by_platform_region(
            df,
            selected_platform,
            selected_regions,
            gen7,
            region_info
        )
        st.pyplot(fig, use_container_width=False)

        # Top por gênero
        st.divider()

        st.subheader("Títulos mais vendidos por gênero (Todas as plataformas)")
        st.caption(selected_genre)

        fig = plot_top_titles_by_genre_region(
            df,
            selected_genre,
            selected_regions,
            region_info
        )
        st.pyplot(fig, use_container_width=False)

    else:
        st.warning("Selecione pelo menos uma região.")  

with tab3:
    st.header("Gêneros")

    # Market share
    if selected_regions:
        st.subheader("Participação de mercado por gênero")

        fig = plot_market_share_by_genre(
            df,
            selected_regions,
            region_info
        )
        st.pyplot(fig, use_container_width=False)
    else:
        st.warning("Selecione pelo menos uma região.")

    st.divider()

    # Top gêneros por plataforma
    if selected_platform and selected_regions:
        st.subheader("Gêneros mais vendidos por plataforma")

        st.caption(gen7[selected_platform]['console_name'])

        fig = plot_top_genres_by_console_and_region(
            df,
            selected_platform,
            selected_regions,
            gen7,
            region_info
        )
        st.pyplot(fig, use_container_width=False)
    else:
        st.warning("Selecione uma plataforma e pelo menos uma região.")

    st.divider()

    # Distribuição de títulos
    st.subheader("Distribuição de títulos por gênero")

    df_filtered = df[df['platform'].isin(gen7.keys())]

    fig = plot_titles_by_genre(df_filtered, gen7)
    st.pyplot(fig, use_container_width=False)


with tab4:
    st.header("Publishers")
    
    # Top publishers
    st.subheader("Top publishers por região")

    if selected_regions:
        fig = plot_top_publishers_by_region(
            df,
            selected_regions,
            region_info
        )
        st.pyplot(fig, use_container_width=False)
    else:
        st.warning("Selecione pelo menos uma região.")

    st.divider()

    # Gêneros por publisher
    st.subheader("Portfólio de gêneros por publisher")

    st.caption(
        "Distribuição de gêneros publicados pelas principais publishers"
    )

    fig = plot_genres_count_by_publishers_global(df)
    st.pyplot(fig, use_container_width=False)

