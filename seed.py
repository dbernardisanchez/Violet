from pymongo import MongoClient
import os
from dotenv import load_dotenv  # 👈 NUEVA LÍNEA

# Cargar variables de entorno
load_dotenv()  # 👈 NUEVA LÍNEA

# Configuración de MongoDB Atlas
MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/libreria_evangeline")

try:
    client = MongoClient(MONGO_URI)
    # Verificar la conexión
    client.admin.command('ping')
    print("✅ Conectado a MongoDB Atlas exitosamente")
    db = client.get_default_database()
except Exception as e:
    print(f"❌ Error conectando a MongoDB: {e}")
    # Fallback a base de datos local si hay error
    client = MongoClient("mongodb://localhost:27017/")
    db = client.libreria_evangeline
# Limpiar la colección existente
