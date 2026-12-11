# 🎙️ Código em Órbita — A Jornada Dev com IA

> **Desafio Prático DIO — "Criando um Podcast com IAs"**  
> **Bootcamp:** AFYA - Agentes de IA para Desenvolvedores  
> **Autor / Host:** Rogério ([`@RogerioCarmo40`](https://github.com/RogerioCarmo40))

---

## 📌 Sobre o Projeto

Este repositório documenta a produção de ponta a ponta do episódio piloto do podcast **Código em Órbita — A Jornada Dev com IA**, um podcast solo sobre **Tecnologia, Programação Back-end (Java) e Inteligência Artificial** voltado para desenvolvedores em formação.

O objetivo do desafio é aplicar técnicas práticas de **Engenharia de Prompt** (definição de persona, passagem de variáveis/placeholders, regras positivas e prompts negativos explícitos) combinadas com **síntese de voz neural via Python** para transformar uma ideia editorial em um episódio de áudio pronto para publicação.

- **Episódio 01:** *Como a Inteligência Artificial está acelerando o dia a dia de quem programa em Java*
- **Áudio Final:** [`output/podcast_editado.mp3`](output/podcast_editado.mp3) (~2 min 30 s, voz neural `pt-BR-AntonioNeural`)

---

## 📂 Estrutura do Repositório

```text
desafio-dio-podcast-ia/
├── prompts/
│   ├── 01-nome-do-podcast.md        # Prompt de branding e escolha do nome do podcast
│   ├── 02-roteiro-episodio.md       # Prompt parametrizado em blocos + roteiro do Episódio 01
│   └── 03-arte-capa-midjourney.md   # Prompts em inglês (--ar 1:1 --v 6 --no) para arte de capa
├── roteiros/
│   └── episodio-01-narracao.txt     # Texto limpo da narração (sem marcações) para síntese de voz
├── output/
│   └── podcast_editado.mp3          # Arquivo final de áudio sintetizado do Episódio 01
├── gerar_audio.py                   # Script Python reproduzível para gerar o MP3 via edge-tts
└── README.md                        # Documentação principal do projeto
```

---

## 🧠 Resumo dos Prompts Utilizados

Todos os prompts foram estruturados com **contexto/persona**, **variáveis parametrizadas**, **regras positivas** e **restrições negativas explícitas**:

1. **[01 — Definição do Nome do Podcast](prompts/01-nome-do-podcast.md)**  
   Gera 5 propostas criativas em português para o nicho de Back-end (Java) + IA evitando clichês genéricos, definindo posicionamento, tagline e consolidando a escolha de **Código em Órbita — A Jornada Dev com IA**.
2. **[02 — Roteiro do Episódio 01](prompts/02-roteiro-episodio.md)**  
   Prompt modular dividido em quatro blocos obrigatórios (`[INTRODUCAO]`, `[CURIOSIDADE_TECH]`, `[FERRAMENTA_DEV]` e `[FINALIZACAO]`), calibrado para locução solo do host **Rogério**, linguagem didática sem jargões excessivos e duração enxuta de 2 a 3 minutos.
3. **[03 — Arte de Capa (Midjourney v6)](prompts/03-arte-capa-midjourney.md)**  
   Prompts em inglês para capa quadrada (`--ar 1:1 --v 6`) com estética tech/futurista, iluminação ciano e âmbar e parâmetros negativos (`--no text, watermark, blurry...`) para evitar distorções e reservar área limpa para tipografia.

---

## 🛠️ Ferramentas e Fluxo de Produção

```mermaid
flowchart LR
    A["1. Engenharia de Prompt<br/>(Branding, Roteiro e Capa)"] --> B["2. Limpeza de Roteiro<br/>(roteiros/episodio-01-narracao.txt)"]
    B --> C["3. Síntese de Voz Neural<br/>(Python + edge-tts / pt-BR-AntonioNeural)"]
    C --> D["4. Entrega & Versionamento<br/>(output/podcast_editado.mp3 + Git/GitHub)"]
```

- **Engenharia de Prompt:** Estruturação com personas, placeholders (`{{VARIAVEL}}`), blocos fixos e prompts negativos.
- **Python 3 + `edge-tts`:** Conversão do texto limpo para áudio MP3 utilizando a voz neural brasileira `pt-BR-AntonioNeural` (com `truststore` para suporte nativo a certificados do sistema operacional e fallback automático para `gTTS`).
- **Git & GitHub CLI (`gh`):** Controle de versão e publicação automatizada do repositório.

---

## ▶️ Como Reproduzir a Geração do Áudio Localmente

### Pré-requisitos
- **Python 3.10+** instalado no ambiente.
- Conexão com a internet para consumir o serviço de síntese neural.

### Passo a passo

1. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone https://github.com/RogerioCarmo40/desafio-dio-podcast-ia.git
   cd desafio-dio-podcast-ia
   ```

2. Instale as dependências:
   ```bash
   pip install edge-tts truststore gTTS
   ```

3. Execute o script de síntese de voz:
   ```bash
   python gerar_audio.py
   ```

4. O arquivo final será gerado (ou atualizado) em:
   ```text
   output/podcast_editado.mp3
   ```

> **Dica:** Para criar novos episódios, basta editar o texto em [`roteiros/episodio-01-narracao.txt`](roteiros/episodio-01-narracao.txt) ou ajustar a constante `VOICE` em [`gerar_audio.py`](gerar_audio.py) (por exemplo, `pt-BR-AntonioNeural` ou `pt-BR-FranciscaNeural`) e rodar o script novamente.
