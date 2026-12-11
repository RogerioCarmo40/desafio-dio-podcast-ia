"""
Script reproduzível para síntese de voz neural do podcast
"Código em Órbita — A Jornada Dev com IA" (Desafio DIO).

Converte o roteiro limpo em `roteiros/episodio-01-narracao.txt`
para o arquivo de áudio `output/podcast_editado.mp3` utilizando
preferencialmente `edge-tts` (voz neural `pt-BR-AntonioNeural`),
com fallback automático para `gTTS`.
"""

import asyncio
from pathlib import Path
import sys

try:
    import truststore

    truststore.inject_into_ssl()
except ImportError:
    pass

BASE_DIR = Path(__file__).resolve().parent
INPUT_TEXT_PATH = BASE_DIR / "roteiros" / "episodio-01-narracao.txt"
OUTPUT_AUDIO_PATH = BASE_DIR / "output" / "podcast_editado.mp3"

VOICE = "pt-BR-AntonioNeural"
RATE = "+0%"
PITCH = "+0Hz"


async def gerar_com_edge_tts(texto: str, destino: Path) -> None:
    import edge_tts

    comunicador = edge_tts.Communicate(
        text=texto,
        voice=VOICE,
        rate=RATE,
        pitch=PITCH,
    )
    await comunicador.save(str(destino))


def gerar_com_gtts(texto: str, destino: Path) -> None:
    from gtts import gTTS

    tts = gTTS(text=texto, lang="pt", tld="com.br", slow=False)
    tts.save(str(destino))


def main() -> int:
    if not INPUT_TEXT_PATH.exists():
        print(f"Erro: arquivo de narração não encontrado em {INPUT_TEXT_PATH}")
        return 1

    texto = INPUT_TEXT_PATH.read_text(encoding="utf-8").strip()
    if not texto:
        print("Erro: o arquivo de narração está vazio.")
        return 1

    OUTPUT_AUDIO_PATH.parent.mkdir(parents=True, exist_ok=True)

    try:
        print(f"Sintetizando áudio com edge-tts ({VOICE})...")
        asyncio.run(gerar_com_edge_tts(texto, OUTPUT_AUDIO_PATH))
        motor = f"edge-tts ({VOICE})"
    except Exception as exc:
        print(f"Aviso: falha ao usar edge-tts ({exc}). Tentando fallback com gTTS...")
        try:
            gerar_com_gtts(texto, OUTPUT_AUDIO_PATH)
            motor = "gTTS (pt-BR)"
        except Exception as fallback_exc:
            print(f"Erro ao gerar áudio com gTTS: {fallback_exc}")
            return 1

    if not OUTPUT_AUDIO_PATH.exists() or OUTPUT_AUDIO_PATH.stat().st_size == 0:
        print("Erro: o arquivo de áudio não foi gerado ou está vazio.")
        return 1

    tamanho_kb = OUTPUT_AUDIO_PATH.stat().st_size / 1024
    print(f"Áudio gerado com sucesso via {motor}!")
    print(f"Arquivo: {OUTPUT_AUDIO_PATH}")
    print(f"Tamanho: {tamanho_kb:.1f} KB ({OUTPUT_AUDIO_PATH.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
