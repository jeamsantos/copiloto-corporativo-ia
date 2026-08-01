import os
import re
from dataclasses import dataclass
from pathlib import Path

import streamlit as st


APP_TITLE = "NexaCopilot"
KNOWLEDGE_DIR = Path(__file__).parent / "knowledge_base"


@dataclass
class DocumentChunk:
    source: str
    title: str
    content: str
    score: int = 0


def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-zà-ú0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def tokenize(text: str) -> set[str]:
    stopwords = {
        "a", "o", "e", "de", "da", "do", "das", "dos", "em", "um", "uma",
        "para", "por", "com", "que", "qual", "quais", "como", "se", "no",
        "na", "nos", "nas", "ao", "aos", "as", "os", "é", "ser", "ou",
        "sobre", "posso", "devo", "minha", "meu", "sua", "seu",
    }
    return {word for word in normalize_text(text).split() if word not in stopwords}


def read_knowledge_base() -> list[DocumentChunk]:
    chunks: list[DocumentChunk] = []

    for file_path in sorted(KNOWLEDGE_DIR.glob("*.md")):
        content = file_path.read_text(encoding="utf-8")
        title = content.splitlines()[0].replace("#", "").strip()
        sections = re.split(r"\n## ", content)

        for section in sections[1:]:
            clean_section = section.strip()
            if not clean_section:
                continue
            chunks.append(
                DocumentChunk(
                    source=file_path.name,
                    title=title,
                    content=clean_section,
                )
            )

    return chunks


def retrieve_context(question: str, limit: int = 4) -> list[DocumentChunk]:
    query_terms = tokenize(question)
    chunks = read_knowledge_base()

    for chunk in chunks:
        chunk_terms = tokenize(chunk.content)
        overlap = query_terms.intersection(chunk_terms)
        chunk.score = len(overlap)

    ranked = sorted(chunks, key=lambda item: item.score, reverse=True)
    return [chunk for chunk in ranked if chunk.score > 0][:limit] or ranked[:limit]


def build_prompt(question: str, context: list[DocumentChunk]) -> str:
    context_text = "\n\n".join(
        f"Fonte: {chunk.source}\nTrecho: {chunk.content}" for chunk in context
    )

    return f"""
Você é o NexaCopilot, um copiloto corporativo interno.
Responda em português brasileiro, de forma clara e objetiva.
Use apenas as informações da base de conhecimento abaixo.
Se a resposta não estiver nos documentos, diga que não encontrou informação suficiente.

Pergunta do colaborador:
{question}

Base de conhecimento:
{context_text}
""".strip()


def answer_with_openai(question: str, context: list[DocumentChunk]) -> str | None:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None

    try:
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[
                {
                    "role": "system",
                    "content": "Você responde como um assistente corporativo responsável.",
                },
                {"role": "user", "content": build_prompt(question, context)},
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content
    except Exception as error:
        return f"Não consegui acionar a IA externa agora. Detalhe técnico: {error}"


def answer_locally(question: str, context: list[DocumentChunk]) -> str:
    if not context:
        return "Não encontrei documentos suficientes para responder a essa pergunta."

    best = context[0]
    sentences = re.split(r"(?<=[.!?])\s+", best.content)
    useful_sentences = [sentence.strip() for sentence in sentences if len(sentence.strip()) > 40]
    answer = " ".join(useful_sentences[:3]) or best.content[:700]

    return (
        "Com base na base de conhecimento interna, encontrei esta orientação:\n\n"
        f"{answer}\n\n"
        "Observação: esta resposta foi gerada no modo demonstrativo local. "
        "Ao configurar `OPENAI_API_KEY`, o copiloto passa a usar IA generativa para sintetizar respostas."
    )


def initialize_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Olá! Sou o NexaCopilot. Pergunte sobre férias, reembolso, onboarding, suporte de TI ou segurança da informação.",
            }
        ]


def render_sidebar() -> None:
    st.sidebar.title("Base interna")
    st.sidebar.caption("Documentos disponíveis para consulta")

    for file_path in sorted(KNOWLEDGE_DIR.glob("*.md")):
        content = file_path.read_text(encoding="utf-8")
        title = content.splitlines()[0].replace("#", "").strip()
        st.sidebar.write(f"- {title}")

    st.sidebar.divider()
    st.sidebar.caption("Modo de resposta")
    if os.getenv("OPENAI_API_KEY"):
        st.sidebar.success("IA generativa ativada")
    else:
        st.sidebar.info("Demonstração local sem chave de API")


def render_header() -> None:
    st.title("NexaCopilot")
    st.markdown("### Copiloto corporativo para conhecimento interno")

    with st.container(border=True):
        st.write(
            "Faça perguntas em linguagem natural e receba respostas baseadas nos documentos internos simulados da empresa."
        )


def render_chat() -> None:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Digite sua pergunta...")
    if not question:
        return

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    context = retrieve_context(question)
    answer = answer_with_openai(question, context) or answer_locally(question, context)
    sources = ", ".join(sorted({chunk.source for chunk in context}))
    final_answer = f"{answer}\n\n**Fontes consultadas:** {sources}"

    st.session_state.messages.append({"role": "assistant", "content": final_answer})
    with st.chat_message("assistant"):
        st.markdown(final_answer)


def render_about() -> None:
    st.markdown("## Sobre o projeto")
    st.write(
        "O NexaCopilot é um projeto acadêmico de IA Generativa Aplicada ao Desenvolvimento. "
        "Ele simula um assistente corporativo capaz de responder dúvidas de colaboradores com base em documentos internos."
    )

    col_problem, col_solution = st.columns(2)
    with col_problem:
        st.markdown("### Problema")
        st.write(
            "Empresas em crescimento acumulam políticas, procedimentos e treinamentos em vários locais. "
            "Isso dificulta a busca por respostas e gera perda de produtividade."
        )

    with col_solution:
        st.markdown("### Solução")
        st.write(
            "A aplicação centraliza uma base de conhecimento e permite consultas em linguagem natural. "
            "As respostas indicam as fontes consultadas para melhorar transparência e confiança."
        )

    st.markdown("### Tecnologias")
    st.write("Python, Streamlit, OpenAI API, Markdown, Git e GitHub.")

    st.markdown("### Uso responsável de IA")
    st.write(
        "O copiloto foi desenhado para responder com base no contexto disponível, informar fontes e reconhecer limitações. "
        "Em um ambiente real, dados sensíveis exigiriam autenticação, controle de acesso, auditoria e políticas de governança."
    )


def main() -> None:
    st.set_page_config(page_title=APP_TITLE, page_icon="🤖", layout="wide")
    initialize_state()
    render_sidebar()
    render_header()

    chat_tab, about_tab = st.tabs(["Copiloto", "Sobre"])
    with chat_tab:
        render_chat()
    with about_tab:
        render_about()


if __name__ == "__main__":
    main()
