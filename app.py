from flask import Flask, request, render_template, jsonify
from modules.encryption import encrypt_image, decrypt_image
from modules.db_handler import add_user, get_user
from modules.face_recognition import verify_user, verify_user_simple, verify_user_ultra_permissive, has_face
import base64
import os

app = Flask(__name__)

# Ensure templates directory exists
os.makedirs('templates', exist_ok=True)

@app.route('/')
def index():
    return jsonify({'message': 'Hello, World!'}), 200

@app.route('/enroll', methods=['POST'])
def enroll():
    try:
        if not request.json:
            return jsonify({'error': 'JSON data required'}), 400
            
        if 'username' not in request.json or 'image' not in request.json:
            return jsonify({'error': 'Username and image are required'}), 400

        username = request.json['username']
        image = request.json['image']
        
        # Validate username
        if not username or not isinstance(username, str) or len(username.strip()) == 0:
            return jsonify({'error': 'Invalid username'}), 400
            
        # Validate image data
        if not image or not isinstance(image, str):
            return jsonify({'error': 'Invalid image data'}), 400
            
        try:
            image_bytes = base64.b64decode(image)
        except Exception as e:
            return jsonify({'error': 'Invalid base64 image data'}), 400
            
        # Validate image size (max 10MB)
        if len(image_bytes) > 10 * 1024 * 1024:
            return jsonify({'error': 'Image too large. Maximum size is 10MB'}), 400
        
        # Verifica que la imagen tenga al menos una cara
        if not has_face(image_bytes):
            return jsonify({'error': 'No face detected in image. Please take a photo with a clear face visible.'}), 400
            
        encrypted_image = encrypt_image(image_bytes)
        if not add_user(username.strip(), encrypted_image):
            return jsonify({'error': 'User already enrolled'}), 409
        return jsonify({'message': 'Enroll successful'}), 200
        
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500

@app.route('/ui')
def ui():
    return render_template("index.html")

@app.route('/auth', methods=['POST'])
def auth():
    try:
        if not request.json:
            return jsonify({'error': 'JSON data required'}), 400
            
        if 'username' not in request.json or 'image' not in request.json:
            return jsonify({'error': 'Username and image required'}), 400

        username = request.json['username']
        image_b64 = request.json['image']
        
        # Validate username
        if not username or not isinstance(username, str) or len(username.strip()) == 0:
            return jsonify({'error': 'Invalid username'}), 400
            
        # Validate image data
        if not image_b64 or not isinstance(image_b64, str):
            return jsonify({'error': 'Invalid image data'}), 400
            
        user = get_user(username.strip())
        if not user:
            return jsonify({'error': 'User not found'}), 404

        try:
            stored_bytes = decrypt_image(user['encrypted_image'])
            input_bytes = base64.b64decode(image_b64)
        except Exception as e:
            return jsonify({'error': 'Error processing image data'}), 400

        # Verifica que ambas imágenes tengan caras
        if not has_face(input_bytes):
            return jsonify({'error': 'No face detected in input image'}), 400
        
        if not has_face(stored_bytes):
            return jsonify({'error': 'No face detected in stored image'}), 400

        try:
            # Intenta primero con el método mejorado (múltiples modelos)
            if verify_user(input_bytes, stored_bytes):
                return jsonify({'message': 'Auth successful'}), 200
            
            # Si falla, intenta con el método simple como fallback
            if verify_user_simple(input_bytes, stored_bytes):
                return jsonify({'message': 'Auth successful (fallback method)'}), 200
            
            # Si aún falla, intenta con el método ultra-permisivo
            if verify_user_ultra_permissive(input_bytes, stored_bytes):
                return jsonify({'message': 'Auth successful (ultra-permissive method)'}), 200
            else:
                return jsonify({'error': 'Auth failed - face not recognized'}), 401
        except Exception as e:
            return jsonify({'error': f'Face recognition error: {str(e)}'}), 500
            
    except Exception as e:
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
