import streamlit as st
import pandas as pd


st.set_page_config(page_title="Lionel Messi - Estadísticas", page_icon="⚽", layout="wide")


st.title("🐐 Lionel Messi - Centro de Estadísticas")


st.sidebar.title("🔍 Navegación")
opcion = st.sidebar.selectbox(
    "Selecciona qué información ver:",
    ["🏠 Inicio", "📊 Estadísticas", "🏆 Trofeos", "📈 Evolución", "🌎 Carrera por Equipos", "⚡ Récords"]
)


url = "https://www.transfermarkt.es/lionel-messi/profil/spieler/28003"


def obtener_datos_messi():
    return {
        "nombre": "Lionel Messi",
        "edad": "36 años",
        "posicion": "Delantero",
        "equipo_actual": "Inter Miami CF",
        "valor_mercado": "€30.00m",
        "nacionalidad": "Argentina",
        "altura": "1,70 m",
        "pie": "Izquierdo"
    }


datos_messi = obtener_datos_messi()

if opcion == "🏠 Inicio":
    st.header("🏠 Información General")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
      
        st.image("https://img.a.transfermarkt.technology/portrait/big/28003-1671435885.jpg", 
                caption="Lionel Messi", width=280)
        
    with col2:
        st.subheader("Datos Personales")
        st.write(f"**Nombre:** {datos_messi['nombre']}")
        st.write(f"**Edad:** {datos_messi['edad']}")
        st.write(f"**Posición:** {datos_messi['posicion']}")
        st.write(f"**Equipo Actual:** {datos_messi['equipo_actual']}")
        st.write(f"**Valor de Mercado:** {datos_messi['valor_mercado']}")
        st.write(f"**Nacionalidad:** {datos_messi['nacionalidad']}")
        st.write(f"**Altura:** {datos_messi['altura']}")
        st.write(f"**Pierna Hábil:** {datos_messi['pie']}")
    
    
    st.header("⚡ Estadísticas Rápidas")
    
    col_stat1, col_stat2, col_stat3, col_stat4 = st.columns(4)
    
    with col_stat1:
        st.metric("Goles en Carrera", "821")
        st.caption("Total en clubes y selección")
    
    with col_stat2:
        st.metric("Asistencias", "357")
        st.caption("Récord histórico")
    
    with col_stat3:
        st.metric("Partidos", "1,074")
        st.caption("Total profesional")
    
    with col_stat4:
        st.metric("Títulos", "44")
        st.caption("En toda su carrera")

elif opcion == "📊 Estadísticas":
    st.header("📊 Estadísticas Detalladas")
    
    
    temporada = st.selectbox(
        "Selecciona la temporada:",
        ["2023/2024", "2022/2023", "2021/2022", "2020/2021", "2019/2020"]
    )
    
    
    if temporada == "2023/2024":
        stats = {"Partidos": 41, "Goles": 25, "Asistencias": 19, "Minutos": 3215}
    elif temporada == "2022/2023":
        stats = {"Partidos": 41, "Goles": 21, "Asistencias": 20, "Minutos": 3345}
    elif temporada == "2021/2022":
        stats = {"Partidos": 34, "Goles": 11, "Asistencias": 14, "Minutos": 2890}
    elif temporada == "2020/2021":
        stats = {"Partidos": 47, "Goles": 38, "Asistencias": 14, "Minutos": 3950}
    else:  # 2019/2020
        stats = {"Partidos": 44, "Goles": 31, "Asistencias": 27, "Minutos": 3680}
    

    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Partidos", stats["Partidos"])
    with col2:
        st.metric("Goles", stats["Goles"])
    with col3:
        st.metric("Asistencias", stats["Asistencias"])
    with col4:
        st.metric("Minutos", f"{stats['Minutos']}")
    
    
    st.image("https://www.transfermarkt.es/images/avatars/k_28003_512.jpg", 
             caption=f"Messi en temporada {temporada}", width=300)

elif opcion == "🏆 Trofeos":
    st.header("🏆 Palmarés de Trofeos")
    
   
    col_img, col_content = st.columns([1, 2])
    
    with col_img:
        st.image("https://img.a.transfermarkt.technology/portrait/big/28003-1671435885.jpg",
                caption="Lionel Messi - El más ganador", width=250)
    
    with col_content:
        
        tipo_trofeo = st.radio(
            "Selecciona categoría:",
            ["Todos", "Individuales", "Colectivos", "Selección Argentina"]
        )
    
    if tipo_trofeo == "Todos" or tipo_trofeo == "Individuales":
        st.subheader("🎖️ Trofeos Individuales")
        individuales = [
            "8× Balón de Oro (2009, 2010, 2011, 2012, 2015, 2019, 2021, 2023)",
            "6× Bota de Oro (2010, 2012, 2013, 2017, 2018, 2019)",
            "3× FIFA The Best (2019, 2022, 2023)",
            "1× Mejor Jugador del Mundial (2022)",
            "8× Pichichi de LaLiga",
            "3× Jugador del Año UEFA"
        ]
        for trofeo in individuales:
            st.write(f"• {trofeo}")
    
    if tipo_trofeo == "Todos" or tipo_trofeo == "Colectivos":
        st.subheader("🏅 Trofeos Colectivos con Clubes")
        colectivos = [
            "4× UEFA Champions League",
            "10× LaLiga",
            "7× Copa del Rey",
            "3× Mundial de Clubes",
            "2× Ligue 1",
            "1× Leagues Cup"
        ]
        for trofeo in colectivos:
            st.write(f"• {trofeo}")
    
    if tipo_trofeo == "Todos" or tipo_trofeo == "Selección Argentina":
        st.subheader("🇦🇷 Trofeos con Selección Argentina")
        seleccion = [
            "1× Copa del Mundo (2022)",
            "1× Copa América (2021)",
            "1× Finalissima (2022)",
            "1× Copa Mundial Sub-20 (2005)",
            "1× Medalla de Oro Olímpica (2008)"
        ]
        for trofeo in seleccion:
            st.write(f"• {trofeo}")

elif opcion == "📈 Evolución":
    st.header("📈 Evolución de Carrera")
    
    col_evo_img, col_evo_chart = st.columns([1, 2])
    
    with col_evo_img:
        st.image("https://img.a.transfermarkt.technology/portrait/big/28003-1671435885.jpg",
                caption="Evolución de Messi 2004-2024", width=280)
    
    with col_evo_chart:
        
        temporadas = ['2019/20', '2020/21', '2021/22', '2022/23', '2023/24']
        goles = [31, 38, 11, 21, 25]
        asistencias = [27, 14, 14, 20, 19]
        
        data = {
            'Temporada': temporadas,
            'Goles': goles,
            'Asistencias': asistencias
        }
        
        df = pd.DataFrame(data)
        df = df.set_index('Temporada')
        
        st.subheader("Goles y Asistencias por Temporada")
        st.bar_chart(df)

elif opcion == "🌎 Carrera por Equipos":
    st.header("🌎 Trayectoria por Equipos")
    
    equipo_seleccionado = st.selectbox(
        "Selecciona un equipo:",
        ["Todos", "FC Barcelona", "Paris Saint-Germain", "Inter Miami", "Selección Argentina"]
    )
    
    
    if equipo_seleccionado == "FC Barcelona":
        imagen_equipo = "https://upload.wikimedia.org/wikipedia/en/thumb/4/47/FC_Barcelona_%28crest%29.svg/190px-FC_Barcelona_%28crest%29.svg.png"
    elif equipo_seleccionado == "Paris Saint-Germain":
        imagen_equipo = "https://upload.wikimedia.org/wikipedia/en/thumb/a/a7/Paris_Saint-Germain_F.C..svg/180px-Paris_Saint-Germain_F.C..svg.png"
    elif equipo_seleccionado == "Inter Miami":
        imagen_equipo = "https://upload.wikimedia.org/wikipedia/en/thumb/6/6b/Inter_Miami_CF_logo.svg/180px-Inter_Miami_CF_logo.svg.png"
    else:
        imagen_equipo = "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Flag_of_Argentina.svg/200px-Flag_of_Argentina.svg.png"
    
    col_equipo_img, col_equipo_data = st.columns([1, 2])
    
    with col_equipo_img:
        st.image(imagen_equipo, caption=equipo_seleccionado, width=150)
        
        st.image("https://img.a.transfermarkt.technology/portrait/big/28003-1671435885.jpg",
                caption="Lionel Messi", width=200)
    
    with col_equipo_data:
        equipos_data = {
            "FC Barcelona": {
                "periodo": "2004-2021",
                "partidos": 778,
                "goles": 672,
                "asistencias": 268,
                "títulos": 35
            },
            "Paris Saint-Germain": {
                "periodo": "2021-2023",
                "partidos": 75,
                "goles": 32,
                "asistencias": 34,
                "títulos": 3
            },
            "Inter Miami": {
                "periodo": "2023-Presente",
                "partidos": 41,
                "goles": 25,
                "asistencias": 19,
                "títulos": 1
            },
            "Selección Argentina": {
                "periodo": "2005-Presente",
                "partidos": 180,
                "goles": 106,
                "asistencias": 56,
                "títulos": 5
            }
        }
        
        if equipo_seleccionado == "Todos":
            for equipo, datos in equipos_data.items():
                with st.expander(f"🏟️ {equipo}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Periodo:** {datos['periodo']}")
                        st.write(f"**Partidos:** {datos['partidos']}")
                        st.write(f"**Goles:** {datos['goles']}")
                    with col2:
                        st.write(f"**Asistencias:** {datos['asistencias']}")
                        st.write(f"**Títulos:** {datos['títulos']}")
        else:
            datos = equipos_data[equipo_seleccionado]
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Partidos", datos['partidos'])
                st.metric("Goles", datos['goles'])
            with col2:
                st.metric("Asistencias", datos['asistencias'])
                st.metric("Títulos", datos['títulos'])
            st.write(f"**Periodo:** {datos['periodo']}")

elif opcion == "⚡ Récords":
    st.header("⚡ Récords y Logros Históricos")
    
    col_records_img, col_records_content = st.columns([1, 2])
    
    with col_records_img:
        st.image("https://img.a.transfermarkt.technology/portrait/big/28003-1671435885.jpg",
                caption="Lionel Messi - Poseedor de múltiples récords", width=280)
    
    with col_records_content:
        categoria_record = st.selectbox(
            "Selecciona categoría de récords:",
            ["Todos", "Goleador", "Asistencias", "Trofeos", "Mundiales"]
        )
    
    records = {
        "Goleador": [
            "Máximo goleador del Barcelona (672 goles)",
            "Máximo goleador en un año natural (91 goles en 2012)",
            "Máximo goleador de selecciones sudamericanas (106 goles)",
            "Máximo goleador de LaLiga en un año (50 goles en 2012)"
        ],
        "Asistencias": [
            "Máximo asistente en la historia de LaLiga",
            "Récord de asistencias en una temporada de LaLiga (21)",
            "Más asistencias en partidos de Champions League"
        ],
        "Trofeos": [
            "Jugador con más Balones de Oro (8)",
            "Único jugador en ganar Balón de Oro, Bota de Oro y Mundial mismo año",
            "Jugador con más trofeos individuales en la historia"
        ],
        "Mundiales": [
            "Único jugador en dar asistencia en 5 Mundiales diferentes",
            "Jugador con más partidos en Mundiales (26)",
            "Jugador con más minutos en Mundiales (2314)"
        ]
    }
    
    if categoria_record == "Todos":
        for categoria, lista_records in records.items():
            st.subheader(f"📝 {categoria}")
            for record in lista_records:
                st.write(f"• {record}")
    else:
        st.subheader(f"📝 Récords de {categoria_record}")
        for record in records[categoria_record]:
            st.write(f"• {record}")

# Footer
st.markdown("---")
st.markdown("**🔗 Fuente:** [Transfermarkt - Lionel Messi](https://www.transfermarkt.es/lionel-messi/profil/spieler/28003)")
st.caption("App creada con Streamlit - Datos actualizados 2024")

