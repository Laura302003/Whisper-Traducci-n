import os
from vexa_client import VexaClient, VexaClientError

# 🔑 Cargar tokens desde variables de entorno
API_KEY = os.getenv("USER_API_TOKEN", "tu_token_usuario")
ADMIN_KEY = os.getenv("ADMIN_API_TOKEN", "tu_token_admin")
BASE_URL = os.getenv("API_GATEWAY_URL", "http://localhost:8056")

def main():
    try:
        client = VexaClient(base_url=BASE_URL, api_key=API_KEY, admin_key=ADMIN_KEY)

        print("✅ Cliente Vexa inicializado.")

        # 1. Probar listar reuniones
        meetings = client.get_meetings()
        print("\n📌 Reuniones disponibles:")
        for m in meetings:
            print(f"- {m.get('id')} | {m.get('platform')} | {m.get('status')}")

        # 2. Probar solicitar un bot (ejemplo con Google Meet)
        # Reemplaza el ID con uno real de tu plataforma
        meeting_id = "abc-xyz-123"
        bot = client.request_bot(platform="google_meet", native_meeting_id=meeting_id, bot_name="IgnisBot", language="es")
        print("\n🤖 Bot solicitado:")
        print(bot)

        # 3. Ver estado de bots
        running_bots = client.get_running_bots_status()
        print("\n⚡ Bots corriendo:")
        print(running_bots)

    except VexaClientError as e:
        print(f"❌ Error en cliente Vexa: {e}")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()
