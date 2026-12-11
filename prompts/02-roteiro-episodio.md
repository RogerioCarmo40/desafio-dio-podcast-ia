# Prompt 02 — Roteiro do Episódio 01

Este documento apresenta o prompt parametrizado criado para estruturar episódios curtos e envolventes do podcast **Código em Órbita — A Jornada Dev com IA**, seguido do roteiro completo gerado para o **Episódio 01**.

---

## Prompt Parametrizado

```text
[CONTEXTO / PERSONA]
Atue como um Roteirista Sênior de Podcasts de Tecnologia e Engenheiro de Software Back-end especializado em Java e Inteligência Artificial Generativa.

[OBJETIVO]
Escrever o roteiro completo do Episódio {{NUMERO_EPISODIO}} do podcast "{{NOME_PODCAST}}", apresentado em formato solo por {{NOME_HOST}}, com tema central: "{{TEMA_EPISODIO}}".

[ESTRUTURA OBRIGATÓRIA COM BLOCOS DE VARIÁVEIS]
Organize o roteiro exatamente nos 4 blocos abaixo:
- [INTRODUCAO]: Saudação enérgica, apresentação do host {{NOME_HOST}}, nome do podcast e gancho imediato sobre o tema do episódio (20 a 30 segundos).
- [CURIOSIDADE_TECH]: Um insight prático ou fato relevante sobre como a IA está transformando a rotina de quem programa em Java no back-end (45 a 60 segundos).
- [FERRAMENTA_DEV]: Destaque de uma ferramenta ou fluxo prático com IA que devs em formação já podem aplicar hoje em projetos Java, com dica acionável (45 a 60 segundos).
- [FINALIZACAO]: Resumo inspirador em uma frase, convite à ação (CTA) para o ouvinte praticar e despedida característica do podcast (20 a 30 segundos).

[VARIÁVEIS DO EPISÓDIO 01]
- {{NOME_PODCAST}}: Código em Órbita — A Jornada Dev com IA
- {{NUMERO_EPISODIO}}: 01
- {{NOME_HOST}}: Rogério
- {{TEMA_EPISODIO}}: Como a Inteligência Artificial está acelerando o dia a dia de quem programa em Java
- {{DURACAO_ALVO}}: 2 a 3 minutos (~350 a 420 palavras)
- {{TOM_DE_VOZ}}: Dinâmico, acolhedor, didático e conversacional (como um mentor falando direto ao fone do ouvinte)

[REGRAS POSITIVAS]
1. Escreva para ser falado em voz alta: use frases curtas, ritmo natural e pausas bem pontuadas para síntese de voz neural (TTS).
2. Mantenha o foco em clareza prática para desenvolvedores em formação.
3. Inclua exemplos concretos do ecossistema Java (como Spring Boot, testes unitários com JUnit, refatoração e leitura de stack traces).

[PROMPT NEGATIVO / RESTRIÇÕES]
- NÃO utilize jargões excessivos, siglas sem explicação ou linguagem acadêmica pesada.
- NÃO ultrapasse 3 minutos de leitura (limite máximo de ~450 palavras).
- NÃO insira diálogos com outros apresentadores ou entrevistas (episódio 100% solo).
- NÃO inclua indicações sonoras complexas no meio das frases faladas que possam atrapalhar a extração do texto limpo para narração.
- NÃO prometa que a IA substitui o aprendizado dos fundamentos de programação.
```

---

## Roteiro Completo — Episódio 01

**Título:** Como a Inteligência Artificial está acelerando o dia a dia de quem programa em Java  
**Host:** Rogério  
**Duração estimada:** ~2 minutos e 30 segundos

### `[INTRODUCAO]`
Fala, dev! Seja muito bem-vindo ao episódio número um do Código em Órbita, a sua jornada dev com Inteligência Artificial. Eu sou o Rogério, e hoje a gente vai direto ao ponto em um assunto que está mudando o jogo para quem constrói sistemas back-end: como a Inteligência Artificial está acelerando o dia a dia de quem programa em Java. Se você está estudando Java ou já dá os seus primeiros passos em projetos reais, fica comigo nesses próximos minutos porque tem dica prática que você já pode aplicar hoje mesmo.

### `[CURIOSIDADE_TECH]`
Durante muito tempo, muita gente comentava que programar em Java exigia escrever código repetitivo demais antes de ver o resultado funcionando. E é exatamente aí que a Inteligência Artificial entrou como um verdadeiro copiloto de engenharia. Hoje, com modelos generativos integrados ao editor, tarefas que antes consumiam horas, como criar classes de modelo, mapear DTOs, estruturar consultas ou interpretar aquele erro gigante no terminal, acontecem em poucos segundos. O detalhe mais interessante é que a IA não veio para programar no seu lugar, e sim para tirar o peso mecânico da sua frente. Quando você domina a lógica, a orientação a objetos e entende o que está acontecendo por baixo dos panos, a IA multiplica a sua velocidade e libera tempo para você focar no que realmente importa: arquitetura, regras de negócio e qualidade de código.

### `[FERRAMENTA_DEV]`
E qual fluxo prático você pode testar ainda hoje nos seus estudos com Java e Spring Boot? Experimente usar um assistente de código com IA, como o GitHub Copilot ou um agente de código no seu editor, com foco em testes unitários e refatoração. Por exemplo: escreva primeiro o seu método de serviço em Java do seu jeito, garantindo que você entendeu a regra. Depois, peça para a IA sugerir cenários de teste com JUnit, incluindo casos de borda que normalmente passariam despercebidos, como entradas nulas ou listas vazias. Outra prática excelente é colar uma exceção que travou a sua aplicação e pedir para a IA explicar a causa raiz passo a passo, em vez de apenas pedir a correção pronta. Assim, você resolve o problema mais rápido e aprende de verdade no processo.

### `[FINALIZACAO]`
No fim das contas, a fórmula é simples: fundamentos sólidos em Java somados ao uso inteligente de IA colocam você em outro patamar como desenvolvedor. O meu desafio para você hoje é abrir um projeto antigo seu, escolher uma classe Java e usar um prompt bem estruturado para revisá-la e criar novos testes. Obrigado por embarcar comigo nesta estreia do Código em Órbita! Eu sou o Rogério, bons códigos, bons prompts e até o próximo episódio!

---

> **Nota de produção:** A versão limpa deste roteiro (sem cabeçalhos nem marcadores de bloco, pronta para leitura pelo sintetizador de voz) está salva em [`roteiros/episodio-01-narracao.txt`](../roteiros/episodio-01-narracao.txt).
