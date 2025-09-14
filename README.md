# 🔐 Sistema de Reconocimiento Facial con Flask

Un sistema completo de autenticación basado en reconocimiento facial que permite registrar usuarios y verificar su identidad usando la cámara del dispositivo.

## ✨ Características

- **🎥 Captura en tiempo real**: Usa la cámara del dispositivo para capturar fotos
- **🔒 Encriptación segura**: Las imágenes se almacenan encriptadas
- **🤖 IA avanzada**: Utiliza múltiples modelos de DeepFace para mayor precisión
- **⚡ Sistema de consenso**: Requiere acuerdo de múltiples modelos para mayor seguridad
- **🎨 Interfaz moderna**: UI responsiva con indicadores de carga
- **🛡️ Validación robusta**: Detecta caras y valida imágenes antes del procesamiento

## 🚀 Instalación y Configuración

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd Computer-Vision
```

### 2. Crear entorno virtual
```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate

# En macOS/Linux:
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación
```bash
python app.py
```

La aplicación estará disponible en: `http://127.0.0.1:5000`

## 📱 Uso del Sistema

### Interfaz Web
1. Abre `http://127.0.0.1:5000/ui` en tu navegador
2. **Para registrar un usuario:**
   - Ingresa un nombre de usuario
   - Haz clic en "Start Camera"
   - Captura una foto clara de tu rostro
   - Haz clic en "Enroll User"

3. **Para autenticarse:**
   - Ingresa el nombre de usuario registrado
   - Haz clic en "Start Camera"
   - Captura una foto de tu rostro
   - Haz clic en "Authenticate"

### API REST

#### Registrar Usuario
```bash
curl -X POST http://127.0.0.1:5000/enroll \
  -H "Content-Type: application/json" \
  -d '{
    "username": "usuario123",
    "image": "base64_encoded_image"
  }'
```

#### Autenticar Usuario
```bash
curl -X POST http://127.0.0.1:5000/auth \
  -H "Content-Type: application/json" \
  -d '{
    "username": "usuario123",
    "image": "base64_encoded_image"
  }'
```

## 🏗️ Arquitectura del Proyecto

```
Computer-Vision/
├── app.py                          # Aplicación principal Flask
├── requirements.txt                # Dependencias Python
├── db.json                        # Base de datos JSON (usuarios)
├── encryption.key                 # Clave de encriptación (generada automáticamente)
├── modules/                       # Módulos del sistema
│   ├── face_recognition.py        # Lógica de reconocimiento facial
│   ├── encryption.py              # Encriptación/desencriptación
│   └── db_handler.py              # Manejo de base de datos
├── templates/                     # Plantillas HTML
│   └── index.html                 # Interfaz web principal
└── uploads/                       # Imágenes temporales (si las hay)
```

## 🔧 Configuración Avanzada

### Umbrales de Reconocimiento
Los umbrales se pueden ajustar en `modules/face_recognition.py`:

- **Método principal**: 0.35 (más estricto)
- **Método simple**: 0.4 (moderado)
- **Método de respaldo**: 0.5 (más permisivo)

### Modelos de IA Utilizados
- **Facenet**: Modelo principal para embeddings
- **VGG-Face**: Modelo alternativo
- **OpenFace**: Modelo de respaldo

## 🛡️ Seguridad

- **Encriptación**: Las imágenes se almacenan encriptadas usando Fernet
- **Validación de caras**: Solo procesa imágenes con caras detectadas
- **Consenso de modelos**: Requiere acuerdo de múltiples modelos
- **Límites de tamaño**: Máximo 10MB por imagen
- **Validación de entrada**: Sanitización de datos de usuario

## 📋 Requisitos del Sistema

- Python 3.7+
- Cámara web (para captura de fotos)
- Navegador moderno con soporte para `getUserMedia`
- 2GB RAM mínimo (para modelos de IA)

## 🐛 Solución de Problemas

### Error: "No face detected"
- Asegúrate de que tu rostro esté bien iluminado
- Mantén una distancia adecuada de la cámara
- Evita ángulos extremos

### Error: "Camera not accessible"
- Verifica que la cámara no esté siendo usada por otra aplicación
- Asegúrate de dar permisos de cámara al navegador
- Usa HTTPS en producción

### Error: "Model loading failed"
- Verifica que todas las dependencias estén instaladas
- Asegúrate de tener conexión a internet (para descargar modelos)
- Revisa los logs del servidor para más detalles

## 📝 Logs y Debugging

El sistema incluye logs detallados que muestran:
- Distancias calculadas por cada modelo
- Consenso entre modelos
- Errores de procesamiento
- Tiempo de procesamiento

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 👨‍💻 Autor

Desarrollado como parte del Proyecto 6: Computer Vision

AngelMancilla
---

**Nota**: Este sistema es para fines educativos y de demostración. Para uso en producción, considera implementar medidas de seguridad adicionales.