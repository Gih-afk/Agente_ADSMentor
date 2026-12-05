# Tutor de ADS & Programação

Assistente educacional interativo desenvolvido em **Python**, **Streamlit** e **API da Groq**, focado em estudantes de **Análise e Desenvolvimento de Sistemas (ADS)** e programação.

## Estrutura do projeto

```text
tutor-ads-groq/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── app.py
├── groq_service.py
└── prompts.py
```

## Como instalar e executar

1. Clone ou extraia o projeto e abra a pasta no **VS Code**.
2. Crie e ative um ambiente virtual (opcional, mas recomendado):
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # Linux / macOS:
   source .venv/bin/activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure sua chave da API da Groq:
   - Copie `.env.example` para `.env` e preencha `GROQ_API_KEY`, ou configure em `.streamlit/secrets.toml`.
5. Execute a aplicação:
   ```bash
   streamlit run app.py
   ```
