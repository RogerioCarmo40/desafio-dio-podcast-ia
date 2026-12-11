# Prompt 03 — Arte de Capa do Podcast (Midjourney / Geradores de Imagem)

Este documento reúne os prompts em inglês criados para gerar a identidade visual da capa quadrada (`1:1`) do podcast **Código em Órbita — A Jornada Dev com IA**, utilizando parâmetros de qualidade, iluminação, composição e exclusão negativa (`--no`).

---

## Prompt Principal (Midjourney v6)

```text
Square podcast cover art for a futuristic technology and software engineering show, glowing studio condenser microphone floating in deep space orbit surrounded by translucent holographic rings of clean Java code symbols and glowing neural network nodes, sleek cyberpunk minimalist aesthetic, deep navy blue and obsidian background with vibrant cyan, electric blue and warm amber rim lighting, subtle volumetric light rays, crisp depth of field, centered iconic composition with clean space at the top and bottom for typography, ultra-detailed digital illustration, Octane Render style, 8k resolution, sharp focus --ar 1:1 --v 6 --style raw --q 2 --no text, letters, watermark, logo, signature, blurry, low quality, distorted hands, human face, cluttered background, cartoon, flat clipart
```

---

## Variação Alternativa (Estilo Estúdio Tech Moderno)

```text
Modern tech podcast cover art, close-up of a sleek matte black broadcast microphone on a minimalist dark desk, glowing cyan and orange holographic AI neural pathways and abstract orbital code streams rising from the microphone into a dark starry atmosphere, dramatic cinematic studio lighting, neon blue key light and warm copper accent light reflecting on metal textures, futuristic developer aesthetic, balanced square composition, photorealistic 3D render, unreal engine 5 aesthetic, high contrast, ultra sharp --ar 1:1 --v 6 --stylize 250 --no text, words, typography, watermark, deformed microphone, people, messy cables, low resolution, noise, oversaturated
```

---

## Detalhamento Técnico dos Parâmetros

| Elemento / Parâmetro | Função no Prompt |
| :--- | :--- |
| `Square podcast cover art` | Define o enquadramento pensado para miniaturas de plataformas como Spotify e Apple Podcasts. |
| `glowing studio condenser microphone` + `holographic rings of Java code` | Une visualmente o universo de áudio/podcast ao conceito "Código em Órbita" e IA. |
| `deep navy blue`, `vibrant cyan`, `warm amber rim lighting` | Paleta tech de alto contraste (azul profundo + ciano IA + âmbar remetendo ao universo Java) com ótima legibilidade em telas pequenas. |
| `--ar 1:1` | Garante proporção quadrada obrigatória para capas de podcast (ex.: 3000×3000 px após upscale). |
| `--v 6` | Seleciona o motor Midjourney v6, com maior fidelidade de iluminação, textura metálica e composição limpa. |
| `--style raw` | Reduz estilização excessiva automática para manter um visual mais limpo e editorial. |
| `--no text, letters, watermark, ...` | Prompt negativo explícito para evitar texto gerado com erros pela IA (a tipografia do título deve ser aplicada depois em Figma ou Canva) e eliminar ruído visual. |

---

## Fluxo Recomendado de Pós-Produção

1. Gerar as variações com o **Prompt Principal** no Midjourney v6 (ou DALL·E 3 / Leonardo AI / Ideogram adaptando os parâmetros).
2. Realizar o upscale da melhor imagem para resolução quadrada mínima de `1400x1400` ou `3000x3000` pixels.
3. Inserir a tipografia limpa do título **"CÓDIGO EM ÓRBITA"** e subtítulo **"A JORNADA DEV COM IA • COM ROGÉRIO"** em ferramenta de design (Figma/Canva) aproveitando o espaço reservado no topo e na base da composição.
