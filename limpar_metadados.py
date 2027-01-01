"""Gera copias sem metadados de fotos e videos. Os originais nao sao alterados."""
import argparse
import subprocess
import sys
from pathlib import Path

FOTOS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".heic", ".heif", ".avif"}
VIDEOS = {".mp4", ".mov", ".m4v", ".mkv", ".avi", ".webm", ".mts", ".m2ts", ".3gp", ".wmv"}


def comando_foto(exiftool, origem, destino):
    return [exiftool, "-charset", "filename=utf8", "-all=",
            "-tagsFromFile", "@", "-ICC_Profile", "-Orientation",
            "-o", str(destino), str(origem)]


def comando_video(ffmpeg, origem, destino, legendas=False):
    # Video (sem capa embutida) e audio. Trilhas de dados ficam de fora.
    mapas = ["-map", "0:V", "-map", "0:a?"]
    if legendas:
        mapas += ["-map", "0:s?"]
    return [ffmpeg, "-hide_banner", "-loglevel", "error", "-i", str(origem), *mapas,
            "-map_metadata", "-1", "-map_metadata:s", "-1", "-map_chapters", "-1",
            "-c", "copy", "-fflags", "+bitexact", "-n", str(destino)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("entrada", type=Path)
    p.add_argument("saida", type=Path)
    p.add_argument("--exiftool", default="exiftool")
    p.add_argument("--ffmpeg", default="ffmpeg")
    p.add_argument("--manter-legendas", action="store_true")
    args = p.parse_args()

    entrada, saida = args.entrada.resolve(), args.saida.resolve()
    if not entrada.is_dir():
        print(f"Pasta de entrada nao existe: {entrada}", file=sys.stderr)
        return 1
    if saida == entrada or entrada in saida.parents:
        print("A saida nao pode ficar dentro da entrada.", file=sys.stderr)
        return 1

    ok = falhas = 0
    ignorados = []
    for origem in sorted(entrada.rglob("*")):
        if not origem.is_file():
            continue
        relativo = origem.relative_to(entrada)
        ext = origem.suffix.lower()
        if ext in FOTOS:
            montar, ferramenta = comando_foto, args.exiftool
        elif ext in VIDEOS:
            montar = lambda *a: comando_video(*a, args.manter_legendas)
            ferramenta = args.ffmpeg
        else:
            ignorados.append(relativo)
            continue

        destino = saida / relativo
        if destino.exists():
            ignorados.append(relativo)
            continue
        print(relativo)
        try:
            destino.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(montar(ferramenta, origem, destino), check=True)
            ok += 1
        except (OSError, subprocess.CalledProcessError) as erro:
            falhas += 1
            print(f"ERRO em {relativo}: {erro}", file=sys.stderr)
            destino.unlink(missing_ok=True)

    print(f"\nLimpos: {ok} | Falhas: {falhas} | Ignorados (nao copiados): {len(ignorados)}")
    for item in ignorados:
        print(f"  - {item}")
    return 2 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
