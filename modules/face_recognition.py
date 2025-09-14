from deepface import DeepFace
import numpy as np
from PIL import Image, ImageEnhance
from io import BytesIO
import cv2

def preprocess_image(image_bytes):
    """
    Preprocesa la imagen para mejorar el reconocimiento facial.
    """
    try:
        # Convierte bytes a imagen PIL
        img = Image.open(BytesIO(image_bytes)).convert("RGB")
        
        # Convierte a OpenCV para procesamiento
        img_cv = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        
        # Mejora el contraste de manera más agresiva
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
        if len(img_cv.shape) == 3:
            lab = cv2.cvtColor(img_cv, cv2.COLOR_BGR2LAB)
            lab[:,:,0] = clahe.apply(lab[:,:,0])
            img_cv = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        
        # Redimensiona si es muy pequeña (más permisivo)
        height, width = img_cv.shape[:2]
        if height < 150 or width < 150:  # Más permisivo que 224
            scale = max(150/height, 150/width)
            new_width = int(width * scale)
            new_height = int(height * scale)
            img_cv = cv2.resize(img_cv, (new_width, new_height), interpolation=cv2.INTER_CUBIC)
        
        # Aplica filtro gaussiano suave para reducir ruido
        img_cv = cv2.GaussianBlur(img_cv, (3, 3), 0)
        
        # Convierte de vuelta a PIL
        img_rgb = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB)
        return Image.fromarray(img_rgb)
    except Exception as e:
        print(f"Error in preprocessing: {e}")
        # Si falla el preprocesamiento, devuelve la imagen original
        return Image.open(BytesIO(image_bytes)).convert("RGB")

def has_face(image_bytes):
    """
    Verifica si la imagen contiene al menos una cara.
    """
    try:
        img = Image.open(BytesIO(image_bytes)).convert("RGB")
        img_array = np.array(img)
        
        # Usa DeepFace para detectar caras
        face_objs = DeepFace.extract_faces(
            img_path=img_array, 
            detector_backend="opencv",
            enforce_detection=False
        )
        return len(face_objs) > 0
    except Exception as e:
        print(f"Error detecting face: {e}")
        return False

def generate_embedding(image_bytes, model_name="Facenet"):
    """
    Genera el embedding de una imagen a partir de bytes.
    """
    try:
        # Verifica que la imagen tenga al menos una cara
        if not has_face(image_bytes):
            print("No face detected in image")
            return None
            
        # Preprocesa la imagen
        img = preprocess_image(image_bytes)
        img_array = np.array(img)
        
        # Genera embedding con el modelo especificado
        embedding = DeepFace.represent(
            img_path=img_array, 
            model_name=model_name, 
            enforce_detection=False,  # Más permisivo
            detector_backend="opencv"  # Más rápido y menos estricto
        )[0]["embedding"]
        return np.array(embedding)
    except Exception as e:
        print(f"Error generating embedding: {e}")
        return None

def compare_embeddings(emb1, emb2):
    """
    Calcula la distancia euclidiana entre dos embeddings.
    """
    if emb1 is None or emb2 is None:
        return float('inf')
    return np.linalg.norm(emb1 - emb2)

def verify_user(input_bytes, stored_bytes, threshold=0.35):
    """
    Verifica si la imagen enviada coincide con la imagen almacenada.
    Usa múltiples modelos para mayor precisión y requiere consenso.
    """
    models = ["Facenet", "VGG-Face", "OpenFace"]
    distances = []
    model_results = []
    
    for model in models:
        try:
            emb_input = generate_embedding(input_bytes, model)
            emb_stored = generate_embedding(stored_bytes, model)
            
            if emb_input is not None and emb_stored is not None:
                distance = compare_embeddings(emb_input, emb_stored)
                distances.append(distance)
                model_results.append(distance < threshold)
        except Exception as e:
            print(f"Error with model {model}: {e}")
            continue
    
    if not distances:
        return False
    
    # Requiere que al menos 2 de 3 modelos estén de acuerdo
    positive_votes = sum(model_results)
    total_models = len(model_results)
    
    # Usa el promedio de las distancias de los modelos que funcionaron
    avg_distance = np.mean(distances)
    
    print(f"Average distance: {avg_distance}, Threshold: {threshold}")
    print(f"Model consensus: {positive_votes}/{total_models} models agree")
    
    # Requiere consenso de al menos 2 modelos Y distancia promedio baja
    return positive_votes >= 2 and avg_distance < threshold

def verify_user_simple(input_bytes, stored_bytes, threshold=0.4):
    """
    Versión simplificada para casos donde el método múltiple falla.
    Usa Facenet con validación adicional.
    """
    try:
        # Intenta con Facenet primero
        emb_input = generate_embedding(input_bytes, "Facenet")
        emb_stored = generate_embedding(stored_bytes, "Facenet")
        
        if emb_input is None or emb_stored is None:
            return False
            
        distance = compare_embeddings(emb_input, emb_stored)
        print(f"Simple verification distance: {distance}, Threshold: {threshold}")
        
        # Requiere distancia muy baja para el método simple
        return distance < threshold
    except Exception as e:
        print(f"Error in simple verification: {e}")
        return False

def verify_user_ultra_permissive(input_bytes, stored_bytes, threshold=0.5):
    """
    Versión de último recurso con validación estricta.
    """
    try:
        # Intenta con OpenFace primero
        emb_input = generate_embedding(input_bytes, "OpenFace")
        emb_stored = generate_embedding(stored_bytes, "OpenFace")
        
        if emb_input is None or emb_stored is None:
            # Si OpenFace falla, intenta con Facenet sin preprocesamiento
            try:
                img_input = Image.open(BytesIO(input_bytes)).convert("RGB")
                img_stored = Image.open(BytesIO(stored_bytes)).convert("RGB")
                
                emb_input = DeepFace.represent(
                    img_path=np.array(img_input), 
                    model_name="Facenet", 
                    enforce_detection=False,
                    detector_backend="opencv"
                )[0]["embedding"]
                
                emb_stored = DeepFace.represent(
                    img_path=np.array(img_stored), 
                    model_name="Facenet", 
                    enforce_detection=False,
                    detector_backend="opencv"
                )[0]["embedding"]
            except:
                return False
        
        distance = compare_embeddings(emb_input, emb_stored)
        print(f"Ultra-permissive verification distance: {distance}, Threshold: {threshold}")
        
        # Requiere distancia muy baja incluso para el método de último recurso
        return distance < threshold
    except Exception as e:
        print(f"Error in ultra-permissive verification: {e}")
        return False
