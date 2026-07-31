# 🏆 Alura Album - Copa do Mundo Tech

Um aplicativo web interativo que simula um álbum de figurinhas físico dedicado aos pioneiros e gigantes da tecnologia. Este projeto foi desenvolvido como parte da **Imersão Arquitetura Web** da **Alura**.

---

## 🎯 Objetivo do Projeto

O objetivo principal deste projeto é criar uma experiência rica, imersiva e performática de um álbum de figurinhas digital. Ele demonstra boas práticas de desenvolvimento web frontend, incluindo:
* Manipulação avançada do DOM e integração de bibliotecas de terceiros (`St.PageFlip`).
* Comunicação assíncrona com APIs para carregamento dinâmico de dados.
* Síntese de áudio de alta performance diretamente no navegador via Web Audio API.

---

## 🚀 Funcionalidades

### 1. Efeito Físico de Folheamento (3D PageFlip)
* O álbum simula a experiência de folhear um livro físico com sombras e dobras realistas.
* Suporta navegação por arraste (mouse e gestos de toque em dispositivos móveis) e por cliques nos cantos das páginas ou botões dedicados.

### 2. Integração Dinâmica com Backend (API FastAPI)
* O frontend conecta-se dinamicamente a uma API FastAPI local (`http://localhost:8000/figurinhas`).
* Ao iniciar, busca as imagens e nomes dos cromos e os insere dinamicamente nos slots correspondentes (como `#01`, `#06`, `#20`, etc.).
* O preenchimento das figurinhas é acompanhado por uma animação visual suave (classe `.slot-preenchido`).

### 3. Síntese de Efeitos Sonoros (Web Audio API)
* Utiliza a **Web Audio API** nativa do navegador para sintetizar matematicamente o som de papel sendo folheado em tempo real.
* O som é composto por ruído branco filtrado dinamicamente com filtros passa-faixa e passa-baixa, eliminando a necessidade de baixar arquivos de áudio externos grandes.
* Inclui um botão para silenciar/ativar o som (`soundToggle`).

### 4. Navegação Multifacetada
* **Setas na tela:** Botões flutuantes para avançar (`btn-next`) ou retroceder (`btn-prev`).
* **Teclado:** Navegação facilitada por meio das teclas de seta esquerda (`ArrowLeft`) e direita (`ArrowRight`).
* **Ocultação Inteligente:** As setas de navegação são ocultadas automaticamente na capa e na contra-capa do álbum.

---

## 📁 Estrutura de Arquivos Principais

* **[index.html](frontend/index.html):** Estrutura semântica do álbum, contendo as divisões das páginas por categorias tecnológicas (como IA) e os slots de figurinha.
* **[style.css](frontend/style.css):** Design visual completo do projeto, incluindo variáveis de cor para a identidade visual futurista, efeitos de hover, animações de brilho e responsividade.
* **[app.js](frontend/app.js):** Lógica da aplicação, responsável por instanciar a animação de página, gerenciar eventos do mouse/teclado, sintetizar o áudio e preencher as figurinhas via API.
* **[main.py](backend/main.py):** Código em Python com FastAPI que expõe a API para listar as figurinhas e disponibiliza as imagens por meio de arquivos estáticos no servidor.

Para uma visão mais técnica da arquitetura, fluxo de execução e integração entre frontend e backend, consulte a documentação detalhada em [DOCUMENTACAO_TECNICA.md](DOCUMENTACAO_TECNICA.md).

---

## 🛠️ Como Executar o Projeto

1. **Frontend:**
   * Abra o arquivo [frontend/index.html](frontend/index.html) diretamente no navegador, ou utilize uma extensão como o *Live Server* no VS Code para servir a aplicação localmente.

2. **Backend (API):**
   * O backend está localizado na pasta [backend/main.py](backend/main.py) e serve a API REST em `http://localhost:8000/figurinhas`.
   * Para iniciar o servidor, ative o ambiente virtual da pasta [backend/venv](backend/venv) e execute o Uvicorn a partir da raiz do backend:
     ```bash
     # Windows (PowerShell)
     .\backend\venv\Scripts\Activate.ps1

     # Windows (CMD)
     .\backend\venv\Scripts\activate.bat
     ```
     > ⚠️ **Atenção (Windows/PowerShell):** Caso apareça o erro `execução de scripts foi desabilitada`, execute o comando abaixo **uma única vez** no PowerShell como administrador e tente novamente:
     > ```powershell
     > Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
     > ```
   * Em seguida, entre na pasta do backend e inicie o servidor:
     ```bash
     cd backend
     uvicorn main:app --reload
     ```
   * A API também pode ser iniciada a partir do diretório raiz com o Python da `venv`:
     ```bash
     .\backend\venv\Scripts\python -m uvicorn backend.main:app --reload
     ```
   * Para verificar a documentação automática da API, acesse:
     ```text
     http://localhost:8000/docs
     ```
   * Ao encerrar a sessão, desative o ambiente virtual com:
     ```bash
     deactivate
     ```
