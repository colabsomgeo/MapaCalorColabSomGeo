from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

# Configurar CORS (ajustar se for necessário)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Conectar ao MongoDB (ajuste o URI para o seu banco de dados)
#client = MongoClient("mongodb+srv://carvalhosannyer:hM5H1hdxMZ7x9mTL@cluster0.feb5b.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
client = MongoClient("mongodb://localhost:27017/")
db = client["colabSomGeo"]
collection = db["captura_som"]

# Modelo de resposta
class AudioData(BaseModel):
    latitude: float
    longitude: float
    categoria: str
    max_dBA: float
    data: datetime

#Define uma rota GET no endpoint e que a resposta será uma lista de objetos
@app.get("/api/audios", response_model=List[AudioData])
#Define o parâmetro de consulta que é a categoria
def get_audios(categoria: Optional[str] = Query(None)):

    query = {"categoria": categoria} if categoria else {}
    resultados = collection.find(query)

    #Cria uma lista dados que será retornada
    dados = []
    
    for doc in resultados:
        #Constroi um objeto AudioData
        dados.append(AudioData(
            latitude=doc.get("latitude", 0.0),
            longitude=doc.get("longitude", 0.0),
            categoria=doc.get("categoria", "desconhecido"),
            max_dBA=doc.get("max_dBA", 0.0),
            data=doc.get("data", datetime.utcnow())
        ))
        #Retorna a lista de objetos AudioData como resposta JSON da API
    return dados

