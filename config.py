"""
Configuración del sistema de reconocimiento facial
"""
import os

class Config:
    """Configuración base"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-change-this-in-production'
    
    # Configuración de la base de datos
    DB_FILE = 'db.json'
    
    # Configuración de archivos
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}
    
    # Configuración de reconocimiento facial
    FACE_RECOGNITION_THRESHOLDS = {
        'main': 0.35,
        'simple': 0.4,
        'fallback': 0.5
    }
    
    # Configuración de encriptación
    ENCRYPTION_KEY_FILE = 'encryption.key'
    
    # Configuración del servidor
    HOST = '127.0.0.1'
    PORT = 5000
    DEBUG = True

class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    HOST = '0.0.0.0'
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'change-this-in-production'

class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True
    HOST = '127.0.0.1'

# Configuración por defecto
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
