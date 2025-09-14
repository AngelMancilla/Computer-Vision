#!/usr/bin/env python3
"""
Script de inicio para el sistema de reconocimiento facial
"""
import os
import sys
from app import app

def main():
    """Función principal"""
    print("🔐 Sistema de Reconocimiento Facial")
    print("=" * 40)
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists('app.py'):
        print("❌ Error: No se encontró app.py")
        print("   Asegúrate de ejecutar este script desde el directorio del proyecto")
        sys.exit(1)
    
    # Crear directorios necesarios
    os.makedirs('uploads', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    
    print("✅ Directorios verificados")
    print("🚀 Iniciando servidor...")
    print(f"📱 Interfaz web: http://127.0.0.1:5000/ui")
    print("🔌 API: http://127.0.0.1:5000")
    print("⏹️  Presiona Ctrl+C para detener")
    print("=" * 40)
    
    try:
        app.run(debug=True, host='127.0.0.1', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Servidor detenido")
    except Exception as e:
        print(f"❌ Error al iniciar el servidor: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
