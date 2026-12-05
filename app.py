import streamlit as st
from groq_service import gerar_resposta_groq
from prompts import SYSTEM_PROMPT

st.set_page_config(
    page_title="ADS Mentor — Tutor de Programação e Sistemas",
    page_icon="💻",
    layout="centered",
)

# CSS personalizado: fundo preto com linhas geométricas sutis e detalhes em azul
st.markdown(
    """
    <style>
    /* Título "Controles" e headings da sidebar */
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] h4 {
        color: #F5F5F5 !important;
    }

    /* Placeholder e texto digitado no campo do chat */
    div[data-testid="stChatInput"] textarea,
    div[data-testid="stChatInput"] textarea:focus {
        color: #FFFFFF !important;
    }

    div[data-testid="stChatInput"] textarea::placeholder,
    div[data-testid="stChatInput"] textarea::-webkit-input-placeholder {
        color: #9CA3AF !important;
        opacity: 1 !important;
    }

    /* Botão da setinha de enviar */
    div[data-testid="stChatInput"] button,
    div[data-testid="stChatInput"] button[data-testid="stChatInputSubmitButton"] {
        background-color: #1D4ED8 !important;
        color: #FFFFFF !important;
        border: 1px solid #3B82F6 !important;
    }

    div[data-testid="stChatInput"] button svg,
    div[data-testid="stChatInput"] button[data-testid="stChatInputSubmitButton"] svg {
        fill: #FFFFFF !important;
        stroke: #FFFFFF !important;
        color: #FFFFFF !important;
    }

    div[data-testid="stChatInput"] button:hover {
        background-color: #3B82F6 !important;
    }
    
    /* Tabelas no chat: cabeçalho, células e textos com alto contraste */
    div[data-testid="stChatMessage"] table,
    div[data-testid="stChatMessage"] th,
    div[data-testid="stChatMessage"] td,
    div[data-testid="stChatMessage"] blockquote {
        color: #F5F5F5 !important;
    }

    div[data-testid="stChatMessage"] th {
        background-color: #161B26 !important;
        color: #FFFFFF !important;
    }

    div[data-testid="stChatMessage"] td {
        background-color: #11141C !important;
        color: #E5E7EB !important;
    }

    /* Borda externa do chat input: azul quando em foco (e sem borda vermelha) */
    div[data-testid="stChatInput"],
    div[data-testid="stChatInput"] > div,
    div[data-testid="stChatInput"]:focus-within,
    div[data-testid="stChatInput"] > div:focus-within {
        border-color: #3B82F6 !important;
        outline-color: #3B82F6 !important;
        box-shadow: none !important;
    }

    div[data-testid="stChatInput"] textarea:focus {
        border: 1px solid #3B82F6 !important;
        outline: none !important;
        box-shadow: 0 0 0 1px #3B82F6 !important;
    }
    
    /* Fundo principal com padrão geométrico SVG bem sutil em azul */
    .stApp {
        background-color: #0A0A0A;
        background-image:
            radial-gradient(circle at 50% 0%, rgba(59, 130, 246, 0.14), transparent 60%),
            url("data:image/svg+xml,%3Csvg width='80' height='80' viewBox='0 0 80 80' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' stroke='%233B82F6' stroke-opacity='0.11' stroke-width='1'%3E%3Cpath d='M0 40 L40 0 L80 40 L40 80 Z'/%3E%3Cpath d='M0 0 L80 80 M80 0 L0 80' stroke-opacity='0.05'/%3E%3Ccircle cx='40' cy='40' r='2' fill='%233B82F6' fill-opacity='0.18'/%3E%3C/g%3E%3C/svg%3E");
        background-attachment: fixed;
        color: #F5F5F5;
    }

    /* Deixa o cabeçalho superior transparente para mostrar o fundo geométrico */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Barra lateral */
    section[data-testid="stSidebar"] {
        background-color: #0F0F0F;
        border-right: 1px solid rgba(59, 130, 246, 0.45);
    }

    /* Cartão de apresentação do ADS Mentor na sidebar */
    .mentor-card {
        background-color: #141821;
        border: 1px solid rgba(59, 130, 246, 0.35);
        border-left: 4px solid #3B82F6;
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 16px;
    }
    .mentor-title {
        color: #FFFFFF;
        font-size: 1.35rem;
        font-weight: 700;
        margin: 0 0 4px 0;
    }
    .mentor-badge {
        display: inline-block;
        background-color: rgba(59, 130, 246, 0.18);
        color: #60A5FA;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 2px 8px;
        border-radius: 12px;
        margin-bottom: 10px;
    }
    .mentor-desc {
        color: #D1D5DB;
        font-size: 0.88rem;
        line-height: 1.45;
        margin: 0;
    }

    /* Título principal e linha divisória em azul */
    h1 {
        color: #FFFFFF !important;
        border-left: 5px solid #3B82F6;
        padding-left: 12px;
    }
    hr {
        border-color: rgba(59, 130, 246, 0.55) !important;
    }

    /* Balões de mensagem do chat com leve transparência */
    div[data-testid="stChatMessage"] {
        background-color: rgba(20, 20, 20, 0.88);
        border: 1px solid #262626;
        border-left: 3px solid #3B82F6;
        border-radius: 8px;
        padding: 12px;
        margin-bottom: 10px;
        backdrop-filter: blur(4px);
    }

    /* Rodapé inferior e área externa do chat input */
    div[data-testid="stBottom"],
    div[data-testid="stBottom"] > div,
    div[data-testid="stChatInput"],
    div[data-testid="stChatInput"] > div {
        background-color: #0A0A0A !important;
        color: #FFFFFF !important;
    }

    /* Campo de entrada do chat */
    div[data-testid="stChatInput"] textarea {
        background-color: #141414 !important;
        color: #FFFFFF !important;
        border: 1px solid #3B82F6A6 !important;
    }

    /* Garante texto claro na área principal e nos balões do chat */
    div[data-testid="stChatMessage"] p,
    div[data-testid="stChatMessage"] li,
    div[data-testid="stChatMessage"] h1,
    div[data-testid="stChatMessage"] h2,
    div[data-testid="stChatMessage"] h3,
    div[data-testid="stChatMessage"] h4,
    div[data-testid="stChatMessage"] span,
    div[data-testid="stChatMessage"] strong {
        color: #F5F5F5 !important;
    }

    /* Código inline (`final`, `String`, etc.) */
    :not(pre) > code {
        background-color: #1A2234 !important;
        color: #93C5FD !important;
        border: 1px solid rgba(59, 130, 246, 0.35) !important;
        border-radius: 4px;
        padding: 2px 5px;
    }

    /* Blocos de código (```java ... ```) em fundo preto com borda azul */
    div[data-testid="stCodeBlock"],
    div[data-testid="stCodeBlock"] > div,
    div[data-testid="stCodeBlock"] pre,
    div[data-testid="stCodeBlock"] code,
    pre,
    code {
        background-color: #090C12 !important;
        color: #E5E7EB !important;
    }

    div[data-testid="stCodeBlock"] {
        border: 1px solid rgba(59, 130, 246, 0.45) !important;
        border-radius: 8px !important;
    }

    /* Botão de copiar dentro do bloco de código */
    div[data-testid="stCodeBlock"] button {
        background-color: #141821 !important;
        color: #93C5FD !important;
        border: 1px solid rgba(59, 130, 246, 0.4) !important;
    }

    /* Botões */
    div.stButton > button {
        background-color: #3B82F6;
        color: #FFFFFF;
        border: none;
        font-weight: 600;
        border-radius: 6px;
    }
    div.stButton > button:hover {
        background-color: #1D4ED8;
        color: #FFFFFF;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("💻 ADS Mentor")
st.caption("Seu tutor de Análise e Desenvolvimento de Sistemas & Programação")
st.divider()

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []


def _ler_secrets_seguro() -> dict | None:
    """Tenta converter st.secrets em dicionário sem falhar caso não exista secrets.toml."""
    try:
        return dict(st.secrets)
    except Exception:
        return None


with st.sidebar:
    st.markdown(
        """
        <div class="mentor-card">
            <div class="mentor-title">💻 ADS Mentor</div>
            <span class="mentor-badge">Tutor & Assistente Técnico</span>
            <p class="mentor-desc">
                Olá! Eu sou o <strong>ADS Mentor</strong>, seu assistente educacional especializado em
                <strong>Análise e Desenvolvimento de Sistemas</strong> e programação.<br><br>
                Estou aqui para explicar conceitos passo a passo, revisar códigos,
                investigar erros e propor exercícios práticos para acelerar a sua evolução.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### ⚙️ Controles")
    if st.button("Limpar conversa", use_container_width=True):
        st.session_state.mensagens = []
        st.rerun()

for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

pergunta = st.chat_input("Digite sua dúvida, código ou erro...")

if pergunta:
    st.session_state.mensagens.append({"role": "user", "content": pergunta})
    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        with st.spinner("Pensando na explicação..."):
            try:
                secrets_dict = _ler_secrets_seguro()
                resposta = gerar_resposta_groq(
                    mensagens=st.session_state.mensagens,
                    system_prompt=SYSTEM_PROMPT,
                    st_secrets=secrets_dict,
                )
                st.markdown(resposta)
                st.session_state.mensagens.append(
                    {"role": "assistant", "content": resposta}
                )
            except ValueError as erro_config:
                st.error(f"Erro de configuração: {erro_config}")
            except Exception as erro_api:
                st.error(
                    "Não foi possível obter resposta da API da Groq no momento. "
                    f"Detalhes técnicos: {erro_api}"
                )
