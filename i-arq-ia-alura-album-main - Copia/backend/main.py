# -*- coding: utf-8 -*-
import os
import sys

# Garante que o terminal use UTF-8 para evitar erros com caracteres especiais
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

app = FastAPI(title = 'API do album de figurinhas')

# Configuração do CORS para permitir que o frontend acesse a API
app.add_middleware(
    CORSMiddleware,
    allow_origins = ['*'], # Permite requisições de qualquer origem (útil para desenvolvimento local)
    allow_methods = ['*'], # Permite todos os métodos HTTP (GET, POST, PUT, DELETE, etc.)
    allow_headers = ['*'], # Permite todos os headers HTTP
    allow_credentials = True, # Permite o envio de credenciais (cookies, autenticação, etc.)
)

# Lista de figurinhas correspondente aos slots definidos no index.html
figurinhas_db = [
    {"id": 1, "nome": "Alan Turing", "imagem_url": "/imgs/01-alan-turing.jpg"},
    {"id": 2, "nome": "John McCarthy", "imagem_url": "/imgs/02-john-mccarthy.jpg"},
    {"id": 3, "nome": "Sam Altman", "imagem_url": "/imgs/03-sam.jpg"},
    {"id": 4, "nome": "Geoffrey Hinton", "imagem_url": "/imgs/04-Geoffrey.jpg"},
    {"id": 5, "nome": "Yann LeCun", "imagem_url": "/imgs/05-Yann.jpeg"},
    {"id": 6, "nome": "Guido van Rossum", "imagem_url": "/imgs/06-Guido.jpg"},
    {"id": 7, "nome": "Tim Peters", "imagem_url": "/imgs/07-Tim.jpeg"},
    {"id": 8, "nome": "Raymond Hettinger", "imagem_url": "/imgs/08-Ray.jpeg"},
    {"id": 9, "nome": "Travis Oliphant", "imagem_url": "/imgs/09-Travis.jpg"},
    {"id": 10, "nome": "Wes McKinney", "imagem_url": "/imgs/10-Wes.jpg"},
    {"id": 11, "nome": "Edgar F. Codd", "imagem_url": "/imgs/11-Edgar.jpeg"},
    {"id": 12, "nome": "Larry Ellison", "imagem_url": "/imgs/12-Larry.jpg"},
    {"id": 13, "nome": "Michael Widenius", "imagem_url": "/imgs/13-Michael.webp"},
    {"id": 14, "nome": "Salvatore Sanfilippo", "imagem_url": "/imgs/14-Salvatore.png"},
    {"id": 15, "nome": "Eliot Horowitz", "imagem_url": "/imgs/15-Eliot.png"},
    {"id": 16, "nome": "Linus Torvalds", "imagem_url": "/imgs/16-Linus.jpg"},
    {"id": 17, "nome": "Dennis Ritchie", "imagem_url": "/imgs/17-Dennis.png"},
    {"id": 18, "nome": "Richard Stallman", "imagem_url": "/imgs/18-Richard.jpg"},
    {"id": 19, "nome": "Bill Gates", "imagem_url": "/imgs/19-bill.jpg"},
    {"id": 20, "nome": "Steve Jobs", "imagem_url": "/imgs/20-Steve.webp"},
    {"id": 21, "nome": "Paulo Silveira", "imagem_url": "/imgs/21-Paulo.avif"},
    {"id": 22, "nome": "Guilherme Silveira", "imagem_url": "/imgs/22-Guilherme.jpeg"},
    {"id": 23, "nome": "Gustavo Guanabara", "imagem_url": "/imgs/23-Gus.png"},
    {"id": 24, "nome": "Maurício Aniche", "imagem_url": "/imgs/24-Mauricio.jpeg"},
    {"id": 25, "nome": "Andre David", "imagem_url": "/imgs/25-Andre.jpeg"},
    {"id": 26, "nome": "Guilherme Lima", "imagem_url": "/imgs/26-Guilherme.jpeg"},
    {"id": 27, "nome": "Gi Space Coding", "imagem_url": "/imgs/27-Gi.jpeg"},
    {"id": 28, "nome": "Vinicius Neves", "imagem_url": "/imgs/28-Vinicius.png"},
    {"id": 29, "nome": "Rafaela Ballerini", "imagem_url": "/imgs/29-Rafa.jpeg"},
    {"id": 30, "nome": "Anderson Luz Carvalho", "imagem_url": "/imgs/30-Anderson.jpg"},
]

# Rotas API
@app.get('/figurinhas')
def lista_figurinhas():
    return figurinhas_db

base_dir = os.path.dirname(os.path.abspath(__file__))
images_path = os.path.join(base_dir, "..", "..", "figurinhas-main")

if os.path.exists(images_path):
    app.mount("/imgs", StaticFiles(directory=images_path), name="imgs")
    print(f"✅ Diretorio de figurinhas montado com sucesso a partir de: {images_path}")
else:
    print(f"⚠️ Atencao: O diretorio de figurinhas {images_path} nao foi localizado.")