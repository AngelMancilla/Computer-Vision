#!/usr/bin/env python3
"""
Ejemplo de uso de la API del sistema de reconocimiento facial
"""
import requests
import base64
import json

# Configuración
API_BASE_URL = "http://127.0.0.1:5000"

def encode_image_to_base64(image_path):
    """Convierte una imagen a base64"""
    try:
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    except FileNotFoundError:
        print(f"❌ Error: No se encontró la imagen {image_path}")
        return None

def enroll_user(username, image_path):
    """Registra un nuevo usuario"""
    print(f"📝 Registrando usuario: {username}")
    
    image_base64 = encode_image_to_base64(image_path)
    if not image_base64:
        return False
    
    data = {
        "username": username,
        "image": image_base64
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/enroll", json=data)
        result = response.json()
        
        if response.status_code == 200:
            print(f"✅ Usuario registrado exitosamente: {result['message']}")
            return True
        else:
            print(f"❌ Error al registrar usuario: {result['error']}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar al servidor")
        print("   Asegúrate de que el servidor esté ejecutándose")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def authenticate_user(username, image_path):
    """Autentica un usuario"""
    print(f"🔐 Autenticando usuario: {username}")
    
    image_base64 = encode_image_to_base64(image_path)
    if not image_base64:
        return False
    
    data = {
        "username": username,
        "image": image_base64
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/auth", json=data)
        result = response.json()
        
        if response.status_code == 200:
            print(f"✅ Autenticación exitosa: {result['message']}")
            return True
        else:
            print(f"❌ Error en autenticación: {result['error']}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se pudo conectar al servidor")
        print("   Asegúrate de que el servidor esté ejecutándose")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def main():
    """Función principal de ejemplo"""
    print("🔐 Ejemplo de uso de la API de Reconocimiento Facial")
    print("=" * 60)
    
    # Ejemplo de registro
    print("\n1. Registrando usuario...")
    enroll_user("usuario_ejemplo", "ejemplo_rostro.jpg")
    
    # Ejemplo de autenticación
    print("\n2. Autenticando usuario...")
    authenticate_user("usuario_ejemplo", "ejemplo_rostro_verificacion.jpg")
    
    print("\n" + "=" * 60)
    print("💡 Notas:")
    print("   - Reemplaza 'ejemplo_rostro.jpg' con la ruta de tu imagen")
    print("   - Asegúrate de que el servidor esté ejecutándose")
    print("   - Las imágenes deben contener caras claramente visibles")

if __name__ == "__main__":
    main()
