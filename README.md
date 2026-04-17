# Sistema de Detección de Daños en Pavimento
## Análisis con Azure Custom Vision

---

## 📋 Descripción del Proyecto

Sistema web basado en Inteligencia Artificial que detecta automáticamente daños en el pavimento (baches y grietas) a partir de imágenes. Utiliza Azure Custom Vision como motor de detección y proporciona un análisis simple: **Bache**, **Grieta** o **Lisa** (en buen estado).

**Sustentado por:**
- Ledy Muñoz Rodríguez (2024-2569)
- Ivana Encarnación De Ortiz (2023-1818)
- Rossnery Shantal Fidel Santos (2025-0973)

**Docente:** Ramón Emmanuel Álvarez Santana  
**Materia:** Inteligencia Artificial  
**Tema:** Proyecto de IA - Daños en el Pavimento

---

## 🚀 Requisitos Previos

1. **Python 3.8 o superior** instalado en tu máquina
2. **pip** (gestor de paquetes de Python)
3. Conexión a Internet (para comunicarse con Azure)

---

## 📦 Instalación

### Paso 1: Instalar las dependencias

Abre una terminal/CMD en la carpeta del proyecto y ejecuta:

```bash
pip install -r requirements.txt
```

Esto instalará:
- Flask (servidor web)
- Flask-CORS (manejo de CORS)
- Requests (cliente HTTP)
- Pillow (procesamiento de imágenes)

### Paso 2: Iniciar el servidor

En la misma carpeta, ejecuta:

```bash
python app.py
```

Deberías ver:

```
Iniciando servidor en http://localhost:5000
Abre index.html en tu navegador
 * Running on http://127.0.0.1:5000
```

---

## 🌐 Usar la Aplicación

### Opción 1: Abrir directamente (Recomendado)

1. En la misma carpeta, busca **index.html**
2. **Haz doble clic** para abrirlo en tu navegador predeterminado
3. ¡La aplicación está lista para usar!

### Opción 2: Abrir desde navegador

1. Abre tu navegador (Chrome, Firefox, Edge, Safari)
2. Ve a: `http://localhost:5000`
3. Deberías ver el mensaje: "Servidor de análisis de daños en pavimento - Running"

---

## 💻 Uso de la Interfaz

### Paso a Paso:

1. **Sube una imagen:**
   - Haz clic en el área de carga
   - Selecciona una imagen de una calle/pavimento
   - O arrastra y suelta la imagen

2. **Analiza la imagen:**
   - Haz clic en el botón **"Analizar Imagen"**
   - Espera a que se procese (2-5 segundos)

3. **Obtén el resultado:**
   - **Verde (Lisa):** El pavimento está en buen estado
   - **Rojo (Bache):** Se detectó un bache
   - **Amarillo (Grieta):** Se detectó una grieta
   - **Confianza:** Porcentaje de certeza del análisis

4. **Analiza otra imagen:**
   - Haz clic en **"Limpiar"** para comenzar nuevamente

---

## 🔧 Configuración Técnica

### Credenciales Azure Custom Vision

El servidor usa el endpoint de Azure Custom Vision:

```
URL: https://cvproyectoia-prediction.cognitiveservices.azure.com/customvision/v3.0/Prediction/34de64de-a78d-4bf1-ab5a-5d594546038c/detect/iterations/Iteration7/image
Prediction-Key: BvJCrLtRPXo0iMnWotLZs2w9MNPQBD3auNoAY49cpDTw59TWzJWBJQQJ99CDACYeBjFXJ3w3AAAIACOGUtyQ
```

**Nota:** Las credenciales están embebidas en `app.py`. Para producción, se recomienda usar variables de entorno.

---

## 📊 Modelo de IA Utilizado

**Iteración 7** - Azure Custom Vision Object Detection

### Métricas:
- **Precisión General:** 66.7%
- **Baches:** 81.3% de precisión, 92.9% de recall
- **Grietas:** 50.0% de precisión, 41.2% de recall
- **mAP:** 68.2%

### Entrenamiento:
- Tipo: Advanced Training (6 horas)
- Dataset: RDD2022 + imágenes externas
- Threshold: 86% (prioriza confianza)

---

## 🐛 Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'flask'"

**Solución:**
```bash
pip install -r requirements.txt
```

### Error: "Port 5000 already in use"

**Solución:** Cambia el puerto en `app.py` línea final:
```python
app.run(debug=True, port=5001, host='127.0.0.1')
```

### Error: "CORS blocked"

Esto no debería ocurrir si el servidor está corriendo. Verifica que:
1. El servidor esté iniciado (`python app.py`)
2. La URL sea `http://localhost:5000` (no `https`)

### Imagen no se analiza

- Asegúrate que sea una imagen válida (JPG, PNG, GIF, WebP)
- Intenta con una imagen más clara
- Verifica que tengas conexión a Internet

---

## 📁 Estructura de Archivos

```
proyecto/
├── app.py                 # Servidor Flask con lógica de Azure
├── index.html            # Interfaz web
├── requirements.txt      # Dependencias Python
└── README.md            # Este archivo
```

---

## 🔐 Consideraciones de Seguridad

⚠️ **IMPORTANTE para Producción:**

- Las credenciales de Azure están en el código (solo para desarrollo)
- En producción, usa variables de entorno:

```python
import os
PREDICTION_KEY = os.getenv('AZURE_PREDICTION_KEY')
```

- Implementa autenticación en `/api/detect`
- Limita el tamaño de las imágenes (máx 10MB)
- Usa HTTPS en lugar de HTTP

---

## 📞 Soporte

Si tienes problemas:

1. Verifica que Python esté correctamente instalado: `python --version`
2. Verifica que Flask esté instalado: `pip list | grep Flask`
3. Asegúrate que el puerto 5000 esté disponible
4. Prueba con una imagen diferente
5. Reinicia el servidor

---

## 📄 Licencia

Proyecto educativo - Materia: Inteligencia Artificial  
Instituto: [Tu Instituto]  
Año: 2024-2025

---

**¡Listo para analizar daños en el pavimento con IA! 🛣️✨**
