import streamlit as st
from local import prob_riesgo, modelo, nivel_riesgo, cronograma_frances, calcular_cuotas

# definir  titulo de la pagina
st.set_page_config(page_title="Formulario de credito")
# titulo dentro de la pagina
st.title("Calculadora de riesgo")
st.caption("El modelo calcula la probabilidad. Si el riesgo NO es Alto, mostramos el cronograma.")
st.markdown("[🌐 Visita nuestra página web](https://www.labdatosperu.org/capacitaciones/machine-learning-con-python)")
st.markdown("[🎥 Enlace a la grabación del taller](https://us06web.zoom.us/clips/share/CnncGQ2ZQwGupnyiQ2_44g)")


salario = st.number_input("Salario mensual",min_value=1000,max_value=10000,step=200,value=2500)
monto = st.number_input("Monto del prestamo",min_value=100,max_value=20000,step=100,value=1200)
plazo = st.number_input("Numero de cuotas",min_value=6,max_value=240,step=3,value=6)

riesgo = prob_riesgo(modelo,salario,monto,plazo)

#st.caption(f"Salario de {salario}, monto {monto} y plazo {plazo}... riesgo {riesgo:.1%}")

if st.button("Calcular"):
    riesgo = prob_riesgo(modelo,salario,monto,plazo)
    nivel = nivel_riesgo(riesgo)
    c1,c2 = st.columns(2)
    c1.metric(f"Nivel de riesgo" ,f"{riesgo:.2%}")
    c2.metric(f"Categoria de riesgo" ,nivel)

    if nivel != "Alto":
        st.caption("Credito Aprobado")
        tabla = cronograma_frances(monto,plazo)
        st.dataframe(tabla,use_container_width=True)
    else:
        st.caption("Credito Denegado")


