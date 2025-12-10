from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from datetime import datetime
from services.auto_service import procesar_placa

class PlacaDetectadaEvent(BaseModel):
    placa: str
    color: str
    modelo: str    

router = APIRouter()

@router.post("/event/placa-detectada")
async def recibir_placa_detectada(event: PlacaDetectadaEvent):
    try:
        
        mensaje_respuesta = procesar_placa(
            placa=event.placa,
            color=event.color,
            modelo=event.modelo
        )
        
        print(f"EVENTO RECIBIDO: Placa {event.placa}")
        
        return {"message": mensaje_respuesta}

    except Exception as e:
        print(f"Error procesando el evento: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Fallo al registrar el evento de placa en la DB."
        )