from pydantic import BaseModel, Field
from typing import List, Optional

# Definimos la estructura exacta que queremos extraer.
# Imagina que procesamos Facturas o Tickets (un caso de uso muy común).

class LineItem(BaseModel):
    description: str = Field(..., description="Descripción del producto o servicio")
    quantity: int = Field(..., description="Cantidad comprada")
    price: float = Field(..., description="Precio unitario")

class InvoiceData(BaseModel):
    merchant_name: str = Field(..., description="Nombre del comercio o empresa")
    date: str = Field(..., description="Fecha de la factura en formato YYYY-MM-DD")
    total_amount: float = Field(..., description="Monto total de la factura")
    currency: str = Field(..., description="Moneda (EUR, USD, etc.)")
    items: List[LineItem] = Field(..., description="Lista de ítems comprados")
    is_handwritten: bool = Field(False, description="True si el documento parece manuscrito")