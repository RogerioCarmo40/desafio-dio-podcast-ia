# Prompt 01 — Definição do Nome do Podcast

Este documento registra a engenharia de prompt aplicada para conceber o nome, subtítulo e posicionamento editorial do podcast desenvolvido no desafio da DIO (**Bootcamp AFYA - Agentes de IA para Desenvolvedores**).

---

## Prompt Estruturado

```text
[CONTEXTO / PERSONA]
Atue como um Estrategista de Branding Tech e Produtor de Podcasts Sênior especializado em conteúdo educacional sobre desenvolvimento de software e Inteligência Artificial para o público brasileiro.

[OBJETIVO]
Gerar 5 opções criativas, memoráveis e profissionais de nomes (com subtítulo opcional) em português do Brasil para um podcast solo apresentado por {{NOME_HOST}}.

[VARIÁVEIS / PARÂMETROS]
- {{TEMA_PRINCIPAL}}: Tecnologia, Programação Back-end (Java) e Inteligência Artificial
- {{PUBLICO_ALVO}}: Desenvolvedores em formação, estudantes de tecnologia e profissionais em transição de carreira
- {{FORMATO}}: Episódios curtos e objetivos (2 a 3 minutos), em formato solo
- {{TOM_DE_VOZ}}: Inspirador, acessível, moderno, técnico sem ser elitista
- {{NOME_HOST}}: Rogério

[REGRAS POSITIVAS]
1. Todos os nomes devem estar em português do Brasil (termos universais de tecnologia como "Dev", "Tech" ou "IA" são permitidos).
2. Cada sugestão deve ser fácil de pronunciar em voz alta, fácil de pesquisar no Spotify/Apple Podcasts e visualmente forte para compor uma capa quadrada.
3. Combine referências de engenharia de software com a ideia de evolução, jornada ou futuro impulsionado por IA.
4. Para cada sugestão, entregue:
   - Nome principal + Subtítulo
   - Justificativa de posicionamento (máximo 2 linhas)
   - Frase de chamada (tagline) para abertura de episódios

[PROMPT NEGATIVO / RESTRIÇÕES]
- NÃO utilize nomes genéricos ou clichês como "Tech Cast", "Java Podcast", "Dev Talk" ou "IA News".
- NÃO utilize trocadilhos forçados ou expressões em inglês difíceis de pronunciar para iniciantes.
- NÃO ultrapasse 4 palavras no nome principal (excluindo o subtítulo).
- NÃO adote um tom excessivamente corporativo, acadêmico ou intimidador.
```

---

## Sugestões Geradas

1. **Código em Órbita — A Jornada Dev com IA**
   - *Posicionamento:* Transmite progresso constante, visão de futuro e elevação técnica para quem está construindo sua trajetória no back-end com apoio de IA.
   - *Tagline:* "Onde o back-end encontra a inteligência artificial para acelerar sua carreira dev."

2. **Compilando o Futuro — Java e IA na Prática**
   - *Posicionamento:* Conecta diretamente o universo de linguagens compiladas como Java com inovação aplicada ao dia a dia.
   - *Tagline:* "Transformando linhas de código e prompts em soluções reais."

3. **Pulso Back-end — Engenharia de Software na Era da IA**
   - *Posicionamento:* Destaca a vitalidade e o ritmo de atualização do ecossistema back-end moderno.
   - *Tagline:* "O ritmo da arquitetura, do Java e dos agentes inteligentes."

4. **Rota Dev — Back-end, Java e Inteligência Artificial**
   - *Posicionamento:* Reforça a ideia de guia prático e direção clara para desenvolvedores em formação.
   - *Tagline:* "Seu mapa prático para evoluir no código com o poder da IA."

5. **Sintaxe & Sinapse — Código e IA para Devs**
   - *Posicionamento:* Une a precisão da programação (sintaxe) ao raciocínio dos modelos de IA (sinapse).
   - *Tagline:* "Conectando lógica de programação à nova geração de ferramentas inteligentes."

---

## Nome Escolhido

> **Código em Órbita — A Jornada Dev com IA**

### Por que esta opção foi selecionada?
- **Sonoridade forte na locução:** Funciona muito bem tanto na vinheta de abertura quanto no encerramento falado.
- **Identidade visual clara:** Inspira diretamente o conceito da capa futurista/espacial tech criada no prompt de arte (`prompts/03-arte-capa-midjourney.md`).
- **Escalabilidade editorial:** Permite abordar Java, arquitetura back-end, engenharia de prompt e agentes de IA sem ficar preso a uma única versão de ferramenta.
