import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="SubliLaser Pro",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.main-header {font-size: 2.2rem; font-weight: 800; color: #1a1a2e;}
.sub-header {font-size: 1.05rem; color: #666; margin-bottom: 1.2rem;}
.card {background: #f8f9fa; padding: 1.2rem; border-radius: 10px; border-left: 5px solid #e94560; margin-bottom: 1rem;}
.success-box {background: #d4edda; padding: 1rem; border-radius: 8px; border-left: 4px solid #28a745;}
.warning-box {background: #fff3cd; padding: 1rem; border-radius: 8px; border-left: 4px solid #ffc107;}
.info-box {background: #d1ecf1; padding: 1rem; border-radius: 8px; border-left: 4px solid #17a2b8;}
.stButton>button {width: 100%; border-radius: 8px; height: 2.8rem; font-weight: 600;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🔥 SubliLaser Pro")
    st.caption("Sublimacion + Laser | Mexico")
    st.markdown("---")
    menu = st.radio(
        "Menu",
        [
            "Inicio y Plan",
            "Ideas de Productos",
            "Cotizador",
            "Publicidad",
            "Propuestas",
            "Guia Tecnica",
            "Proveedores MX",
            "Estrategia"
        ],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.caption("Version 1.0 · Principiantes")

if menu == "Inicio y Plan":
    st.markdown('<p class="main-header">🔥 SubliLaser Pro</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Asistente para sublimacion y grabado laser en Mexico</p>', unsafe_allow_html=True)

    st.subheader("Plan de Arranque 30-60-90 dias")

    tab1, tab2, tab3 = st.tabs(["Dias 1-30", "Dias 31-60", "Dias 61-90"])

    with tab1:
        st.markdown("""
        **Mes 1 - Fundamentos**
        - Organiza tu espacio de trabajo
        - Practica con 5-10 productos de prueba
        - Elige solo 3 productos principales
        - Abre Instagram + WhatsApp Business
        
        **Productos recomendados para empezar:**
        1. Tazas personalizadas
        2. Playeras
        3. Llaveros de madera (laser)
        4. Termos
        5. Cuadros de madera
        """)

    with tab2:
        st.markdown("""
        **Mes 2 - Primeras ventas**
        - Publica todos los dias
        - Ofrece a amigos y familia
        - Pide reseñas y fotos
        - Crea combos (taza + playera + llavero)
        - Aprende a cotizar rapido
        """)

    with tab3:
        st.markdown("""
        **Mes 3 - Crecer**
        - Prueba anuncios pequenos en Facebook/Instagram
        - Busca clientes: escuelas, gimnasios, negocios
        - Mejora el empaque
        - Considera Mercado Libre
        """)

    st.markdown("---")
    st.markdown("""
    <div class="warning-box">
    <b>Errores comunes:</b><br>
    1. Querer hacer de todo desde el dia 1<br>
    2. No calcular bien los costos<br>
    3. Poner precios demasiado bajos<br>
    4. No mostrar el proceso de elaboracion
    </div>
    """, unsafe_allow_html=True)

elif menu == "Ideas de Productos":
    st.markdown('<p class="main-header">Ideas de Productos</p>', unsafe_allow_html=True)

    categoria = st.selectbox("Categoria", [
        "Regalos personalizados",
        "Empresarial / Corporativo",
        "Eventos (bodas, XV, baby shower)",
        "Escuelas y deportes",
        "Hogar y decoracion",
        "Temporada"
    ])

    if st.button("Generar Ideas", type="primary"):
        st.markdown("---")
        if categoria == "Regalos personalizados":
            st.markdown("""
            <div class="card">
            <b>Ideas fuertes:</b><br><br>
            • Combo Pareja: 2 tazas + 2 playeras + llavero → $650-850<br>
            • Kit Mama: Taza + termo + cuadro de madera → $550-750<br>
            • Regalo para el: Termo + llavero + playera → $480-650<br>
            • Llaveros de madera con foto → $80-120 c/u<br>
            • Cajas de madera grabadas
            </div>
            """, unsafe_allow_html=True)
        elif categoria == "Empresarial / Corporativo":
            st.markdown("""
            <div class="card">
            <b>Ideas corporativas:</b><br><br>
            • Playeras y polos con logo<br>
            • Termos y tazas empresariales<br>
            • Llaveros y gafetes<br>
            • Reconocimientos / placas de madera<br>
            • Kits de bienvenida para empleados
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="card">
            Combina sublimacion + laser siempre que puedas.
            Eso te diferencia de la competencia.
            </div>
            """, unsafe_allow_html=True)

elif menu == "Cotizador":
    st.markdown('<p class="main-header">Cotizador de Precios</p>', unsafe_allow_html=True)
    st.info("Ajusta los costos segun tus proveedores reales.")

    tipo = st.selectbox("Producto", [
        "Playera (sublimacion)",
        "Taza de ceramica",
        "Termo / Botella",
        "Llavero de madera (laser)",
        "Llavero de acrilico",
        "Cuadro de madera",
        "Otro"
    ])

    col1, col2 = st.columns(2)
    with col1:
        cantidad = st.number_input("Cantidad", min_value=1, value=1)
        costo_insumo = st.number_input("Costo insumo vacio (MXN)", min_value=0.0, value=45.0, step=5.0)
    with col2:
        costo_extra = st.number_input("Costo extra (tinta/tiempo)", min_value=0.0, value=15.0, step=5.0)
        costo_empaque = st.number_input("Costo empaque", min_value=0.0, value=8.0, step=1.0)

    margen = st.slider("Margen de ganancia (%)", 30, 150, 70)

    costo_unitario = costo_insumo + costo_extra + costo_empaque
    precio_venta = costo_unitario * (1 + margen / 100)
    ganancia = precio_venta - costo_unitario

    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    c1.metric("Costo unitario", f"${costo_unitario:,.2f}")
    c2.metric("Precio de venta", f"${precio_venta:,.2f}")
    c3.metric("Ganancia por pieza", f"${ganancia:,.2f}")

    total_venta = precio_venta * cantidad
    total_ganancia = ganancia * cantidad

    st.markdown(f"""
    <div class="success-box">
    <b>Resumen ({cantidad} piezas):</b><br>
    Total venta: <b>${total_venta:,.2f} MXN</b><br>
    Ganancia estimada: <b>${total_ganancia:,.2f} MXN</b>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    cliente = st.text_input("Nombre del cliente", "Cliente")
    mensaje = f"""Hola {cliente}, buen dia.

Te comparto la cotizacion:

• Producto: {tipo}
• Cantidad: {cantidad}
• Precio unitario: ${precio_venta:,.2f} MXN
• Total: ${total_venta:,.2f} MXN

Incluye personalizacion y empaque basico.
Anticipo del 50% para iniciar.

Quedo atento."""
    st.text_area("Mensaje listo para enviar:", mensaje, height=200)

elif menu == "Publicidad":
    st.markdown('<p class="main-header">Generador de Publicidad</p>', unsafe_allow_html=True)

    plataforma = st.selectbox("Plataforma", ["Instagram / Facebook", "WhatsApp"])
    producto = st.text_input("Producto a promocionar", "Tazas personalizadas")

    if st.button("Generar texto", type="primary"):
        st.markdown("---")
        if plataforma == "Instagram / Facebook":
            st.markdown(f"""
            <div class="card">
            ¿Buscas el regalo perfecto? 🎁<br><br>
            Nuestras <b>{producto}</b> estan hechas con dedicacion.<br><br>
            ✅ Personalizadas a tu gusto<br>
            ✅ Alta calidad<br>
            ✅ Entrega local<br><br>
            Escríbenos al DM o WhatsApp<br>
            #Personalizados #Sublimacion #Regalos
            </div>
            """, unsafe_allow_html=True)
        else:
            st.code(f"""Hola 👋

Te comparto nuestros {producto} personalizados.

Puedo hacerlos con el diseño o foto que tu quieras.

¿Te gustaria ver ejemplos o cotizar?

Quedo al pendiente.""")

elif menu == "Propuestas":
    st.markdown('<p class="main-header">Propuestas Comerciales</p>', unsafe_allow_html=True)

    empresa = st.text_input("Empresa / Cliente", "Empresa Ejemplo")
    contacto = st.text_input("Contacto", "Lic. Garcia")
    detalle = st.text_area("Productos o servicio", "50 playeras sublimadas + 50 llaveros de madera")
    total = st.number_input("Monto total (MXN)", min_value=0.0, value=8500.0, step=100.0)

    if st.button("Generar Propuesta", type="primary"):
        propuesta = f"""PROPUESTA COMERCIAL
Fecha: {datetime.now().strftime('%d/%m/%Y')}

Cliente: {empresa}
Atencion: {contacto}

Estimado/a {contacto}:

Le enviamos nuestra propuesta:

DESCRIPCION:
{detalle}

INVERSION TOTAL: ${total:,.2f} MXN

Condiciones:
• Anticipo del 50% para iniciar
• Resto contra entrega
• Validez: 15 dias

Incluye diseño, personalizacion y empaque.

Atentamente,
[Tu Nombre]
WhatsApp: [Tu numero]"""
        st.text_area("Propuesta lista:", propuesta, height=380)

elif menu == "Guia Tecnica":
    st.markdown('<p class="main-header">Guia Tecnica</p>', unsafe_allow_html=True)

    t1, t2, t3 = st.tabs(["Sublimacion", "Laser", "Problemas"])

    with t1:
        st.markdown("""
        **Temperaturas aproximadas:**
        - Playeras: 180-200°C · 45-60 segundos
        - Tazas: 180-190°C · 180-240 segundos
        
        **Consejos:**
        - Usa tela con alto poliester (minimo 65%)
        - Presion firme
        - Deja enfriar antes de quitar el papel
        """)

    with t2:
        st.markdown("""
        **Materiales comunes:**
        - Madera (MDF, pino, bambu)
        - Acrilico
        - Carton
        - Cuero
        
        **Consejos de seguridad:**
        - Nunca dejes el laser solo
        - Limpia el lente regularmente
        - Ten extintor cerca
        """)

    with t3:
        st.table({
            "Problema": ["Colores opacos", "Papel se pega", "Grabado muy claro", "Bordes quemados"],
            "Solucion": ["Sube temperatura o tiempo", "Reduce temperatura", "Aumenta potencia", "Reduce potencia"]
        })

elif menu == "Proveedores MX":
    st.markdown('<p class="main-header">Proveedores Mexico</p>', unsafe_allow_html=True)
    st.markdown("""
    **Insumos de sublimacion:**
    - Papel y tinta de sublimacion
    - Playeras y textiles mayoreo
    - Tazas, termos, mousepads
    
    **Materiales para laser:**
    - MDF y maderas
    - Acrilico
    - Mercado Libre tiene mucho surtido
    
    **Aprendizaje:**
    - Grupos de Facebook: Sublimacion Mexico, Grabado Laser Mexico
    - YouTube y TikTok de creadores mexicanos
    """)

elif menu == "Estrategia":
    st.markdown('<p class="main-header">Estrategia de Mercado</p>', unsafe_allow_html=True)
    st.markdown("""
    **Como conseguir clientes:**
    
    1. Empieza con tu circulo cercano
    2. Publica proceso todos los dias (el laser vende mucho)
    3. Busca escuelas, gimnasios y negocios locales
    4. Usa Facebook Marketplace
    5. Cuida mucho el empaque
    
    **Reto primeros 15 dias:**
    - Define 3 productos estrella
    - Saca buenas fotos
    - Publica diario
    - Escribe a 20 personas
    - Pide reseña a cada cliente
    """)

st.markdown("---")
st.caption("SubliLaser Pro · Hecho para emprendedores en Mexico")
