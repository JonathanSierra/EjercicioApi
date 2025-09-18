from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Perrito(BaseModel):
    id: int
    nombre: str
    edad: int
    raza: str
    

perritos: list[Perrito] = []

@app.get("/perritos/")
def obtener_Perritos():
    return perritos

@app.post("/perritos/")
def registrar_Perritos(perrito: Perrito):
    perritos.append(perrito)
    return("message:" "Perrito creado")

@app.get("/perrito/{perrito_id}")
def buscar_Perrito(perrito_id: int):
    for perrito in perritos:        
        if perrito.id == perrito_id:
            return perrito
    return{"error": "perrito no encontrado"}

@app.put("/perritos/{perrito_id}")
def actualizar_Perrito(perrito_id: int, nuevo_perrito: Perrito):
    for i, perrito in enumerate(perritos):
        if perrito.id == perrito_id:
            perritos[i]=nuevo_perrito
            return {"mensaje":"perrito actualizado", "perrito":nuevo_perrito}
    return{"error":"perrito no encontrado"}

@app.delete("/perritos/{perrito_id}")
def adoptar_Perrito(perrito_id: int):
    for i, perrito in enumerate(perritos):
        if perrito.id == perrito_id:
            perritos.pop(i)
            return {"mensaje":"perrito eliminado"}
    return{"error":"perrito no encontrado"}