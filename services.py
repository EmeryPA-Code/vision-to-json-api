import os
import base64
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def encode_image(image_file):
    return base64.b64encode(image_file).decode('utf-8')

def extract_invoice_data(image_bytes):
    # 1. Codificar imagen a Base64
    base64_image = encode_image(image_bytes)

    # 2. Llamada a OpenAI (Multimodal)
    response = client.chat.completions.create(
        model="gpt-4o", # Usamos el modelo Vision
        messages=[
            {
                "role": "system",
                "content": "Eres un asistente experto en extracción de datos. Tu trabajo es analizar imágenes de facturas y extraer datos estructurados. Responde SOLO con un JSON válido."
            },
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Analiza esta imagen y extrae los datos de la factura. Usa el formato JSON estricto."},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        # Forzamos la salida JSON (Feature clave de OpenAI)
        response_format={"type": "json_object"},
        temperature=0
    )

    # 3. Procesar respuesta
    json_response = response.choices[0].message.content
    return json.loads(json_response)