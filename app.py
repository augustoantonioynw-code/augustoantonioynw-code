import streamlit as st
import math

st.set_page_config(
    page_title="ENGINEER AI",
    page_icon="⚙️"
)

st.title("⚙️ ENGINEER AI")
st.subheader("ENGINEERING THE FUTURE")

st.write("AI Mechanical Design Studio")

st.success("Bem-vindo à ENGINEER AI!")

st.header("Criar uma peça mecânica")

diametro = st.number_input(
    "Diâmetro exterior (mm)", 10.0, 300.0, 60.0
)

comprimento = st.number_input(
    "Comprimento (mm)", 10.0, 500.0, 100.0
)

parede = st.number_input(
    "Espessura da parede (mm)", 1.0, 30.0, 5.0
)

material = st.selectbox(
    "Material",
    ["Aço inoxidável", "Aço carbono", "PVC"]
)

interior = diametro - 2 * parede

if st.button("GERAR PROJETO"):
    if interior <= 0:
        st.error("Espessura inválida!")
    else:
        volume = math.pi * (
            (diametro / 2) ** 2 -
            (interior / 2) ** 2
        ) * comprimento / 1000

        st.success("Projeto criado!")

        st.write("Material:", material)
        st.write("Diâmetro interior:", interior, "mm")
        st.write("Volume:", round(volume, 2), "cm³")

        st.warning(
            "Projeto preliminar. Requer validação "
            "de engenharia antes do fabrico."
        )
