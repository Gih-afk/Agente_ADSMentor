import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def _obter_valor(chave: str, st_secrets: dict | None = None, padrao: str | None = None) -> str | None:
    """Busca uma configuração em st_secrets, depois nas variáveis de ambiente (.env) e, por fim, no padrão."""
    if st_secrets and chave in st_secrets:
        valor = str(st_secrets[chave]).strip()
        if valor:
            return valor

    valor_env = os.getenv(chave)
    if valor_env and valor_env.strip():
        return valor_env.strip()

    return padrao


def gerar_resposta_groq(
    mensagens: list[dict[str, str]],
    system_prompt: str,
    modelo: str | None = None,
    st_secrets: dict | None = None,
) -> str:
    """Envia o histórico de conversa para a API da Groq e retorna o texto da resposta."""
    api_key = _obter_valor("GROQ_API_KEY", st_secrets=st_secrets)
    if not api_key:
        raise ValueError(
            "Chave GROQ_API_KEY não encontrada. Configure no arquivo .env, "
            "nas variáveis de ambiente ou em .streamlit/secrets.toml."
        )

    modelo_escolhido = modelo or _obter_valor(
        "GROQ_MODEL",
        st_secrets=st_secrets,
        padrao="llama-3.3-70b-versatile",
    )

    client = Groq(api_key=api_key)

    payload_mensagens = [{"role": "system", "content": system_prompt}, *mensagens]

    response = client.chat.completions.create(
        model=modelo_escolhido,
        messages=payload_mensagens,
        temperature=0.4,
    )

    conteudo = response.choices[0].message.content
    if not conteudo:
        raise RuntimeError("A API da Groq retornou uma resposta vazia.")

    return conteudo