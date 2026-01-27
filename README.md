# Workout API - Gestão de Atletas 🏋️‍♂️

Esta é uma API REST moderna e assíncrona para a gestão de atletas, categorias e centros de treinamento, desenvolvida durante o desafio de código da **DIO (Digital Innovation One)**. O projeto foca em alta performance e validação rigorosa de dados.

## 🚀 Tecnologias Utilizadas

* **Python 3.11+**
* **FastAPI**: Framework web de alta performance.
* **Pydantic V2**: Validação de dados e gestão de esquemas.
* **SQLAlchemy 2.0**: Mapeamento Objeto-Relacional (ORM) moderno.
* **Aiosqlite**: Driver assíncrono para SQLite.
* **Uvicorn**: Servidor ASGI de produção.

## 🧠 Desafios Técnicos Superados

Durante o desenvolvimento, foquei em resolver problemas reais de engenharia de software:

1.  **Integridade de Dados**: Implementação de lógica para evitar a duplicidade de CPFs (Unique Constraint), retornando o status code `409 Conflict` conforme as melhores práticas REST.
2.  **Conversão Dinâmica (Type Coercion)**: Criação de validadores customizados no Pydantic (`@field_validator`) para garantir que dados legados ou numéricos no banco de dados sejam convertidos corretamente para strings na saída da API.
3.  **Atualizações Parciais (PATCH)**: Implementação de lógica dinâmica usando `.model_dump(exclude_unset=True)` para permitir que apenas os campos enviados sejam alterados, preservando os dados existentes.

## 🛠️ Como Executar o Projeto

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/AVANILDO121/WORKOUT_API.git](https://github.com/AVANILDO121/WORKOUT_API.git)
    cd WORKOUT_API
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    python -m venv venv
    # No Windows:
    .\venv\Scripts\activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Inicie o banco de dados (se houver script de init):**
    ```bash
    python -m workoutapi.configs.init_db # ajuste conforme o seu script
    ```

5.  **Rode a aplicação:**
    ```bash
    uvicorn main:app --reload
    ```

6.  **Aceda à documentação interativa:**
    Aceda a [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) para testar os endpoints via Swagger UI.

## 📌 Endpoints Principais

* `GET /atletas/` - Lista todos os atletas.
* `POST /atletas/` - Cadastra um novo atleta.
* `PATCH /atletas/{id}` - Atualiza dados de um atleta específico.
* `GET /categorias/` - Consulta categorias disponíveis.

---
Desenvolvido por **Avanildo** - Formado em Análise e Desenvolvimento de Sistemas.
