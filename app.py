import math
import streamlit as st

st.set_page_config(
    page_title="ENGINEER AI",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

TEXT = {
    "Português": {
        "tagline": "Engenharia inteligente. Projetos mais claros.",
        "welcome": "Bem-vindo à ENGINEER AI",
        "intro": "Uma plataforma de apoio a cálculos preliminares de engenharia mecânica.",
        "language": "Idioma / Language",
        "calculator": "Calculadora de tubo",
        "guide": "Guia de engenharia",
        "conversions": "Conversões",
        "dimensions": "Dimensões da peça",
        "diameter": "Diâmetro exterior (mm)",
        "length": "Comprimento (mm)",
        "wall": "Espessura da parede (mm)",
        "material": "Material",
        "calculate": "CALCULAR PROJETO",
        "invalid": "Verifica as dimensões: a espessura deve ser positiva e o diâmetro interior maior que zero.",
        "results": "Resultados estimados",
        "inner": "Diâmetro interior",
        "volume": "Volume do material",
        "mass": "Massa estimada",
        "density": "Densidade usada",
        "guide_title": "Como utilizar",
        "guide_body": "1. Escolhe o material. 2. Introduz as dimensões em milímetros. 3. Calcula e revê os resultados. 4. Confirma sempre os dados e as normas aplicáveis antes de fabricar.",
        "conversion_title": "Conversor de unidades",
        "mm": "Milímetros (mm)",
        "inch": "Polegadas (in)",
        "about": "Sobre a ENGINEER AI",
        "about_body": "Ferramenta de apoio ao estudo e à estimativa de parâmetros de engenharia mecânica. Não substitui cálculo profissional, normas técnicas ou revisão por engenheiro qualificado.",
        "disclaimer": "Aviso de segurança: os resultados são estimativas educativas. Não utilizar isoladamente para dimensionar componentes críticos, estruturas, equipamentos de elevação, pressão ou sistemas de segurança.",
        "founder": "Criado por Augusto António",
        "choose": "Seleciona uma opção no menu lateral para começar.",
    },
    "English": {
        "tagline": "Smarter engineering. Clearer projects.",
        "welcome": "Welcome to ENGINEER AI",
        "intro": "A support platform for preliminary mechanical engineering calculations.",
        "language": "Language",
        "calculator": "Pipe calculator",
        "guide": "Engineering guide",
        "conversions": "Conversions",
        "dimensions": "Part dimensions",
        "diameter": "Outside diameter (mm)",
        "length": "Length (mm)",
        "wall": "Wall thickness (mm)",
        "material": "Material",
        "calculate": "CALCULATE PROJECT",
        "invalid": "Check the dimensions: wall thickness must be positive and inside diameter greater than zero.",
        "results": "Estimated results",
        "inner": "Inside diameter",
        "volume": "Material volume",
        "mass": "Estimated mass",
        "density": "Density used",
        "guide_title": "How to use",
        "guide_body": "1. Choose a material. 2. Enter dimensions in millimetres. 3. Calculate and review the results. 4. Always verify data and applicable standards before manufacturing.",
        "conversion_title": "Unit converter",
        "mm": "Millimetres (mm)",
        "inch": "Inches (in)",
        "about": "About ENGINEER AI",
        "about_body": "A support tool for learning and estimating mechanical engineering parameters. It does not replace professional calculations, technical standards, or review by a qualified engineer.",
        "disclaimer": "Safety notice: results are educational estimates. Do not use alone to design critical components, structures, lifting equipment, pressure systems, or safety systems.",
        "founder": "Created by Augusto António",
        "choose": "Choose an option in the sidebar to get started.",
    },
    "Español": {
        "tagline": "Ingeniería inteligente. Proyectos más claros.",
        "welcome": "Bienvenido a ENGINEER AI",
        "intro": "Plataforma de apoyo para cálculos preliminares de ingeniería mecánica.",
        "language": "Idioma",
        "calculator": "Calculadora de tubos",
        "guide": "Guía de ingeniería",
        "conversions": "Conversiones",
        "dimensions": "Dimensiones de la pieza",
        "diameter": "Diámetro exterior (mm)",
        "length": "Longitud (mm)",
        "wall": "Espesor de pared (mm)",
        "material": "Material",
        "calculate": "CALCULAR PROYECTO",
        "invalid": "Comprueba las dimensiones: el espesor debe ser positivo y el diámetro interior mayor que cero.",
        "results": "Resultados estimados",
        "inner": "Diámetro interior",
        "volume": "Volumen del material",
        "mass": "Masa estimada",
        "density": "Densidad utilizada",
        "guide_title": "Cómo utilizar",
        "guide_body": "1. Elige el material. 2. Introduce las dimensiones en milímetros. 3. Calcula y revisa los resultados. 4. Verifica siempre los datos y las normas aplicables antes de fabricar.",
        "conversion_title": "Conversor de unidades",
        "mm": "Milímetros (mm)",
        "inch": "Pulgadas (in)",
        "about": "Sobre ENGINEER AI",
        "about_body": "Herramienta de apoyo al aprendizaje y a la estimación de parámetros de ingeniería mecánica. No sustituye cálculos profesionales, normas técnicas ni la revisión de un ingeniero cualificado.",
        "disclaimer": "Aviso de seguridad: los resultados son estimaciones educativas. No los utilices por sí solos para diseñar componentes críticos, estructuras, equipos de elevación, sistemas a presión o sistemas de seguridad.",
        "founder": "Creado por Augusto António",
        "choose": "Selecciona una opción en el menú lateral para empezar.",
    },
    "Français": {
        "tagline": "L’ingénierie intelligente. Des projets plus clairs.",
        "welcome": "Bienvenue sur ENGINEER AI",
        "intro": "Une plateforme d’aide aux calculs préliminaires en génie mécanique.",
        "language": "Langue",
        "calculator": "Calculateur de tube",
        "guide": "Guide d’ingénierie",
        "conversions": "Conversions",
        "dimensions": "Dimensions de la pièce",
        "diameter": "Diamètre extérieur (mm)",
        "length": "Longueur (mm)",
        "wall": "Épaisseur de paroi (mm)",
        "material": "Matériau",
        "calculate": "CALCULER LE PROJET",
        "invalid": "Vérifiez les dimensions : l’épaisseur doit être positive et le diamètre intérieur supérieur à zéro.",
        "results": "Résultats estimés",
        "inner": "Diamètre intérieur",
        "volume": "Volume du matériau",
        "mass": "Masse estimée",
        "density": "Densité utilisée",
        "guide_title": "Mode d’emploi",
        "guide_body": "1. Choisissez un matériau. 2. Saisissez les dimensions en millimètres. 3. Calculez et vérifiez les résultats. 4. Vérifiez toujours les données et les normes applicables avant fabrication.",
        "conversion_title": "Convertisseur d’unités",
        "mm": "Millimètres (mm)",
        "inch": "Pouces (in)",
        "about": "À propos d’ENGINEER AI",
        "about_body": "Outil d’aide à l’apprentissage et à l’estimation de paramètres de génie mécanique. Il ne remplace pas les calculs professionnels, les normes techniques ni la validation par un ingénieur qualifié.",
        "disclaimer": "Sécurité : les résultats sont des estimations éducatives. Ne les utilisez pas seuls pour concevoir des composants critiques, des structures, des appareils de levage, des systèmes sous pression ou des systèmes de sécurité.",
        "founder": "Créé par Augusto António",
        "choose": "Choisissez une option dans le menu latéral pour commencer.",
    },
}

DENSITIES = {
    "Aço carbono / Carbon steel": 7850,
    "Aço inoxidável / Stainless steel": 8000,
    "Alumínio / Aluminium": 2700,
    "Cobre / Copper": 8960,
    "PVC": 1400,
}

st.sidebar.title("⚙️ ENGINEER AI")
lang = st.sidebar.selectbox("Idioma / Language", list(TEXT.keys()), index=0)
t = TEXT[lang]
page = st.sidebar.radio("Menu", [t["calculator"], t["conversions"], t["guide"]])

st.title("⚙️ ENGINEER AI")
st.subheader(t["tagline"])
st.write(t["intro"])
st.caption(t["founder"])

if page == t["calculator"]:
    st.header(t["calculator"])
    st.markdown("#### " + t["dimensions"])
    c1, c2 = st.columns(2)
    with c1:
        diameter = st.number_input(t["diameter"], min_value=0.1, max_value=2000.0, value=60.0, step=1.0)
        length = st.number_input(t["length"], min_value=0.1, max_value=10000.0, value=100.0, step=1.0)
    with c2:
        wall = st.number_input(t["wall"], min_value=0.1, max_value=500.0, value=5.0, step=0.5)
        material = st.selectbox(t["material"], list(DENSITIES.keys()))

    if st.button(t["calculate"], type="primary", use_container_width=True):
        inner = diameter - 2 * wall
        if inner <= 0 or wall <= 0:
            st.error(t["invalid"])
        else:
            volume_mm3 = math.pi * ((diameter / 2) ** 2 - (inner / 2) ** 2) * length
            volume_cm3 = volume_mm3 / 1000
            density = DENSITIES[material]
            mass_kg = (volume_mm3 / 1_000_000_000) * density
            st.success(t["results"])
            a, b, c = st.columns(3)
            a.metric(t["inner"], f"{inner:.2f} mm")
            b.metric(t["volume"], f"{volume_cm3:,.2f} cm³")
            c.metric(t["mass"], f"{mass_kg:.3f} kg")
            st.caption(f'{t["density"]}: {density:,} kg/m³')
            st.info("Cálculo geométrico simplificado para um tubo cilíndrico oco. Não inclui tolerâncias, soldaduras, acessórios ou perdas de fabrico.")

elif page == t["conversions"]:
    st.header(t["conversion_title"])
    mm_value = st.number_input(t["mm"], min_value=0.0, value=100.0, step=1.0)
    st.metric(t["inch"], f"{mm_value / 25.4:.4f} in")
    inch_value = st.number_input(t["inch"], min_value=0.0, value=1.0, step=0.1)
    st.metric(t["mm"], f"{inch_value * 25.4:.2f} mm")

else:
    st.header(t["guide_title"])
    st.write(t["guide_body"])
    st.subheader(t["about"])
    st.write(t["about_body"])

st.divider()
st.warning(t["disclaimer"])
st.caption("ENGINEER AI · Mechanical Engineering Support")
