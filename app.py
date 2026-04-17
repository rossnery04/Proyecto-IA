from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import base64
from io import BytesIO
from PIL import Image

app = Flask(__name__)
CORS(app)

# Credenciales Azure Custom Vision
PREDICTION_URL = "https://cvproyectoia-prediction.cognitiveservices.azure.com/customvision/v3.0/Prediction/34de64de-a78d-4bf1-ab5a-5d594546038c/detect/iterations/Iteration7/image"
PREDICTION_KEY = "BvJCrLtRPXo0iMnWotLZs2w9MNPQBD3auNoAY49cpDTw59TWzJWBJQQJ99CDACYeBjFXJ3w3AAAIACOGUtyQ"

@app.route('/')
def index():
    return "Servidor de análisis de daños en pavimento - Running"

@app.route('/api/detect', methods=['POST'])
def detect_damage():
    """
    Recibe imagen base64 y la envía a Azure Custom Vision
    Retorna: tipo de daño detectado, confianza y descripción
    """
    try:
        # Obtener imagen del request
        data = request.json
        image_base64 = data.get('image')
        
        if not image_base64:
            return jsonify({'error': 'No image provided'}), 400
        
        # Decodificar base64 a bytes
        image_data = base64.b64decode(image_base64.split(',')[1] if ',' in image_base64 else image_base64)
        
        # Validar que sea imagen válida
        try:
            img = Image.open(BytesIO(image_data))
            img.verify()
        except:
            return jsonify({'error': 'Invalid image format'}), 400
        
        # Enviar a Azure Custom Vision
        headers = {
            'Prediction-Key': PREDICTION_KEY,
            'Content-Type': 'application/octet-stream'
        }
        
        response = requests.post(
            PREDICTION_URL,
            headers=headers,
            data=image_data,
            timeout=30
        )
        
        if response.status_code != 200:
            return jsonify({'error': f'Azure error: {response.status_code}'}), 500
        
        predictions = response.json()
        
        # Procesar resultados
        result = process_predictions(predictions)
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def process_predictions(azure_response):
    """
    Procesa la respuesta de Azure Custom Vision
    Retorna: resumen simple del análisis
    """
    detections = azure_response.get('predictions', [])
    
    if not detections:
        return {
            'status': 'success',
            'result': 'Lisa',
            'description': 'No se detectaron daños en el pavimento',
            'confidence': 100,
            'details': []
        }
    
    # Filtrar por confianza y agrupar por tipo
    high_confidence_detections = [d for d in detections if d.get('probability', 0) > 0.3]
    
    if not high_confidence_detections:
        return {
            'status': 'success',
            'result': 'Lisa',
            'description': 'No se detectaron daños significativos',
            'confidence': 100,
            'details': []
        }
    
    # Agrupar por tipo de daño
    baches = [d for d in high_confidence_detections if d.get('tagName', '').lower() == 'bache']
    grietas = [d for d in high_confidence_detections if d.get('tagName', '').lower() == 'grietas']
    
    # Determinar resultado principal
    if baches and grietas:
        max_bache = max([d.get('probability', 0) for d in baches])
        max_grieta = max([d.get('probability', 0) for d in grietas])
        
        if max_bache > max_grieta:
            result_type = 'Bache'
            confidence = max_bache
            count = len(baches)
        else:
            result_type = 'Grieta'
            confidence = max_grieta
            count = len(grietas)
    elif baches:
        result_type = 'Bache'
        confidence = max([d.get('probability', 0) for d in baches])
        count = len(baches)
    elif grietas:
        result_type = 'Grieta'
        confidence = max([d.get('probability', 0) for d in grietas])
        count = len(grietas)
    else:
        result_type = 'Lisa'
        confidence = 100
        count = 0
    
    # Preparar descripción
    if result_type == 'Bache':
        description = f"Se detectaron {count} bache(s) en el pavimento"
    elif result_type == 'Grieta':
        description = f"Se detectaron {count} grieta(s) en el pavimento"
    else:
        description = "El pavimento se encuentra en buen estado"
    
    return {
        'status': 'success',
        'result': result_type,
        'description': description,
        'confidence': round(confidence * 100, 1),
        'details': {
            'baches_detected': len(baches),
            'grietas_detected': len(grietas),
            'total_detections': len(high_confidence_detections)
        }
    }

if __name__ == '__main__':
    print("Iniciando servidor en http://localhost:5000")
    print("Abre index.html en tu navegador")
    app.run(debug=True, port=5000, host='127.0.0.1')
