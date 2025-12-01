from fastapi import FastAPI, UploadFile, File, HTTPException
from schemas import InvoiceData
from services import extract_invoice_data
from pydantic import ValidationError

app = FastAPI(title="SmartDoc API", description="AI Vision Extraction Tool")

@app.post("/extract", response_model=InvoiceData)
async def extract_data(file: UploadFile = File(...)):
    """
    Endpoint que recibe una imagen (Factura/Ticket), la procesa con GPT-4o
    y devuelve un JSON estructurado y validado.
    """
    try:
        # Leer los bytes de la imagen
        image_bytes = await file.read()
        
        # 1. Llamar al servicio de IA
        raw_data = extract_invoice_data(image_bytes)
        
        # 2. Validar con Pydantic (Esto asegura calidad)
        # Si la IA alucina o falta un campo, esto lanzará un error controlado.
        validated_data = InvoiceData(**raw_data)
        
        return validated_data

    except ValidationError as e:
        raise HTTPException(status_code=422, detail=f"Error de validación de datos: {e}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)