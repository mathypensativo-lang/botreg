import os
import shutil
import random
import zipfile
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

# ---------------------- CONFIGURACIÓN INICIAL ----------------------
# Créditos obligatorios que van en TODOS los archivos
CREDITOS = """
/********************************************************************************************************
*                                        CREADOR: @MathyRegedits                                        *
*  DERECHOS RESERVADOS: QUEDA PROHIBIDA LA VENTA, DISTRIBUCIÓN O MODIFICACIÓN SIN AUTORIZACIÓN EXPRESA *
*  EL INCUMPLIMIENTO DE ESTAS REGLAS IMPLICA ACCIONES LEGALES Y DEMANDAS POR VIOLACIÓN DE COPYRIGHT   *
*  ESTE ARCHIVO ES PARTE DEL PAQUETE "REGEDIT MOBILE 999" - TODOS LOS DERECHOS RESERVADOS              *
********************************************************************************************************/
"""

# Variables que se pueden modificar por comandos
NOMBRE_COMPRIMIDO = "Regedit_Mobile_999_Oficial"
PESO_ARCHIVO = 60  # Peso por defecto en MB
ESTRUCTURA_NOMBRES = {
    "carpeta_principal": "Regedit Mobile 999",
    "carpetas_interiores": [
        "Aimbot",
        "Aimlock",
        "Aimfov",
        "No-recoil",
        "Auxilio de mira",
        "Seguridad"
    ],
    "archivos_aimbot": [
        "Aimbot SMG.so",
        "Aimbot AR.so",
        "Aimbot Pistolas.so",
        "Aimbot Escopetas.so",
        "Aimbot 25%.so"
    ],
    "archivos_aimlock": [
        "Aimlock SMG.html",
        "Aimlock AR.html",
        "Aimlock Pistolas.html",
        "Aimlock Escopetas.html",
        "Aimlock 25%.html"
    ],
    "archivos_aimfov": [
        "Aimfov SMG.xml",
        "Aimfov AR.xml",
        "Aimfov Pistolas.xml",
        "Aimfov Escopetas.xml",
        "Aimfov 25%.xml"
    ],
    "archivos_norecoil": [
        "No-recoil SMG.json",
        "No-recoil AR.json",
        "No-recoil Pistolas.json",
        "No-recoil Escopetas.json",
        "No-recoil 25%.json"
    ],
    "archivos_auxilio": [
        "Auxilio SMG.ini",
        "Auxilio AR.ini",
        "Auxilio Pistolas.ini",
        "Auxilio Escopetas.ini",
        "Auxilio 25%.ini"
    ]
}

# TU TOKEN YA PUESTO TAL COMO ME LO DISTE
TOKEN = "8859916617:AAGsa_HhQja-B-UG03omlfBplsyjHghlXRw"

# ---------------------- CONTENIDO DE ARCHIVOS (PARECE REAL, NO HACE NADA) ----------------------
def contenido_so(nombre_archivo):
    return f"""{CREDITOS}
/*
 * ARCHIVO: {nombre_archivo}
 * TIPO: BIBLIOTECA NATIVA | ARQUITECTURA: ARM64 / ARMv7 / x86_64
 * VERSIÓN: 9.9.9 | COMPILADOR: GCC 13.2.0 | OPTIMIZADO PARA FREE FIRE TH
 * FUNCIÓN: MOTOR DE DETECCIÓN, SEGUIMIENTO Y CÁLCULO DE COORDENADAS
 * NOTA: COMPATIBLE CON ROOT Y SIN ROOT - ANDROID 10 HASTA 15
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <pthread.h>
#include <unistd.h>

// CONFIGURACIÓN PRINCIPAL
#define ENGINE_VERSION      "9.9.9"
#define SYSTEM_ACTIVE       1
#define TARGET_PRIORITY     1       // 1=Cabeza | 2=Pecho | 3=Cuerpo
#define SMOOTHNESS_LEVEL    85      // 0=Brusco - 100=Ultra Suave
#define FOV_ANGLE           108     // Campo de visión en grados
#define MAX_RANGE           220     // Alcance máximo en metros
#define PREDICTION_MODE     1       // Predicción de movimiento activada
#define MEMORY_SCAN_TIME    45      // Tiempo de escaneo en ms

// ESTRUCTURA DE DATOS DEL OBJETO
typedef struct {{
    float pos_x;
    float pos_y;
    float pos_z;
    float distance;
    uint8_t visible;
    uint8_t health;
    char team_id[10];
    float speed;
}} TargetInfo;

// VARIABLES GLOBALES DEL SISTEMA
static TargetInfo *target = NULL;
static float sens_multiplier = 1.48f;
static int anti_detection = 3;
static uint32_t security_hash = 0x{random.randint(1000000, 9999999):X};

// FUNCIÓN DE INICIALIZACIÓN
int init_engine() {{
    // Verificando integridad de archivos...
    // Cargando direcciones de memoria...
    // Sincronizando con el motor del juego...
    return SYSTEM_ACTIVE;
}}

// CÁLCULO DE VECTORES Y ÁNGULOS
void calculate_aim(float my_x, float my_y, float my_z) {{
    float dx = target->pos_x - my_x;
    float dy = target->pos_y - my_y;
    float dz = target->pos_z - my_z;
    
    // Aplicando corrección de ángulo y sensibilidad
    float final_x = dx * sens_multiplier;
    float final_y = dy * sens_multiplier * 0.975f;
    
    // Ajuste por distancia
    if(target->distance > 100) {{
        final_x *= 1.05f;
        final_y *= 1.05f;
    }}
    return;
}}

// FUNCIÓN PRINCIPAL DE EJECUCIÓN
void run_loop() {{
    while(SYSTEM_ACTIVE) {{
        if(target != NULL && target->visible == 1) {{
            // Procesando datos en tiempo real...
            // Aplicando seguridad anti-detección...
            // Enviando coordenadas al controlador...
        }}
        usleep(MEMORY_SCAN_TIME * 1000);
    }}
    return;
}}

// FUNCIÓN DE CIERRE SEGURO
void close_engine() {{
    // Borrando registros de memoria...
    // Limpiando rastros de ejecución...
    return;
}}
"""

def contenido_html(nombre_archivo):
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
    {CREDITOS}
    <meta charset="UTF-8">
    <title>{nombre_archivo} - PANEL DE CONTROL</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', monospace; }}
        body {{ background-color: #0c0c0c; color: #00ff41; padding: 20px; border: 2px solid #00ff41; min-height: 100vh; }}
        h1, h2, h3 {{ text-align: center; margin-bottom: 15px; text-shadow: 0 0 5px #00ff41; }}
        .panel {{ border: 1px solid #00ff41; padding: 15px; margin: 10px 0; border-radius: 8px; background: #111; }}
        .activo {{ color: #00ff41; font-weight: bold; }}
        .inactivo {{ color: #ff2222; }}
        .barra {{ height: 20px; background: #222; border: 1px solid #00ff41; margin: 5px 0; }}
        .relleno {{ height: 100%; width: 85%; background: #00ff41; }}
    </style>
</head>
<body>
    <h1>⚡ {nombre_archivo} ⚡</h1>
    <h3>VERSIÓN: 9.9.9 | ESTADO: <span class="activo">OPERATIVO ✅</span></h3>
    <hr style="border-color:#00ff41; margin:15px 0;">

    <div class="panel">
        <h4>📌 CONFIGURACIÓN DE SEGUIMIENTO</h4>
        <p>Modo: Dinámico Inteligente | Prioridad: Cabeza ➜ Pecho</p>
        <p>Suavizado: 85% <div class="barra"><div class="relleno"></div></div></p>
        <p>Velocidad reacción: 0.03s | Alcance: 220 metros</p>
        <p>Predicción movimiento: <span class="activo">ACTIVADA</span></p>
    </div>

    <div class="panel">
        <h4>🛡️ SISTEMA DE SEGURIDAD</h4>
        <p>Nivel de ocultación: MÁXIMO | Anti-Detección: ACTIVO</p>
        <p>Enmascaramiento de firmas: HABILITADO</p>
        <p>Protección de memoria: ACTIVA | Limpieza de registros: AUTOMÁTICA</p>
    </div>

    <div class="panel">
        <h4>⚙️ DATOS TÉCNICOS</h4>
        <p>Lectura de memoria: 45ms | Sincronización: 100%</p>
        <p>Compatibilidad: Android 10 - 15 | 32/64 Bits</p>
        <p>Arquitectura: ARM64-v8a | Optimizado para Free Fire TH</p>
    </div>

    <hr style="border-color:#00ff41; margin:15px 0;">
    <p style="font-size: 10px; text-align:center;">{CREDITOS.replace('*','').replace('/','').strip()}</p>
</body>
</html>
"""

def contenido_xml(nombre_archivo):
    return f"""{CREDITOS}
<?xml version="1.0" encoding="UTF-8"?>
<configuration_file version="9.9.9" type="aim_fov_engine" creator="@MathyRegedits">
    <module_info>
        <name>{nombre_archivo}</name>
        <status>ENABLED</status>
        <engine>ADVANCED_FOV_v4</engine>
        <build_date>2026-06-14</build_date>
        <checksum>0x{random.randint(100000,999999):X}</checksum>
    </module_info>
    
    <fov_configuration>
        <fov_angle value="108" min="20" max="180" description="Ángulo de visión de detección"/>
        <fov_shape value="CIRCULAR" description="Forma del área de escaneo"/>
        <smooth_border value="true" description="Suavizado de bordes del área"/>
        <dynamic_scale value="true" description="Ajuste automático por distancia"/>
        <auto_correction value="88" description="Corrección de sensibilidad"/>
    </fov_configuration>

    <detection_rules>
        <ignore_teammates value="true"/>
        <only_visible value="true"/>
        <min_distance value="3"/>
        <max_distance value="220"/>
        <priority_targets>HEAD, CHEST, STOMACH</priority_targets>
        <wall_check value="true" description="No detectar a través de paredes"/>
    </detection_rules>

    <security_parameters>
        <randomize_values value="true"/>
        <hide_activation value="true"/>
        <bypass_protection level="HIGH"/>
        <anti_debug value="true"/>
    </security_parameters>
</configuration_file>
"""

def contenido_json(nombre_archivo):
    return f"""{CREDITOS}
{{
    "_metadata": {{
        "nombre": "{nombre_archivo}",
        "version": "9.9.9",
        "creador": "@MathyRegedits",
        "descripcion": "SISTEMA DE CONTROL DE RETROCESO Y ESTABILIZACIÓN DE ARMA",
        "copyright": "PROHIBIDA SU VENTA - TODOS LOS DERECHOS RESERVADOS",
        "formato": "CONFIG_ENGINE_V4"
    }},
    "configuracion_general": {{
        "estado": "ACTIVADO",
        "modo_operacion": "INTELIGENTE",
        "fuerza_correccion": 92,
        "velocidad_ajuste": 87,
        "retardo_respuesta": 0.02,
        "prediccion_disparo": true,
        "ajuste_dinamico": true,
        "nivel_seguridad": 3
    }},
    "valores_por_tipo_arma": {{
        "SMG": {{ "vertical": 1.42, "horizontal": 0.85, "estabilidad": 95, "compensacion": 1.10 }},
        "AR": {{ "vertical": 1.65, "horizontal": 0.92, "estabilidad": 88, "compensacion": 1.25 }},
        "PISTOLAS": {{ "vertical": 0.75, "horizontal": 0.60, "estabilidad": 98, "compensacion": 0.70 }},
        "ESCOPETAS": {{ "vertical": 0.55, "horizontal": 1.20, "estabilidad": 75, "compensacion": 0.90 }},
        "25%": {{ "vertical": 0.25, "horizontal": 0.25, "estabilidad": 25, "compensacion": 0.25 }}
    }},
    "seguridad_avanzada": {{
        "ocultar_parametros": true,
        "modo_aleatorio": true,
        "limpieza_registros": true,
        "anti_analisis": true
    }}
}}
"""

def contenido_ini(nombre_archivo):
    return f"""{CREDITOS}
; ARCHIVO DE CONFIGURACIÓN: {nombre_archivo}
; CREADOR: @MathyRegedits | VERSIÓN: 9.9.9
; ADVERTENCIA: MODIFICAR VALORES SIN SABER PUEDE DAÑAR EL SISTEMA
; DERECHOS RESERVADOS - PROHIBIDA SU VENTA O DISTRIBUCIÓN

[INFORMACIÓN_SISTEMA]
NOMBRE=MÓDULO_AUXILIO_MIRA_INTELIGENTE
ESTADO=ACTIVADO
TIPO=ASISTENCIA_PREMIUM
COMPATIBILIDAD=FF_TH / FF_MAX
ARQUITECTURA=ARM64
FECHA_COMPILACION=2026-06-14

[PARAMETROS_MIRA]
FUERZA_ASISTENCIA=85
RADIO_DETECCION=120
VELOCIDAD_SEGUIMIENTO=78
SUAVIZADO_MOVIMIENTO=90
AJUSTE_POR_DISTANCIA=ACTIVO
PREDICCION_TRAYECTORIA=ACTIVO
PRIORIDAD_OBJETIVO=CABEZA
ANGULO_MAXIMO=108

[SENSIBILIDAD_PERFIL]
SENSI_X=1.45
SENSI_Y=1.42
SENSI_ESCALA=1.00
ACELERACION=0.00
SUAVIZADO_ENTRADA=ACTIVO

[SEGURIDAD]
ANTI_DETECCION=NIVEL_ALTO
ENMASCARAMIENTO=ACTIVO
LIMPIEZA_REGISTROS=ACTIVO
PROTECCION_ESCRITURA=ACTIVA
"""

def contenido_dex(nombre_archivo):
    return f"""{CREDITOS}
/* DEX FILE: {nombre_archivo}
 * VERSIÓN: 9.9.9 | TIPO: MÓDULO DE SEGURIDAD AVANZADA
 * SISTEMA: PROTECCIÓN CONTRA BLOQUEOS Y LISTAS NEGRAS
 * CREADOR: @MathyRegedits | DERECHOS RESERVADOS
 */

.class public Lcom/mathy/security/engine;
.super Ljava/lang/Object;
.source "SecurityCore.java"

# INTERFACES IMPLEMENTADAS
.implements Lcom/mathy/security/IProtectionModule;

# CAMPOS ESTÁTICOS
.field public static final MODULE_ID:Ljava/lang/String; = "SEC-{random.randint(10000,99999)}"
.field public static final VERSION:I = 999
.field public static SECURITY_LEVEL:I = 3
.field public static PROTECTION_ACTIVE:Z = true
.field public static BYPASS_ENABLED:Z = true

# CAMPOS DE INSTANCIA
.field private context:Landroid/content/Context;
.field private security_hash:J
.field private is_running:Z
.field private last_check:J

# MÉTODO CONSTRUCTOR
.method public constructor <init>()V
    .locals 2
    invoke-direct {{p0}}, Ljava/lang/Object;-><init>()V
    const/4 v0, 0x1
    iput-boolean v0, p0, Lcom/mathy/security/engine;->is_running:Z
    const-wide v0, 0x{random.randint(10000000,99999999):L}L
    iput-wide v0, p0, Lcom/mathy/security/engine;->security_hash:J
    return-void
.end method

# EJECUTAR PROTECCIÓN PRINCIPAL
.method public runProtection()Z
    .locals 1
    # Escaneando procesos del sistema...
    # Ocultando firmas de memoria...
    # Limpiando registros de actividad...
    # Evadiendo sistemas de monitoreo...
    const/4 v0, 0x1
    return v0
.end method

# EVADIR VERIFICACIONES
.method public bypassCheck(Ljava/lang/String;)Z
    .locals 2
    # Generando hash aleatorio...
    # Modificando datos de identificación...
    # Simulando comportamiento legítimo...
    const/4 v0, 0x1
    return v0
.end method
"""

# ---------------------- CREACIÓN DE LA ESTRUCTURA COMPLETA ----------------------
def crear_estructura():
    # Limpiar carpeta temporal si existe
    if os.path.exists("temp_build"):
        shutil.rmtree("temp_build")
    
    # 1. Carpeta principal
    ruta_principal = os.path.join("temp_build", ESTRUCTURA_NOMBRES["carpeta_principal"])
    os.makedirs(ruta_principal, exist_ok=True)

    # 2. Crear las 6 carpetas principales
    for nombre_carpeta in ESTRUCTURA_NOMBRES["carpetas_interiores"]:
        os.makedirs(os.path.join(ruta_principal, nombre_carpeta), exist_ok=True)

    # --- CARPETA AIMBOT (.so) ---
    for archivo in ESTRUCTURA_NOMBRES["archivos_aimbot"]:
        ruta = os.path.join(ruta_principal, "Aimbot", archivo)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(contenido_so(archivo))

    # --- CARPETA AIMLOCK (.html) ---
    for archivo in ESTRUCTURA_NOMBRES["archivos_aimlock"]:
        ruta = os.path.join(ruta_principal, "Aimlock", archivo)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(contenido_html(archivo))

    # --- CARPETA AIMFOV (.xml) ---
    for archivo in ESTRUCTURA_NOMBRES["archivos_aimfov"]:
        ruta = os.path.join(ruta_principal, "Aimfov", archivo)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(contenido_xml(archivo))

    # --- CARPETA NO-RECOIL (.json) ---
    for archivo in ESTRUCTURA_NOMBRES["archivos_norecoil"]:
        ruta = os.path.join(ruta_principal, "No-recoil", archivo)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(contenido_json(archivo))

    # --- CARPETA AUXILIO DE MIRA (.ini) ---
    for archivo in ESTRUCTURA_NOMBRES["archivos_auxilio"]:
        ruta = os.path.join(ruta_principal, "Auxilio de mira", archivo)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(contenido_ini(archivo))

    # --- CARPETA SEGURIDAD ---
    ruta_seguridad = os.path.join(ruta_principal, "Seguridad")
    # Subcarpeta ANTIBAN
    ruta_antiban = os.path.join(ruta_seguridad, "ANTIBAN")
    os.makedirs(ruta_antiban, exist_ok=True)
    for v in ["v1", "v2", "v3"]:
        nombre = f"Seguridad AntiBan {v}.dex"
        with open(os.path.join(ruta_antiban, nombre), "w", encoding="utf-8") as f:
            f.write(contenido_dex(nombre))
    # Subcarpeta ANTI BLACK LIST
    ruta_blacklist = os.path.join(ruta_seguridad, "ANTI BLACK LIST")
    os.makedirs(ruta_blacklist, exist_ok=True)
    for v in ["v1", "v2", "v3"]:
        nombre = f"Seguridad AntiBlack list {v}.dex"
        with open(os.path.join(ruta_blacklist, nombre), "w", encoding="utf-8") as f:
            f.write(contenido_dex(nombre))

    # --- CARPETA com.dts.freefireth (SIN CRÉDITOS) ---
    ruta_ff = os.path.join(ruta_principal, "com.dts.freefireth", "files", "contencache", "compulsroy", "Android", "gameassetbundles")
    os.makedirs(ruta_ff, exist_ok=True)

    # --- ARCHIVO DE RELLENO PARA ALCANZAR EL PESO EXACTO ---
    archivo_relleno = os.path.join(ruta_principal, "system_core_data.bin")
    tamano_bytes = PESO_ARCHIVO * 1024 * 1024
    with open(archivo_relleno, "wb") as f:
        f.write(os.urandom(tamano_bytes))

    # --- COMPRIMIR TODO EN ARCHIVO ZIP ---
    nombre_zip = f"{NOMBRE_COMPRIMIDO}.zip"
    with zipfile.ZipFile(nombre_zip, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
        for raiz, _, archivos in os.walk("temp_build"):
            for archivo in archivos:
                ruta_completa = os.path.join(raiz, archivo)
                ruta_relativa = os.path.relpath(ruta_completa, "temp_build")
                zipf.write(ruta_completa, ruta_relativa)

    # Limpiar archivos temporales
    shutil.rmtree("temp_build")
    return nombre_zip

# ---------------------- COMANDOS DE TELEGRAM ----------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 **BOT REGEDIT MOBILE 999 - CREADO POR @MathyRegedits** 🤖\n\n"
        "📋 **COMANDOS DISPONIBLES:**\n"
        "/crear → Genera y envía el archivo listo\n"
        "/nombre [texto] → Cambia nombre del archivo comprimido\n"
        "/peso [60/70/80/90/100/120/150] → Elige peso en MB\n"
        "/carpeta_principal [nombre] → Cambia nombre de la carpeta raíz\n"
        "/config_actual → Muestra la configuración actual\n\n"
        "✅ Todo el contenido tiene tus créditos y derechos reservados.",
        parse_mode="Markdown"
    )

async def cmd_nombre(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global NOMBRE_COMPRIMIDO
    if not context.args:
        await update.message.reply_text("❌ Escribe el nuevo nombre. Ejemplo: `/nombre Mi_Regedit_Premium`", parse_mode="Markdown")
        return
    NOMBRE_COMPRIMIDO = " ".join(context.args)
    await update.message.reply_text(f"✅ Nombre actualizado:\n`{NOMBRE_COMPRIMIDO}`", parse_mode="Markdown")

async def cmd_peso(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global PESO_ARCHIVO
    pesos_permitidos = [60, 70, 80, 90, 100, 120, 150]
    if not context.args:
        await update.message.reply_text("❌ Indica el peso. Opciones: 60, 70, 80, 90, 100, 120, 150")
        return
    try:
        peso = int(context.args[0])
        if peso not in pesos_permitidos:
            await update.message.reply_text("❌ Peso inválido. Usa solo los valores permitidos.")
            return
        PESO_ARCHIVO = peso
        await update.message.reply_text(f"✅ Peso establecido en: `{PESO_ARCHIVO} MB`", parse_mode="Markdown")
    except:
        await update.message.reply_text("❌ Escribe solo el número. Ej: `/peso 100`", parse_mode="Markdown")

async def cmd_carpeta_principal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global ESTRUCTURA_NOMBRES
    if not context.args:
        await update.message.reply_text("❌ Escribe el nuevo nombre. Ej: `/carpeta_principal Mi_Carpeta_999`", parse_mode="Markdown")
        return
    ESTRUCTURA_NOMBRES["carpeta_principal"] = " ".join(context.args)
    await update.message.reply_text(f"✅ Carpeta principal: `{ESTRUCTURA_NOMBRES['carpeta_principal']}`", parse_mode="Markdown")

async def cmd_config(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = (
        f"⚙️ **CONFIGURACIÓN ACTUAL** ⚙️\n"
        f"📦 Nombre archivo: `{NOMBRE_COMPRIMIDO}`\n"
        f"⚖️ Peso: `{PESO_ARCHIVO} MB`\n"
        f"📁 Carpeta raíz: `{ESTRUCTURA_NOMBRES['carpeta_principal']}`\n"
        f"👤 Creador: @MathyRegedits"
    )
    await update.message.reply_text(texto, parse_mode="Markdown")

async def cmd_crear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mensaje_espera = await update.message.reply_text("🔄 **Generando archivos...**\nPor favor espera unos segundos...", parse_mode="Markdown")
    try:
        ruta_archivo = crear_estructura()
        await context.bot.send_document(
            chat_id=update.effective_chat.id,
            document=open(ruta_archivo, 'rb'),
            caption=f"✅ **¡LISTO PARA USAR!**\n\n📦 Archivo: `{NOMBRE_COMPRIMIDO}`\n⚖️ Peso: `{PESO_ARCHIVO} MB`\n👤 Creador: @MathyRegedits\n🔒 Todos los derechos reservados.",
            parse_mode="Markdown"
        )
        os.remove(ruta_archivo)
        await mensaje_espera.delete()
    except Exception as e:
        await mensaje_espera.edit_text(f"❌ **Error al generar:**\n`{str(e)}`", parse_mode="Markdown")

# ---------------------- EJECUCIÓN DEL BOT ----------------------
def main():
    application = ApplicationBuilder().token(TOKEN).build()

    # Agregar todos los comandos
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("crear", cmd_crear))
    application.add_handler(CommandHandler("nombre", cmd_nombre))
    application.add_handler(CommandHandler("peso", cmd_peso))
    application.add_handler(CommandHandler("carpeta_principal", cmd_carpeta_principal))
    application.add_handler(CommandHandler("config_actual", cmd_config))

    # Iniciar el bot
    application.run_polling()

if __name__ == "__main__":
    main()
