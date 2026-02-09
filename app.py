import streamlit as st

# 1. Configuración de la página
st.set_page_config(page_title="Calculadora de Rebajas", page_icon="💸")

# Título y Descripción
st.title("🛍️ Calculadora de Rebajas")
st.markdown("Introduce el precio y el descuento para calcular el precio final.")
st.write("---")

# 2. Entrada de Datos (Barra Lateral)
st.sidebar.header("Datos del Producto")
precio = st.sidebar.number_input("Precio original (€)", min_value=0.0, max_value=10000.0, value=100.0)
descuento = st.sidebar.slider("Descuento (%)", 0, 100, 20)

# 3. Botón de Cálculo y Lógica
if st.button("Calcular precio final"):
    
    # Cálculos
    ahorro = precio * descuento / 100
    precio_final = precio - ahorro

    # 4. Mostrar Resultados con Diseño
    col1, col2 = st.columns(2)

    with col1:
        st.metric(label="💰 Precio final", value=f"{precio_final:.2f} €")

    with col2:
        st.metric(label="💸 Ahorras", value=f"{ahorro:.2f} €")

        if descuento >= 50:
            st.success("🔥 ¡Menuda ganga!")
            st.balloons()
        elif descuento >= 20:
            st.info("👍 Buen descuento")
        else:
            st.warning("🤔 Descuento pequeño")

    # Extra: Mostrar la fórmula usada
    st.write("---")
    st.info("Fórmula matemática utilizada:")
    st.latex(r''' Precio\ final = Precio - (Precio \times \frac{descuento}{100}) ''')
