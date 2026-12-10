import streamlit as st
from datetime import datetime

st.set_page_config(
 page_title="SubliLáser Pro | Asistente de Negocio",
 page_icon="🔥",
 layout="wide",
 initial_sidebar_state="expanded"
)

st.markdown("""
<style>
 .main-header {
 font-size: 2.4rem;
 font-weight: 800;
 color: #1a1a2e;
 margin-bottom: 0.2rem;
 }
 .sub-header {
 font-size: 1.1rem;
 color: #666;
 margin-bottom: 1.5rem;
 }
 .card {
 background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
 padding: 1.5rem;
 border-radius: 12px;
 border-left: 5px solid #e94560;
 margin-bottom: 1rem;
 }
 .success-box {
 background: #d4edda;
 padding: 1rem;
 border-radius: 8px;
 border-left: 4px solid #28a745;
 }
 .info-box {
 background: #d1ecf1;
 padding: 1rem;
 border-radius: 8px;
 border-left: 4px solid #17a2b8;
 }
 .warning-box {
 background: #fff3cd;
 padding: 1rem;
 border-radius: 8px;
 border-left: 4px solid #ffc107;
 }
 .stButton>button {
 width: 100%;
 border-radius: 8px;
 height: 3rem;
 font-weight: 600;
 }
 div[data-testid="stSidebar"] {
 background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
 }
 div[data-testid="stSidebar"] * {
 color: #eee !important;
 }
 .metric-card {
 background: white;
 padding: 1.2rem;
 border-radius: 10px;
 box-shadow: 0 2px 8px rgba(0,0,0,0.08);
 text-align: center;
 }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
 st.markdown("## 🔥 SubliLáser Pro")
 st.caption("Asistente completo para sublimación + láser")
 st.markdown("---")
 
 menu = st.radio(
 "Navegación",
 [
 "🏠 Inicio y Plan de Arranque",
 "💡 Ideas de Productos",
 "💰 Cotizador de Precios",
 "📢 Publicidad y Textos",
 "📄 Propuestas Comerciales",
 "🛠️ Guía Técnica",
 "📦 Proveedores México",
 "🚀 Estrategia de Mercado"
 ],
 label_visibility="collapsed"
 )
 
 st.markdown("---")
 st.markdown("### 🇲🇽 Hecho para México")
 st.caption("Versión 1.0 · Principiantes")
 st.caption(f"© {datetime.now().year}")

if menu == "🏠 Inicio y Plan de Arranque":
 st.markdown('<p class="main-header">🔥 SubliLáser Pro</p>', unsafe_allow_html=True)
 st.markdown('<p class="sub-header">Tu asistente completo para empezar y crecer en sublimación + grabado láser en México</p>', unsafe_allow_html=True)
 
 col1, col2, col3 = st.columns(3)
 with col1:
 st.markdown('<div class="metric-card"><h3>🎯</h3><p>Enfocado en principiantes</p></div>', unsafe_allow_html=True)
 with col2:
 st.markdown('<div class="metric-card"><h3>🇲🇽</h3><p>Adaptado a México</p></div>', unsafe_allow_html=True)
 with col3:
 st.markdown('<div class="metric-card"><h3>⚡</h3><p>Sublimación + Láser</p></div>', unsafe_allow_html=True)
 
 st.markdown("---")
 st.subheader("📋 Plan de Arranque Realista (30-60-90 días)")
 
 tab1, tab2, tab3 = st.tabs(["📅 Días 1-30", "📅 Días 31-60", "📅 Días 61-90"])
 
 with tab1:
 st.markdown("""
 ### Mes 1: Fundamentos y primeros productos
 
 **Semana 1-2: Orden y aprendizaje**
 - Organiza tu espacio de trabajo
 - Aprende a usar bien tu equipo (impresora + plancha + láser)
 - Practica con 5-10 productos de prueba
 - Anota tiempos reales de producción y fallas
 
 **Semana 3-4: Primeros productos vendibles**
 - Elige **3 productos principales** para empezar
 - Define precios de venta (usa el Cotizador)
 - Crea 10-15 diseños básicos
 - Abre o mejora tu perfil de Instagram + WhatsApp Business
 
 **Productos recomendados para empezar en México:**
 1. Tazas personalizadas
 2. Playeras / sudaderas
 3. Llaveros o tags de madera/acrílico (láser)
 4. Termos o botellas
 5. Cuadros o letreros de madera (láser)
 """)
 
 with tab2:
 st.markdown("""
 ### Mes 2: Primeras ventas y sistema
 
 - Publica todos los días
 - Ofrece a amigos, familia y conocidos
 - Pide reseñas y fotos de clientes
 - Empieza a cotizar trabajos más grandes
 - Crea paquetes: "Combo regalo"
 - Aprende a hacer cotizaciones rápidas
 """)
 
 with tab3:
 st.markdown("""
 ### Mes 3: Escalar y profesionalizar
 
 - Invierte en publicidad pequeña (Facebook/Instagram Ads)
 - Busca clientes B2B: negocios, escuelas, gimnasios
 - Mejora empaque y presentación
 - Considera vender en Mercado Libre
 - Documenta tus procesos
 """)
 
 st.markdown("---")
 st.subheader("⚠️ Errores más comunes de principiantes")
 
 st.markdown("""
 <div class="warning-box">
 <b>1. Querer hacer de todo desde el día 1</b><br>
 Mejor domina 3-4 productos.<br><br>
 <b>2. No calcular bien los costos</b><br>
 Incluye tiempo, luz, fallas y empaque.<br><br>
 <b>3. Precios demasiado bajos</b><br>
 Compite por calidad + atención + diseño.<br><br>
 <b>4. No mostrar el proceso</b><br>
 Sube videos del láser y la plancha.
 </div>
 """, unsafe_allow_html=True)

elif menu == "💡 Ideas de Productos":
 st.markdown('<p class="main-header">💡 Generador de Ideas de Productos</p>', unsafe_allow_html=True)
 st.markdown('<p class="sub-header">Encuentra productos rentables combinando sublimación + grabado láser</p>', unsafe_allow_html=True)
 
 col1, col2 = st.columns(2)
 
 with col1:
 categoria = st.selectbox("Categoría principal", [
 "Regalos personalizados",
 "Empresarial / Corporativo",
 "Eventos (bodas, XV, baby shower)",
 "Escuelas y deportes",
 "Hogar y decoración",
 "Mascotas",
 "Temporada (Navidad, Día de las Madres, etc.)",
 "Nicho específico"
 ])
 
 tecnica = st.multiselect("Técnicas disponibles", [
 "Sublimación textil",
 "Sublimación en rígidos (tazas, mousepads, etc.)",
 "Grabado láser en madera",
 "Grabado láser en acrílico",
 "Grabado láser en metal / aluminio",
 "Corte láser"
 ], default=["Sublimación textil", "Grabado láser en madera"])
 
 with col2:
 presupuesto_cliente = st.select_slider(
 "Rango de precio que busca el cliente",
 options=["$50-150", "$150-350", "$350-700", "$700-1500", "$1500+"]
 )
 
 volumen = st.radio("Tipo de pedido", ["Unitario / pocos", "Mayoreo (10-50)", "Mayoreo grande (50+)"])
 
 if st.button("✨ Generar Ideas de Productos", type="primary"):
 st.markdown("---")
 st.subheader("Ideas generadas:")
 
 if "Regalos personalizados" in categoria:
 st.markdown("""
 <div class="card">
 <h4>🎁 Ideas fuertes en Regalos Personalizados</h4>
 <ul>
 <li><b>Combo Pareja:</b> 2 tazas + 2 playeras + llavero → $650-850</li>
 <li><b>Kit Mamá:</b> Taza + termo + cuadro de madera → $550-750</li>
 <li><b>Regalo para él:</b> Termo + llavero + playera → $480-650</li>
 <li><b>Llaveros de madera con foto</b> → $80-120 c/u</li>
 <li><b>Cajas de regalo de madera</b> grabadas</li>
 </ul>
 </div>
 """, unsafe_allow_html=True)
 
 if "Empresarial / Corporativo" in categoria:
 st.markdown("""
 <div class="card">
 <h4>🏢 Ideas Corporativas</h4>
 <ul>
 <li>Playeras y polos con logo</li>
 <li>Termos y tazas empresariales</li>
 <li>Llaveros y gafetes de acrílico o madera</li>
 <li>Reconocimientos / placas</li>
 <li>Kits de bienvenida</li>
 </ul>
