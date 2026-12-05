
#!/usr/bin/env python3

import argparse
import json
import re
from pathlib import Path

MODELOS = {
    "financas": [
        ("ABERTURA", "Você já pensou em como {tema} pode mudar sua vida financeira?"),
        ("CONTEXTO", "Entender esse assunto é fundamental para tomar decisões mais conscientes."),
        ("EXPLICACAO", "Vamos compreender os principais conceitos com exemplos simples."),
        ("EXEMPLO", "Imagine uma pessoa que organiza seu orçamento e acompanha seus resultados."),
        ("ALERTA", "Toda decisão financeira envolve riscos. Nenhum resultado é garantido."),
        ("CONCLUSAO", "Informação, planejamento e disciplina são fundamentais.")
    ],
    "saude": [
        ("ABERTURA", "Você sabe o que acontece no corpo quando falamos de {tema}?"),
        ("CONTEXTO", "O corpo humano possui sistemas que trabalham em conjunto."),
        ("EXPLICACAO", "Vamos entender esse processo de maneira simples e visual."),
        ("EXEMPLO", "Imagine como pequenas mudanças nos hábitos podem influenciar o bem-estar."),
        ("ALERTA", "Cada organismo é diferente. Este conteúdo é educativo e não substitui orientação médica."),
        ("CONCLUSAO", "Conhecimento e hábitos saudáveis ajudam a cuidar melhor do corpo.")
    ],
    "educacao": [
        ("ABERTURA", "Hoje vamos descobrir algo interessante sobre {tema}."),
        ("CONTEXTO", "Primeiro, precisamos entender a origem e a importância desse assunto."),
        ("EXPLICACAO", "Vamos dividir o conhecimento em etapas fáceis de compreender."),
        ("EXEMPLO", "Observe como esse conceito aparece em situações do cotidiano."),
        ("ALERTA", "É importante verificar as informações e considerar o contexto."),
        ("CONCLUSAO", "Agora você conhece os principais pontos desse assunto.")
    ]
}


def limpar_nome(texto):
    nome = re.sub(r"[^a-zA-Z0-9_-]+", "_", texto.lower())
    return nome.strip("_") or "roteiro"


def gerar_roteiro(tema, categoria, minutos):
    modelo = MODELOS[categoria]
    quantidade = minutos * 6
    cenas = []

    for i in range(quantidade):
        titulo, narracao = modelo[i % len(modelo)]
        narracao = narracao.format(tema=tema)

        cenas.append({
            "numero": i + 1,
            "titulo": titulo,
            "duracao_segundos": 10,
            "narracao_pt_br": narracao,
            "visual_3d": (
                f"Animação 3D vertical sobre {tema}, "
                "estilo cinematográfico, iluminação profissional, "
                "câmera dinâmica e elementos visuais educativos."
            )
        })

    return {
        "titulo": tema,
        "categoria": categoria,
        "idioma": "Português brasileiro",
        "duracao_planejada_minutos": minutos,
        "total_de_cenas": quantidade,
        "cenas": cenas,
        "aviso": "Revise as informações antes de publicar."
    }


def main():
    parser = argparse.ArgumentParser(
        description="Gerador de roteiros do Studio Video3D"
    )

    parser.add_argument("--tema", required=True)
    parser.add_argument(
        "--categoria",
        choices=["financas", "saude", "educacao"],
        default="financas"
    )
    parser.add_argument(
        "--minutos",
        type=int,
        choices=range(1, 6),
        default=1
    )

    args = parser.parse_args()

    roteiro = gerar_roteiro(
        args.tema,
        args.categoria,
        args.minutos
    )

    pasta = Path("roteiros")
    pasta.mkdir(exist_ok=True)

    nome = limpar_nome(args.tema)

    arquivo_json = pasta / f"{nome}.json"
    arquivo_txt = pasta / f"{nome}.txt"

    arquivo_json.write_text(
        json.dumps(roteiro, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    texto = []

    texto.append(f"TEMA: {args.tema}")
    texto.append(f"CATEGORIA: {args.categoria}")
    texto.append("IDIOMA: Português brasileiro")
    texto.append("")

    for cena in roteiro["cenas"]:
        texto.append(f"CENA {cena['numero']}: {cena['titulo']}")
        texto.append(f"NARRAÇÃO: {cena['narracao_pt_br']}")
        texto.append(f"VISUAL 3D: {cena['visual_3d']}")
        texto.append("")

    arquivo_txt.write_text(
        "\n".join(texto),
        encoding="utf-8"
    )

    print("ROTEIRO GERADO COM SUCESSO!")
    print(f"Arquivo JSON: {arquivo_json}")
    print(f"Arquivo TXT: {arquivo_txt}")


if __name__ == "__main__":
    main()
