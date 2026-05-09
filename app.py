import streamlit as st
import pandas as pd

# Configuración de página
st.set_page_config(page_title="SAJHO | Serrano", layout="wide")

# --- ESTILOS CSS FINALES (REDES SOCIALES Y MEJORAS) ---
st.markdown("""
    <style>
    @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css');
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@200;400&family=Playfair+Display:ital,wght@0,700;1,700&display=swap');

    .stApp { background-color: #050505; }
    
    /* Títulos y fuentes */
    .hero-title {
        font-family: 'Playfair Display', serif;
        color: #D4AF37;
        font-size: clamp(50px, 10vw, 100px);
        text-align: center;
        margin-bottom: 0px;
    }

    /* Navegación */
    div.stButton > button {
        background-color: transparent;
        color: #888;
        border: none;
        font-family: 'Inter', sans-serif;
        letter-spacing: 4px;
        font-size: 10px;
        transition: 0.4s;
    }
    div.stButton > button:hover { color: #D4AF37 !important; }

    /* Footer y Redes Sociales */
    .footer {
        margin-top: 100px;
        padding: 50px;
        border-top: 0.5px solid #222;
        text-align: center;
    }
    .social-icons a {
        color: #D4AF37;
        font-size: 25px;
        margin: 0 20px;
        text-decoration: none;
        transition: 0.3s;
    }
    .social-icons a:hover { color: white; }
    
    .dish-container {
        border-bottom: 0.5px solid #222;
        padding: 15px 0;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# --- LÓGICA DE NAVEGACIÓN ---
if 'pagina' not in st.session_state:
    st.session_state.pagina = 'inicio'

def navegar(destino):
    st.session_state.pagina = destino

# --- BARRA DE NAVEGACIÓN ---
st.write("##")
c_nav = st.columns([1, 1, 1, 1, 1, 1])
botones = ["HOME", "SOMOS SAJHO", "CARTA", "RESERVAS", "UBICACIÓN", "CONTACTO"]
paginas = ["inicio", "somos", "carta", "reservas", "mapa", "contacto"]

for i, boton in enumerate(botones):
    with c_nav[i]:
        if st.button(boton): navegar(paginas[i])

st.markdown("<hr style='margin:0; border-color:#111;'>", unsafe_allow_html=True)

# --- CONTENIDO ---

if st.session_state.pagina == 'inicio':
    st.markdown('<h1 class="hero-title">SAJHO</h1>', unsafe_allow_html=True)
    st.markdown('<p style="color:white; text-align:center; letter-spacing:12px; opacity:0.6;">SERRANO • MADRID</p>', unsafe_allow_html=True)
    st.write("##")
    # Imagen de portada impactante
    st.image("https://images.unsplash.com/photo-1579751626657-72bc17010498?q=80&w=2000", use_container_width=True)

elif st.session_state.pagina == 'somos':
    st.markdown('<h2 style="color:#D4AF37; font-family:Playfair Display; text-align:center; font-size:45px;">SOMOS SAJHO</h2>', unsafe_allow_html=True)
    col_s1, col_s2 = st.columns([1, 1.5])
    with col_s1:
        st.image("https://images.unsplash.com/photo-1555396273-367ea4eb4db5?q=80&w=800")
    with col_s2:
        st.markdown("""
            <div style="color: white; font-family: 'Inter', sans-serif; padding-top: 20px;">
                <p style="font-size: 18px; line-height: 1.8; opacity: 0.9;">
                    En el corazón del Barrio de Salamanca, <strong>SAJHO</strong> redefine la experiencia de la pizza de autor. 
                    Nuestra filosofía se basa en el respeto absoluto por el tiempo y el producto: masas de fermentación lenta (72 horas) 
                    e ingredientes seleccionados de los mejores proveedores artesanos de Italia y España.
                </p>
                <p style="font-size: 18px; line-height: 1.8; opacity: 0.9;">
                    No buscamos solo alimentar, sino crear un momento de exclusividad donde el lujo se encuentra en la simplicidad perfecta de una masa alveolada y crujiente.
                </p>
            </div>
        """, unsafe_allow_html=True)

elif st.session_state.pagina == 'carta':
    st.markdown('<h2 style="color:#D4AF37; font-family:Playfair Display; text-align:center; font-size:45px;">LA CARTA</h2>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
            <div class="dish-container"><strong>TRUFA Y MÁRMOL</strong> - 28€<br><small>Crema de boletus, trufa negra fresca y mozzarella di bufala.</small></div>
            <div class="dish-container"><strong>SAJHO GOLD</strong> - 35€<br><small>Nuestra masa secreta con jamón de bellota y perlas de aceite.</small></div>
        """, unsafe_allow_html=True)
        st.image("https://images.unsplash.com/photo-1513104890138-7c749659a591?q=80&w=600")
    with col2:
        st.image("https://images.unsplash.com/photo-1604382354936-07c5d9983bd3?q=80&w=600")
        st.markdown("""
            <div class="dish-container"><strong>IBÉRICA SERRANO</strong> - 24€<br><small>Tomate San Marzano, lascas de manchego y rúcula selvática.</small></div>
            <div class="dish-container"><strong>BURRATA SUPREME</strong> - 22€<br><small>Corazón de burrata, pistacho tostado y mortadela Bologna.</small></div>
        """, unsafe_allow_html=True)

elif st.session_state.pagina == 'reservas':
    st.markdown('<h2 style="color:#D4AF37; font-family:Playfair Display; text-align:center; font-size:45px;">RESERVAS</h2>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 1.2, 1])
    with c2:
        st.markdown("<p style='color: white; text-align: center;'>Solicite su mesa en la exclusiva zona de Serrano.</p>", unsafe_allow_html=True)
        with st.form("reserva_premium"):
            nombre = st.text_input("NOMBRE COMPLETO")
            email = st.text_input("EMAIL DE CONTACTO")
            fecha = st.date_input("FECHA")
            comensales = st.number_input("Nº DE PERSONAS", min_value=1, max_value=10)
            submit = st.form_submit_button("SOLICITAR DISPONIBILIDAD")
            if submit:
                st.success("Solicitud enviada. Le contactaremos en breve para confirmar su reserva.")

elif st.session_state.pagina == 'mapa':
    st.markdown('<h2 style="color:#D4AF37; font-family:Playfair Display; text-align:center; font-size:45px;">UBICACIÓN</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color:white; text-align:center;">Calle de Serrano, 142, 28006 Madrid</p>', unsafe_allow_html=True)
    # Mapa centrado en la dirección inventada
    map_data = pd.DataFrame({'lat': [40.4345], 'lon': [-3.6888]})
    st.map(map_data)

elif st.session_state.pagina == 'contacto':
    st.markdown('<h2 style="color:#D4AF37; font-family:Playfair Display; text-align:center; font-size:45px;">CONTACTO</h2>', unsafe_allow_html=True)
    st.markdown("<p style='color: white; text-align: center; font-size: 20px;'>Para eventos privados o consultas:</p>", unsafe_allow_html=True)
    st.markdown("<h3 style='color: #D4AF37; text-align: center;'>+34 910 000 000</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color: white; text-align: center;'>info@sajho.com</p>", unsafe_allow_html=True)

# --- FOOTER CON REDES SOCIALES (ESTÁTICO) ---
st.markdown(f"""
    <div class="footer">
        <div class="social-icons">
            <a href="https://wa.me/34000000000" target="_blank"><i class="fab fa-whatsapp"></i></a>
            <a href="#" target="_blank"><i class="fab fa-instagram"></i></a>
            <a href="#" target="_blank"><i class="fab fa-tiktok"></i></a>
        </div>
        <p style="color: #444; font-size: 10px; margin-top: 20px; letter-spacing: 2px;">
            SAJHO © 2026 | BARRIO DE SALAMANCA | EXPERIENCIA PRIVADA
        </p>
    </div>
    """, unsafe_allow_html=True)