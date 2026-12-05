
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Configuración de la página
st.set_page_config(
    page_title="Análisis de rotación laboral",
    page_icon="📊",
    layout="wide"
)

# Carga del conjunto de datos
@st.cache_data
def cargar_datos():
    return pd.read_csv("dataset.csv")

df = cargar_datos()

# Título y presentación
st.title("Análisis de rotación laboral en IBM HR Analytics")

st.subheader("Employee Attrition & Performance")

st.write(
    "Dashboard interactivo que permite explorar las características "
    "de los empleados e identificar aspectos relacionados con "
    "la rotación laboral en la empresa."
)

st.caption(
    "Fuente: IBM HR Analytics Employee Attrition & Performance"
)

# Barra lateral de filtros
with st.sidebar:
    st.header("Filtros de exploración")

    departamentos = ["Todos"] + sorted(
        df["Department"].dropna().unique().tolist()
    )

    departamento_seleccionado = st.selectbox(
        "Seleccionar departamento:",
        departamentos
    )

    edad_min = int(df["Age"].min())
    edad_max = int(df["Age"].max())

    rango_edad = st.slider(
        "Seleccionar rango de edad:",
        min_value=edad_min,
        max_value=edad_max,
        value=(edad_min, edad_max)
    )

# Aplicación de los filtros
df_filtrado = df.copy()

if departamento_seleccionado != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["Department"] == departamento_seleccionado
    ]

df_filtrado = df_filtrado[
    df_filtrado["Age"].between(
        rango_edad[0],
        rango_edad[1]
    )
]

# Organización del dashboard mediante pestañas
tab1, tab2, tab3, tab4 = st.tabs([
    "Exploración de datos",
    "Visualizaciones",
    "Validación estadística",
    "Hallazgos"
])

# PESTAÑA 1: EXPLORACIÓN DE DATOS
with tab1:

    st.header("Exploración de datos")

    st.write(
        "Consulta la información de los empleados "
        "según los filtros seleccionados."
    )

    if df_filtrado.empty:
        st.warning("No hay registros para los filtros seleccionados.")

    else:
        # Cálculo de indicadores
        cantidad_empleados = len(df_filtrado)
        ingreso_promedio = df_filtrado["MonthlyIncome"].mean()
        desviacion_ingresos = df_filtrado["MonthlyIncome"].std()

        # Presentación de métricas
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Cantidad de empleados",
            f"{cantidad_empleados:,}"
        )

        col2.metric(
            "Ingreso mensual promedio",
            f"${ingreso_promedio:,.2f}"
        )

        col3.metric(
            "Desviación estándar de ingresos",
            f"${desviacion_ingresos:,.2f}"
        )

        # Tabla de datos
        st.subheader("Información de los empleados")

        st.dataframe(
            df_filtrado,
            use_container_width=True
        )

# PESTAÑA 2: VISUALIZACIONES
with tab2:

    st.header("Visualizaciones del análisis exploratorio")

    if df_filtrado.empty:
        st.warning("No hay registros para generar los gráficos.")

    else:
        # Gráfico 1: empleados por departamento
        st.subheader("Cantidad de empleados por departamento")

        fig1, ax1 = plt.subplots(figsize=(8, 4))

        conteo_departamentos = (
            df_filtrado["Department"].value_counts()
        )

        sns.barplot(
            x=conteo_departamentos.index,
            y=conteo_departamentos.values,
            ax=ax1
        )

        ax1.set_xlabel("Departamento")
        ax1.set_ylabel("Cantidad de empleados")
        ax1.set_title("Distribución de empleados por departamento")

        plt.xticks(rotation=15)
        plt.tight_layout()
        st.pyplot(fig1)
        plt.close(fig1)

        # Gráfico 2: ingresos mensuales según rotación laboral
        st.subheader("Ingresos mensuales según rotación laboral")

        fig2, ax2 = plt.subplots(figsize=(8, 4))

        sns.boxplot(
            data=df_filtrado,
            x="Attrition",
            y="MonthlyIncome",
            ax=ax2
        )

        ax2.set_xlabel("¿El empleado dejó la empresa?")
        ax2.set_ylabel("Ingreso mensual")
        ax2.set_title("Distribución de ingresos de los empleados")

        plt.tight_layout()
        st.pyplot(fig2)
        plt.close(fig2)

        # Gráfico 3: distribución de la rotación laboral
        st.subheader("Porcentaje de empleados según rotación laboral")

        conteo_rotacion = df_filtrado["Attrition"].value_counts()

        fig3, ax3 = plt.subplots(figsize=(6, 4))

        ax3.pie(
            conteo_rotacion.values,
            labels=conteo_rotacion.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax3.set_title("Distribución de la rotación laboral")
        ax3.axis("equal")

        st.pyplot(fig3)
        plt.close(fig3)

# PESTAÑA 3: VALIDACIÓN ESTADÍSTICA
with tab3:

    st.header("Validación estadística")

    st.write(
        "Comparación de la edad promedio de los empleados "
        "que permanecen en la empresa y quienes se retiran."
    )

    # Separación de los grupos
    edad_permanece = df[df["Attrition"] == "No"]["Age"]
    edad_se_retira = df[df["Attrition"] == "Yes"]["Age"]

    # Prueba t de Welch
    resultado_t = stats.ttest_ind(
        edad_permanece,
        edad_se_retira,
        equal_var=False
    )

    # Resultados de la prueba
    col1, col2 = st.columns(2)

    col1.metric(
        "Edad promedio: permanecen",
        f"{edad_permanece.mean():.2f} años"
    )

    col2.metric(
        "Edad promedio: se retiran",
        f"{edad_se_retira.mean():.2f} años"
    )

    st.write("Estadístico t:", round(resultado_t.statistic, 3))
    st.write("Valor p:", f"{resultado_t.pvalue:.10f}")

    # Interpretación en lenguaje sencillo
    if resultado_t.pvalue < 0.05:

        st.success(
            "Interpretación: los resultados muestran una diferencia "
            "estadísticamente significativa entre la edad promedio "
            "de los empleados que permanecen y los que se retiran. "
            "En este conjunto de datos, quienes se retiraron tienen "
            "una edad promedio menor."
        )

    else:

        st.info(
            "Interpretación: no se encontró evidencia estadística "
            "suficiente para afirmar que existe una diferencia "
            "entre las edades promedio de los dos grupos."
        )

    st.caption(
        "Esta prueba utiliza el conjunto de datos completo y conserva "
        "los resultados obtenidos en la Tarea 3. Por ello, sus valores "
        "no cambian al modificar los filtros del dashboard."
    )

# PESTAÑA 4: HALLAZGOS
with tab4:

    st.header("Hallazgos y recomendaciones")

    st.markdown("""
    ### ¿Qué analicé?

    Se analizaron 1.470 registros de empleados del conjunto de datos
    IBM HR Analytics Employee Attrition & Performance. La información
    incluye características como edad, departamento, ingresos mensuales,
    experiencia laboral y permanencia en la empresa. El propósito fue
    comprender algunos aspectos relacionados con la rotación laboral.

    ### ¿Qué encontré?

    Se identificó que el 16,1 % de los empleados dejó la empresa,
    mientras que el 83,9 % permaneció. También se encontró que la edad
    promedio de quienes se retiraron fue de 33,61 años, frente a
    37,56 años de quienes permanecieron.

    La correlación entre el nivel del cargo y los ingresos mensuales
es positiva y muy fuerte, con un valor de 0.9503. Esto indica que,
en general, los empleados que ocupan cargos de mayor nivel también
presentan ingresos mensuales más altos. Esta relación permite
reconocer la conexión entre la jerarquía organizacional y la
remuneración.

    ### ¿Qué significa?

    Los resultados muestran que existen diferencias entre los empleados
    que permanecen en la organización y quienes se retiran. La menor
    edad promedio del grupo que se retiró señala la importancia de
    examinar las condiciones laborales y las oportunidades de desarrollo
    para los trabajadores.

    La relación entre el nivel del cargo y los ingresos también refleja
    que la remuneración está estrechamente asociada con la posición
    ocupada en la organización. Sin embargo, estos resultados no
    demuestran que una variable sea la causa de la otra.

    ### ¿Qué se recomienda?

    Se recomienda profundizar en las razones de salida de los empleados,
    fortalecer las oportunidades de crecimiento profesional y revisar
    las condiciones laborales que pueden influir en la permanencia
    del talento humano.

    Asimismo, es conveniente realizar un seguimiento periódico de los
    indicadores de rotación para identificar cambios y apoyar las
    decisiones de gestión del personal.
    """)


    # Primera visualización: edad promedio según rotación laboral
    st.subheader("Edad promedio según permanencia en la empresa")

    edad_rotacion = df.groupby("Attrition")["Age"].mean().reindex(["No", "Yes"])

    fig4, ax4 = plt.subplots(figsize=(8, 4))

    sns.barplot(
        x=edad_rotacion.index,
        y=edad_rotacion.values,
        ax=ax4
    )

    ax4.set_xticklabels(["Permanecen", "Se retiran"])
    ax4.set_xlabel("Situación laboral")
    ax4.set_ylabel("Edad promedio (años)")
    ax4.set_title("Comparación de la edad promedio de los empleados")

    plt.tight_layout()
    st.pyplot(fig4)
    plt.close(fig4)

    # Segunda visualización: ingresos según nivel del cargo
    st.subheader("Ingresos mensuales según nivel del cargo")

    fig5, ax5 = plt.subplots(figsize=(8, 4))

    sns.boxplot(
        data=df,
        x="JobLevel",
        y="MonthlyIncome",
        ax=ax5
    )

    ax5.set_xlabel("Nivel del cargo")
    ax5.set_ylabel("Ingreso mensual")
    ax5.set_title("Distribución de ingresos según nivel laboral")

    plt.tight_layout()
    st.pyplot(fig5)
    plt.close(fig5)

    st.info(
        "Los resultados corresponden al conjunto de datos analizado "
        "y deben interpretarse como información de apoyo para la "
        "toma de decisiones, no como una explicación definitiva "
        "de las causas de rotación."
    )
