"""
services_data.py
Definición centralizada en código de los servicios oficiales de RauDie.
Estructurado con enfoque B2B para Pymes (4 pilares principales) + paquetes web de entrada.
"""

from typing import List, Dict, Any, Optional

SERVICIOS_DATA: List[Dict[str, Any]] = [
    {
        "id": 6,
        "slug": "servicios-personalizados",
        "nombre": "Software a Medida",
        "badge": "Servicio Estrella",
        "es_principal": True,
        "imagen": "/static/img/raudie-os-mockup.png?v=2",
        "titulo": "Plataformas y sistemas internos creados alrededor de cómo trabaja tu equipo",
        "descripcion": (
            "Diseñamos y desarrollamos herramientas personalizadas para empresas que necesitan "
            "ordenar su operación diaria. Centraliza pedidos, inventario, clientes y reportes en "
            "un solo lugar, sin depender de planillas ni procesos manuales."
        ),
        "precio": None,
        "precio_display": "A medida",
        "bonus": "Diagnóstico y plan de trabajo inicial incluido",
        "caracteristicas": [
            "Relevamiento de tus procesos y diseño a medida",
            "Paneles de control y permisos por cada área",
            "Conexión con tus herramientas y pagos actuales",
            "Diseño claro y fácil de usar para todo tu equipo",
            "Pruebas, puesta en marcha y acompañamiento",
        ],
    },
    {
        "id": 7,
        "slug": "automatizacion-whatsapp-crm",
        "nombre": "Atención y Ventas por WhatsApp",
        "badge": "Automatización",
        "es_principal": True,
        "imagen": "/static/img/raudie-os-mockup.png?v=2",
        "titulo": "Respuestas automáticas 24/7, seguimiento de clientes y presupuestos al instante",
        "descripcion": (
            "Conectamos tu WhatsApp con un sistema inteligente para que ningún cliente quede sin "
            "respuesta. Responde consultas frecuentes, genera cotizaciones en PDF y deriva cada "
            "conversación a la persona indicada con historial completo."
        ),
        "precio": None,
        "precio_display": "A medida",
        "bonus": "Conexión oficial con WhatsApp",
        "caracteristicas": [
            "Atención automática 24/7 para consultas frecuentes",
            "Seguimiento ordenado de cada cliente interesado",
            "Envío de presupuestos en PDF directo por WhatsApp",
            "Derivación rápida a tus vendedores o asesores",
            "Reportes claros de mensajes y ventas cerradas",
        ],
    },
    {
        "id": 2,
        "slug": "landing-page-pro",
        "nombre": "Sitio Web Profesional",
        "badge": "Sitios Web",
        "es_principal": True,
        "imagen": "/static/img/servicio-landing.png",
        "titulo": "Tu página web autogestionable diseñada para atraer clientes y generar consultas",
        "descripcion": (
            "Sitios web modernos, rápidos y adaptados a tu marca para mostrar tus servicios con "
            "claridad y convertir visitas en mensajes directos por WhatsApp o formulario. Incluye "
            "panel propio para que actualices textos, servicios y proyectos cuando quieras."
        ),
        "precio": 375.0,
        "precio_display": "$375 USD",
        "bonus": "Incluye hosting y dominio por 1 año",
        "caracteristicas": [
            "Diseño exclusivo adaptado a la identidad de tu negocio",
            "Panel propio para editar textos, fotos y servicios",
            "Carga rápida y buena visibilidad en Google",
            "Botones directos a WhatsApp y formulario de contacto",
            "Secciones o módulos extra según lo que necesites",
        ],
    },
    {
        "id": 4,
        "slug": "ecommerce",
        "nombre": "Tienda Online & Catálogo",
        "badge": "Tienda Online",
        "es_principal": True,
        "imagen": "/static/img/servicio-ecommerce.png",
        "titulo": "Vende tus productos las 24 horas con pagos en línea y control de stock",
        "descripcion": (
            "Tu tienda virtual lista para recibir pedidos todos los días, tanto para clientes "
            "particulares como mayoristas. Incluye gestión de productos e inventario, pasarela de "
            "pagos integrada, buscador rápido y avisos automáticos por cada compra."
        ),
        "precio": 500.0,
        "precio_display": "$500 USD",
        "bonus": "Incluye hosting y dominio por 1 año (aplican ciertas condiciones)",
        "caracteristicas": [
            "Pasarela de pagos integrada y segura",
            "Control de stock, pedidos y clientes",
            "Panel fácil para subir y editar productos",
            "Filtros por categoría y buscador rápido",
            "Notificaciones automáticas por cada venta",
        ],
    },
    {
        "id": 1,
        "slug": "landing-page-basica",
        "nombre": "Landing Page Básica",
        "badge": "Paquete Web Inicial",
        "es_principal": False,
        "imagen": "/static/img/servicio-landing-basica.png",
        "titulo": "Presencia rápida de una sola sección para validar oferta o campaña",
        "descripcion": (
            "Una Landing Page Básica es un sitio web de una sola sección diseñado estratégicamente "
            "para presentar la información esencial de un servicio o campaña específica con carga "
            "ultrarrápida y contacto directo."
        ),
        "precio": 250.0,
        "precio_display": "$250 USD",
        "bonus": "Incluye hosting y dominio por 1 año",
        "caracteristicas": [
            "Diseño de una sección de alto impacto",
            "Integración con WhatsApp y redes sociales",
            "Optimización de velocidad de carga",
            "Formulario de contacto integrado",
            "Diseño 100% adaptado a móviles y SEO básico",
        ],
    },
    {
        "id": 3,
        "slug": "pagina-presentacion-biolink",
        "nombre": "Página de Presentación Bio-link",
        "badge": "Estilo Linktree Pro",
        "es_principal": False,
        "imagen": "/static/img/servicio-biolink.png",
        "titulo": "Tu identidad digital y enlaces en un solo destino inteligente",
        "descripcion": (
            "Centraliza todos tus canales de contacto, redes sociales, servicios y enlaces destacados "
            "en una interfaz ligera, moderna y 100% personalizada con la identidad visual de tu marca, "
            "instalada directamente en tu propio dominio."
        ),
        "precio": 100.0,
        "precio_display": "$100 USD",
        "bonus": "Instalación rápida en dominio propio",
        "caracteristicas": [
            "Diseño personalizado estilo Linktree",
            "Botones directos a WhatsApp y redes sociales",
            "Enlaces a servicios o productos destacados",
            "Instalación rápida en tu dominio propio",
        ],
    },
    {
        "id": 5,
        "slug": "invitaciones-digitales",
        "nombre": "Invitaciones Digitales",
        "badge": "Eventos & Celebraciones",
        "es_principal": False,
        "imagen": "/static/img/servicio-invitaciones.png",
        "titulo": "Invitaciones interactivas memorables para eventos corporativos o sociales",
        "descripcion": (
            "Experiencia web interactiva para compartir con tus invitados por WhatsApp y redes. "
            "Incluye confirmación de asistencia en tiempo real, mapas interactivos con ubicación GPS, "
            "cuenta regresiva dinámica y cronograma del evento."
        ),
        "precio": 200.0,
        "precio_display": "$200 USD",
        "bonus": "Incluye hosting y dominio por 1 año",
        "caracteristicas": [
            "Diseño temático personalizado",
            "Confirmación de asistencia vía WhatsApp",
            "Mapa interactivo con ubicación del evento",
            "Contador regresivo y agenda del día",
            "Formato optimizado para compartir en redes",
        ],
    },
]


_DB_SYNCED = False


def sync_servicios_to_db() -> None:
    """
    Sincroniza automáticamente los servicios oficiales definidos en código
    con la tabla `app1_servicios` en la base de datos (producción o local),
    sin requerir subir `db.sqlite3` por Git.
    """
    global _DB_SYNCED
    if _DB_SYNCED:
        return
    try:
        from app1.models import Servicios
        from decimal import Decimal

        for s in SERVICIOS_DATA:
            precio_val = Decimal(str(s["precio"])) if s.get("precio") is not None else Decimal("0.00")
            Servicios.objects.update_or_create(
                id=s["id"],
                defaults={
                    "nombre": s["nombre"],
                    "titulo": s.get("titulo", ""),
                    "precio": precio_val,
                    "descripcion": s.get("descripcion", ""),
                    "caracteristicas": s.get("caracteristicas", []),
                },
            )
        _DB_SYNCED = True
    except Exception:
        pass


def get_servicios() -> List[Dict[str, Any]]:
    """Retorna la lista completa de servicios definidos en código y sincroniza la BD."""
    sync_servicios_to_db()
    return SERVICIOS_DATA


def get_servicios_b2b() -> List[Dict[str, Any]]:
    """Retorna los 4 pilares principales orientados a Pymes y B2B."""
    sync_servicios_to_db()
    return [s for s in SERVICIOS_DATA if s.get("es_principal", True)]


def get_servicios_secundarios() -> List[Dict[str, Any]]:
    """Retorna los paquetes web de entrada y servicios complementarios para 'Ver más'."""
    sync_servicios_to_db()
    return [s for s in SERVICIOS_DATA if not s.get("es_principal", True)]


def get_servicio_by_id(servicio_id: int) -> Optional[Dict[str, Any]]:
    """Busca un servicio por su ID numérico."""
    for s in SERVICIOS_DATA:
        if s["id"] == int(servicio_id):
            return s
    return None


def get_servicio_by_slug(slug: str) -> Optional[Dict[str, Any]]:
    """Busca un servicio por su slug textual."""
    for s in SERVICIOS_DATA:
        if s["slug"] == slug:
            return s
    return None


def get_otros_servicios(servicio_id: int, limit: int = 3) -> List[Dict[str, Any]]:
    """Retorna otros servicios excluyendo el actual, priorizando pilares B2B."""
    return [s for s in SERVICIOS_DATA if s["id"] != int(servicio_id)][:limit]
