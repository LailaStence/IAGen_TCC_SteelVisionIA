import streamlit as st

st.set_page_config(

    page_title="SteelVision AI",

    page_icon="🔍",

    layout="wide",

    initial_sidebar_state="expanded"

)

# CSS

with open("style.css") as css:

    st.markdown(

        f"<style>{css.read()}</style>",

        unsafe_allow_html=True

    )

st.title("🔍 SteelVision AI")

st.markdown("""

Sistema Inteligente para Detecção de Defeitos Superficiais em Chapas de Aço.

Utilize o menu lateral para navegar.

""")

st.success("Projeto desenvolvido em Streamlit.")


