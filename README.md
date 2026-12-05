<div align="center">

# 💻 ADS Mentor

### Seu tutor de Análise e Desenvolvimento de Sistemas & Programação com IA

[![Python](https://img.shields.io/badge/Python-3.10%2B-3B82F6?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-1D4ED8?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Groq API](https://img.shields.io/badge/Groq-Llama%203.3%2070B-0F172A?style=for-the-badge&logo=lightning&logoColor=60A5FA)](https://console.groq.com/)
[![Render](https://img.shields.io/badge/Deploy-Render-3B82F6?style=for-the-badge&logo=render&logoColor=white)](https://render.com/)

Assistente educacional interativo desenvolvido para ajudar estudantes de **ADS** e iniciantes em tecnologia a compreender conceitos, analisar códigos, corrigir erros e praticar programação passo a passo.

</div>

---

## ✨ Funcionalidades

- 🧠 **Explicações didáticas e progressivas:** conceitos de lógica, Python, Java, SQL, Web e Engenharia de Software explicados sem complicação.
- 🔍 **Análise e revisão de código:** identifica erros de sintaxe ou lógica, explica o porquê da falha e sugere boas práticas.
- 💬 **Interface moderna em modo escuro:** layout personalizado em preto e azul com histórico contínuo da conversa na sessão.
- 🔐 **Gerenciamento seguro de credenciais:** suporte tanto a variáveis de ambiente (`.env`) quanto ao `st.secrets` do Streamlit e variáveis na nuvem.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade no Projeto |
| :--- | :--- |
| **Python** | Linguagem principal da aplicação e integração com serviços |
| **Streamlit** | Interface web interativa, barra lateral e componentes de chat |
| **API da Groq** | Inferência ultrarrápida com modelos de linguagem (LLM) |
| **Git & GitHub** | Controle de versão e hospedagem do código-fonte |
| **Render** | Hospedagem e deploy contínuo da aplicação na nuvem |

---

## 📂 Estrutura do Projeto

```text
tutor-ads-groq/
├── .streamlit/
│   ├── config.toml        # Tema visual escuro e cores primárias
│   └── secrets.toml       # Segredos locais (ignorado pelo Git)
├── .env.example           # Modelo de variáveis de ambiente
├── .gitignore             # Proteção contra envio de chaves e arquivos temporários
├── README.md              # Documentação do projeto
├── requirements.txt       # Dependências Python
├── app.py                 # Interface Streamlit e estilização CSS
├── groq_service.py        # Comunicação segura com a API da Groq
└── prompts.py             # Identidade e diretrizes pedagógicas do ADS Mentor
