# Parte Teórica - NexaCopilot

## Contextualização do problema

Empresas em crescimento acumulam documentos internos em diferentes formatos e locais, como planilhas, PDFs, apresentações, políticas, treinamentos e bases de conhecimento. Apesar de essas informações existirem, nem sempre estão acessíveis de maneira rápida para os colaboradores.

Esse cenário faz com que profissionais percam tempo procurando respostas, perguntando a colegas ou consultando documentos antigos. Como consequência, surgem retrabalho, queda de produtividade e dificuldade de disseminação do conhecimento organizacional.

## Solução desenvolvida

A solução proposta é o NexaCopilot, um copiloto corporativo com IA capaz de responder perguntas em linguagem natural com base em documentos internos simulados.

O usuário acessa uma interface web, digita sua dúvida e recebe uma resposta contextualizada. A aplicação consulta uma base de conhecimento composta por arquivos Markdown e seleciona os trechos mais relevantes para responder.

## Ferramentas de IA utilizadas

Durante o desenvolvimento, foram utilizadas ferramentas de IA para:

- Estruturar a ideia do projeto.
- Transformar os requisitos do documento em funcionalidades.
- Gerar a primeira versão do código.
- Criar exemplos de documentos internos.
- Produzir documentação acadêmica e técnica.
- Planejar o roteiro do vídeo pitch.

A aplicação também foi preparada para utilizar a OpenAI API como funcionalidade principal de IA generativa.

## Como a IA auxiliou na criação da aplicação

A IA atuou como parceira no processo de desenvolvimento, auxiliando na definição do escopo, escolha da arquitetura mínima, criação da interface, geração da base de conhecimento e escrita da documentação.

Esse uso demonstra desenvolvimento assistido por IA, no qual o estudante conduz as decisões do projeto e a IA acelera tarefas de implementação, revisão e organização.

## Agentes, automações e gerenciamento de contexto

O projeto utiliza gerenciamento de contexto por recuperação de informações. Antes de responder, a aplicação busca os trechos mais relevantes da base de conhecimento e monta um contexto para orientar a resposta.

Também é possível evoluir a solução para agentes especializados, como:

- Agente de RH para férias, onboarding e benefícios.
- Agente de TI para chamados, acessos e suporte.
- Agente de Segurança para dúvidas sobre dados, senhas e e-mails suspeitos.

## Benefícios obtidos

- Redução do tempo de busca por informações internas.
- Centralização do conhecimento corporativo.
- Melhor experiência para colaboradores.
- Facilidade de atualização da base documental.
- Demonstração prática de IA aplicada ao desenvolvimento de software.

## Limitações encontradas

- A qualidade das respostas depende da qualidade dos documentos.
- A versão local demonstrativa não substitui completamente uma IA generativa.
- Sem autenticação, a aplicação não diferencia permissões por usuário.
- A base de conhecimento simulada é pequena em comparação com um ambiente corporativo real.

## Aspectos éticos, responsabilidade e governança

O uso de IA em ambientes corporativos exige atenção a privacidade, segurança e transparência. Por isso, o NexaCopilot foi pensado para responder apenas com base nos documentos fornecidos e indicar as fontes consultadas.

Em uma implantação real, seria necessário controlar acesso por perfil, proteger dados sensíveis, registrar auditoria de uso, validar respostas críticas e evitar o envio de informações confidenciais para ferramentas públicas sem contrato e aprovação institucional.

## Exemplo concreto de solução existente

Uma solução de mercado semelhante é o Microsoft Copilot, usado para auxiliar usuários a encontrar informações, resumir conteúdos e automatizar tarefas dentro do ecossistema Microsoft 365. O NexaCopilot simula uma versão acadêmica e simplificada desse conceito, focada em documentos internos e consulta em linguagem natural.
