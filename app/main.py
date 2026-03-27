from fastapi import FastAPI
import redis
import os

app = FastAPI()

# Configuração simplificada do Redis
cache = redis.Redis(host=os.getenv('REDIS_HOST', 'localhost'), port=6379, decode_responses=True)

@app.get("/health")
def health_check():
    return {"status": "ok", "environment": "docker"}

@app.get("/produtos")
def listar_produtos():
    # Lógica de Cache (Extra)
    cached_data = cache.get("lista_produtos")
    if cached_data:
        return {"data": cached_data, "source": "cache"}
    
    # Aqui viria a query ao Postgres via SQLAlchemy...
    produtos = [{"id": 1, "nome": "Teclado", "preco": 150.0}]
    
    cache.setex("lista_produtos", 30, str(produtos)) # Cache por 30 seg
    return {"data": produtos, "source": "database"}

@app.post("/produtos")
def criar_produto(nome: str, preco: float):
    # Lógica para salvar no Postgres via SQLAlchemy...
    cache.delete("lista_produtos") # Invalida o cache ao criar novo
    return {"message": f"Produto {nome} criado com sucesso!"}