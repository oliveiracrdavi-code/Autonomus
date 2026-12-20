# -*- coding: utf-8 -*-
"""orbita_ec: a camada da ÓRBITA para uma IA operar o EffectCraft (clone open source do After Effects).

Uso rápido (dentro de uma cena .py rodada por `ec.py construir`):

    from orbita_ec import Projeto, receitas as R
    p = Projeto()
    c = p.comp("Gancho", duracao=4, fundo="#F6F4EF")
    t = c.texto("Todo santo dia.", tamanho=140, estilo="ExtraBold", pos=(540, 980))
    R.revelar_palavras(t, t0=0.2)
    PROJETO = p          # o ec.py procura PROJETO (ou uma função cena() que devolve um Projeto)

Documentação: motion/ferramentas/effectcraft/README.md
"""
from .catalogo import CATALOGO, Catalogo, ErroOrbita, hex_para_rgba  # noqa: F401
from .cena import EASES, Animador, Camada, Comp, Efeito, Projeto  # noqa: F401
from . import receitas  # noqa: F401

__all__ = ["Projeto", "Comp", "Camada", "Efeito", "Animador", "EASES", "CATALOGO", "Catalogo", "ErroOrbita",
           "hex_para_rgba", "receitas"]
