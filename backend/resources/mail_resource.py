from flask_smorest import Blueprint, abort
from flask import request
import smtplib
from email.message import EmailMessage
from schemas.mail_schema import MailSchema
import os

mail_bp = Blueprint("mail", __name__, url_prefix="/api", description="Endpoints para envío de correos")

# Config SMTP
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))

@mail_bp.route("/send-email", methods=["POST"])
@mail_bp.arguments(MailSchema)
@mail_bp.response(200, description="Correo enviado correctamente")
def send_email(data):
    """
    Enviar cotización por correo
    """
    nombre = data["nombre"]
    email = data["email"]
    numero = data.get("numero", "")
    mensaje = data.get("mensaje", "")

    try:
        
        msg = EmailMessage()
        msg["Subject"] = "Nueva solicitud de cotización"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = "info@vidabuena.ec" 
        msg["Cc"] = "bernardo.varea@vidabuena.ec"
        msg.set_content(
            f"""
            Nueva cotización recibida

            Nombre: {nombre}
            Correo: {email}
            Número: {numero}
            Mensaje: {mensaje}
            """
        )

        
        msg.add_alternative(f"""
        <html>
        <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; margin:0; padding:0;">
            <table align="center" cellpadding="0" cellspacing="0" width="600" style="border-collapse: collapse; background-color: #ffffff; box-shadow: 0px 0px 10px rgba(0,0,0,0.1);">
            <tr>
                <td style="background-color: #00bcd4; padding: 20px; color: #ffffff; text-align: center; border-top-left-radius: 8px; border-top-right-radius: 8px;">
                <h2 style="margin:0;">Nueva solicitud de cotización</h2>
                </td>
            </tr>
            <tr>
                <td style="padding: 20px;">
                <p style="font-size: 16px; color: #333333;">Se ha recibido una solicitud de cotización desde la página web:</p>
                <table cellpadding="5" cellspacing="0" width="100%">
                    <tr>
                    <td style="font-weight: bold; color: #00bcd4;">Nombre:</td>
                    <td>{nombre}</td>
                    </tr>
                    <tr>
                    <td style="font-weight: bold; color: #00bcd4;">Correo:</td>
                    <td>{email}</td>
                    </tr>
                    <tr>
                    <td style="font-weight: bold; color: #00bcd4;">Número:</td>
                    <td>{numero}</td>
                    </tr>
                    <tr>
                    <td style="font-weight: bold; color: #00bcd4;">Mensaje:</td>
                    <td>{mensaje}</td>
                    </tr>
                </table>
                </td>
            </tr>
            <tr>
                <td style="background-color: #f0f0f0; padding: 10px; text-align: center; font-size: 12px; color: #888888; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px;">
                Esta es una notificación automática. Por favor, no responda a este correo.
                </td>
            </tr>
            </table>
        </body>
        </html>
        """, subtype="html")


        # Enviar correo
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        return {"success": True, "message": "Correo enviado correctamente"}

    except Exception as e:
        print("❌ Error al enviar correo:", repr(e)) 
        abort(500, message="No se pudo enviar el correo")



# ===============================
# NUEVO ENDPOINT (soporte interno)
# ===============================
# ===============================
# NUEVO ENDPOINT (soporte interno)
# ===============================
@mail_bp.route("/send-internal-help", methods=["POST"])
@mail_bp.arguments(MailSchema)
@mail_bp.response(200, description="Consulta interna enviada")
def send_internal_help(data):

    nombre = data.get("nombre")
    email = data.get("email")
    mensaje = data.get("mensaje")

    try:

        msg = EmailMessage()
        msg["Subject"] = "Consulta interna desde la web"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = "chris_alban@live.com"

        # Versión simple del correo
        msg.set_content(f"""
Nueva consulta interna

Nombre: {nombre}
Correo: {email}

Mensaje:
{mensaje}
""")

        # 👇 AQUI VA EL DISEÑO DEL CORREO
        msg.add_alternative(f"""
        <html>
        <body style="font-family: Arial, sans-serif; background:#f4f6f8; margin:0; padding:20px;">

        <table align="center" width="600" style="background:white; border-radius:10px; box-shadow:0 4px 12px rgba(0,0,0,0.1); overflow:hidden">

            <tr>
            <td style="background:#00bcd4; color:white; text-align:center; padding:25px;">
            <h2 style="margin:0;">Consulta interna desde la web</h2>
            </td>
            </tr>

            <tr>
            <td style="padding:25px">

            <table width="100%" style="border-collapse:collapse">

            <tr>
            <td style="padding:12px; background:#f7f7f7; border-radius:6px">
            <strong>Nombre</strong><br>
            {nombre}
            </td>
            </tr>

            <tr><td style="height:10px"></td></tr>

            <tr>
            <td style="padding:12px; background:#f7f7f7; border-radius:6px">
            <strong>Correo</strong><br>
            {email}
            </td>
            </tr>

            <tr><td style="height:10px"></td></tr>

            <tr>
            <td style="padding:12px; background:#f7f7f7; border-radius:6px">
            <strong>Mensaje</strong><br>
            {mensaje}
            </td>
            </tr>

            </table>

            </td>
            </tr>

            <tr>
            <td style="text-align:center; padding:25px">

            <a href="mailto:{email}" 
            style="
            background:#00bcd4;
            color:white;
            padding:12px 22px;
            text-decoration:none;
            border-radius:6px;
            font-weight:bold;
            display:inline-block;
            ">
            Responder
            </a>

            </td>
            </tr>

            <tr>
            <td style="background:#f0f0f0; text-align:center; padding:12px; font-size:12px; color:#777">
            Mensaje enviado desde la página web de VidaBuena
            </td>
            </tr>

            </table>

            </body>
            </html>
            """, subtype="html")

        # Enviar correo
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        return {"success": True}

    except Exception as e:
        print("Error:", e)
        abort(500, message="No se pudo enviar el correo")