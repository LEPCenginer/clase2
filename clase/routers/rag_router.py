from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import Optional
import os
from services import rag_service

router = APIRouter()


@router.post("/rag-chat")
async def rag_chat(message: str = Form(...), file: Optional[UploadFile] = File(None)):
    text = None

    if file is not None:
        try:
            content = await file.read()
            text = content.decode("utf-8")
            # Si el archivo fue enviado pero está vacío, tratarlo como si no se hubiera enviado
            print(f"Contenido del archivo recibido: {text}")
            if not text or text.strip() == "":
                text = None
        except Exception:
            raise HTTPException(status_code=400, detail="Error leyendo el archivo enviado. Asegúrese de enviar un .txt válido")
    else:
        base = os.path.dirname(__file__)  
        proyecto = os.path.abspath(os.path.join(base, ".."))
        doc_path = os.path.join(proyecto, "documento.txt")
        try:
            with open(doc_path, "r", encoding="utf-8") as f:
                text = f.read()
        except Exception:
            raise HTTPException(status_code=400, detail="No se envió archivo y no se encontró documento.txt en el servidor")

    response = rag_service.get_chat_response(message, text)
    return {"response": response}