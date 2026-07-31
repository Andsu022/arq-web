# Documentação Técnica - Alura Album

## 1. Visão Geral

Este projeto é uma aplicação web interativa em que um álbum digital simula a experiência de um álbum de figurinhas físico. A interface é construída no frontend com HTML, CSS e JavaScript, enquanto o backend é implementado em Python com FastAPI.

A aplicação tem como objetivo principal demonstrar:

- navegação de páginas em estilo livro;
- integração entre frontend e backend via API REST;
- carregamento dinâmico de figurinhas;
- uso de recursos modernos do navegador, como Web Audio API.

---

## 2. Arquitetura do Projeto

### 2.1 Componentes

- Frontend
  - Responsável pela interface do álbum.
  - Controla a navegação entre páginas, eventos de interação e efeitos visuais.
  - Consome a API do backend para preencher os slots com imagens e nomes.

- Backend
  - Implementado com FastAPI.
  - Expõe um endpoint REST para retornar a lista de figurinhas.
  - Serve arquivos estáticos de imagem para o frontend.

### 2.2 Fluxo de execução

1. O usuário abre o frontend no navegador.
2. O script JavaScript inicializa o álbum e tenta carregar os dados das figurinhas.
3. O frontend envia uma requisição para o endpoint /figurinhas no backend.
4. O backend responde com uma lista de objetos JSON contendo id, nome e imagem_url.
5. O frontend preenche os slots correspondentes do álbum com imagens e textos.

---

## 3. Estrutura de Pastas

```text
.
├── backend/
│   └── main.py
├── frontend/
│   ├── app.js
│   ├── index.html
│   └── style.css
├── requirements.txt
└── README.md
```

---

## 4. Detalhes do Backend

### 4.1 Arquivo principal

O arquivo [backend/main.py](backend/main.py) é o ponto de entrada da API.

### 4.2 Funcionalidades implementadas

- criação do objeto FastAPI;
- configuração de CORS para permitir requisições locais;
- definição de uma lista estática de figurinhas;
- exposição do endpoint GET /figurinhas;
- montagem de um diretório estático para servir imagens.

### 4.3 Endpoint disponível

#### GET /figurinhas

Retorna um array JSON com os dados das figurinhas.

Exemplo de resposta:

```json
[
  {
    "id": 1,
    "nome": "Alan Turing",
    "imagem_url": "/imgs/01-alan-turing.jpg"
  }
]
```

### 4.4 Servindo imagens

As imagens são servidas pelo FastAPI por meio de StaticFiles, a partir de um diretório externo chamado figurinhas-main, que deve estar acessível no ambiente local.

---

## 5. Detalhes do Frontend

### 5.1 Arquivo principal

O arquivo [frontend/app.js](frontend/app.js) concentra a lógica principal da aplicação.

### 5.2 Responsabilidades principais

- inicialização da biblioteca St.PageFlip;
- criação da experiência de folheio do álbum;
- captura de eventos de mouse, teclado e toque;
- carregamento assíncrono das figurinhas da API;
- inserção dinâmica de imagens nos slots do álbum;
- geração de efeitos sonoros com Web Audio API.

### 5.3 Integração com a API

O frontend usa o endpoint:

```javascript
const API_BASE_URL = "http://localhost:8000";
```

E faz uma requisição para:

```javascript
fetch(`${API_BASE_URL}/figurinhas`)
```

### 5.4 Preenchimento dos slots

Os slots do HTML possuem classes e identificadores que permitem localizar o número da figurinha. O script faz a correspondência entre o ID do slot e o ID retornado pela API para inserir a imagem relevante.

---

## 6. Dependências

O projeto utiliza as dependências listadas em [requirements.txt](requirements.txt).

Dependências principais:

- fastapi
- uvicorn
- starlette
- pydantic

---

## 7. Como executar localmente

### 7.1 Criar ambiente virtual

```bash
python -m venv .venv
```

### 7.2 Ativar o ambiente virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 7.3 Instalar dependências

```bash
pip install -r requirements.txt
```

### 7.4 Iniciar o backend

```bash
uvicorn backend.main:app --reload
```

### 7.5 Abrir o frontend

O frontend pode ser aberto diretamente no arquivo [frontend/index.html](frontend/index.html), ou servido por uma extensão local como Live Server.

---

## 8. Pontos de Atenção

- O backend depende de um diretório de imagens chamado figurinhas-main, localizado fora da pasta backend, para servir as figurinhas.
- Se as imagens não carregarem, verifique se esse diretório existe e se o caminho configurado está correto.
- O frontend precisa que o backend esteja rodando na porta 8000 para consumir os dados corretamente.
- O projeto usa CORS liberalmente para desenvolvimento local, o que pode não ser ideal para ambientes de produção.

---

## 9. Melhorias Futuras

Algumas melhorias possíveis para evoluir o projeto:

- substituir a lista estática de figurinhas por um banco de dados;
- separar melhor as responsabilidades entre frontend e backend;
- adicionar testes automatizados;
- melhorar a segurança do CORS para produção;
- implementar autenticação ou persistência de progresso do álbum.

---

## 10. Resumo

Este projeto combina um frontend interativo com um backend leve em FastAPI para oferecer uma experiência de álbum digital dinâmica. A documentação técnica acima descreve sua estrutura, fluxo de funcionamento e os principais pontos de execução e integração.
