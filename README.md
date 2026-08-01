# NexaCopilot - Copiloto Corporativo com IA

NexaCopilot é uma aplicação prática de IA Generativa que simula um assistente corporativo inteligente para consulta de conhecimento interno. O usuário faz perguntas em linguagem natural e recebe respostas baseadas em documentos da empresa, como políticas de férias, reembolso, onboarding, suporte de TI e segurança da informação.

## Objetivo

O projeto foi desenvolvido para demonstrar como a IA pode ajudar colaboradores a encontrar respostas rapidamente em documentos internos, reduzindo retrabalho, dependência de consultas manuais e perda de conhecimento organizacional.

## Funcionalidades

- Interface web simples e funcional.
- Perguntas em linguagem natural.
- Busca contextual em uma base de conhecimento local.
- Respostas com indicação das fontes consultadas.
- Histórico da conversa durante a sessão.
- Modo com IA generativa via OpenAI API.
- Modo demonstrativo local quando a chave de API não estiver configurada.

## Tecnologias utilizadas

- Python
- Streamlit
- OpenAI API
- Arquivos Markdown como base de conhecimento
- Git e GitHub

## Ferramentas de IA utilizadas no desenvolvimento

- ChatGPT/Codex para estruturação da ideia, geração de código, documentação e planejamento do projeto.
- IA generativa via OpenAI API como funcionalidade principal da aplicação.
- Engenharia de prompts para limitar respostas ao contexto dos documentos internos.
- Gerenciamento de contexto por recuperação de trechos relevantes da base de conhecimento.

## Como executar localmente

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Opcionalmente, configure a chave da OpenAI:

```bash
cp .env.example .env
export OPENAI_API_KEY="sua_chave"
```

3. Execute a aplicação:

```bash
streamlit run app.py
```

4. Acesse o endereço exibido no terminal, normalmente:

```text
http://localhost:8501
```

## Perguntas de exemplo

- Como solicito reembolso de viagem?
- Quantos dias de antecedência preciso para pedir férias?
- O que devo fazer ao receber um e-mail suspeito?
- Como abrir um chamado de TI?
- O que o novo colaborador deve fazer na primeira semana?

## Base de conhecimento

A base de conhecimento está na pasta `knowledge_base/` e contém documentos fictícios, mas realistas, de uma empresa em crescimento.

## Governança e responsabilidade

O projeto considera boas práticas de uso responsável de IA:

- Respostas baseadas apenas nos documentos internos fornecidos.
- Indicação das fontes usadas.
- Orientação para não inserir dados confidenciais em ferramentas públicas sem aprovação.
- Reconhecimento de limitações quando a base não contém informação suficiente.

## Possíveis melhorias

- Integração com banco vetorial.
- Autenticação de usuários.
- Upload de novos documentos.
- Agentes especializados por área.
- Integração com Slack, Teams ou Google Drive.
- Avaliação automática da qualidade das respostas.

## Prints da aplicação

![Demonstração do NexaCopilot](screenshots/nexacopilot-demo.png)
