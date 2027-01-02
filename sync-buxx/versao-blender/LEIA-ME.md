# SYNC BUXX: versão nova feita no Blender

As duas artes refeitas do zero em 3D. As letras são texto digitável, as moedas são modelos 3D, o personagem é um desenho vetorial e a animação é feita com curvas. **Não há nenhuma imagem dentro dos arquivos.**

| | Arte 1 | Arte 2 |
|---|---|---|
| Projeto do Blender | [SYNC-BUXX-arte-1.blend](SYNC-BUXX-arte-1.blend) | [SYNC-BUXX-arte-2.blend](SYNC-BUXX-arte-2.blend) |
| GIF | [SYNC-BUXX-arte-1.gif](gif/SYNC-BUXX-arte-1.gif) | [SYNC-BUXX-arte-2.gif](gif/SYNC-BUXX-arte-2.gif) |
| Tamanho | 512×512, 25 fps | 512×512, 25 fps |
| Duração | 125 quadros (5 s) | 150 quadros (6 s) |
| Prints | [pasta arte-1](prints/arte-1) | [pasta arte-2](prints/arte-2) |

![Arte 1](gif/SYNC-BUXX-arte-1.gif) ![Arte 2](gif/SYNC-BUXX-arte-2.gif)

## Testar se o texto é de verdade

1. Instale o [Blender](https://www.blender.org/download/), que é grátis. Os arquivos foram feitos na versão 4.5.
2. Abra um dos arquivos `.blend`.
3. Clique nas letras SYNC e aperte **Tab**. Apague e escreva outro nome. Aperte **Tab** de novo para sair.
4. Aperte a **barra de espaço** para ver a animação com o nome novo. Se o PC for lento, passe o mouse na vista da esquerda, aperte **Z** e escolha **Sólido**.

Na Arte 1, a palavra SYNC é cortada em duas metades que usam o mesmo texto. Mudou uma, muda a outra.

## Prints e vídeo

- São **163 prints** de tela cheia: [80 da Arte 1](prints/arte-1) e [83 da Arte 2](prints/arte-2). Começam com o Blender vazio e seguem até a arte pronta. Depois mostram o nome sendo apagado e trocado, o cabelo do personagem mudando de cor e sendo apagado, a cena vista por outros ângulos e a lista de tudo o que existe no arquivo.
- **[Assistir ao vídeo](video/SYNC-BUXX-blender.mp4)** (3 min 50 s, 1080p, 60 quadros por segundo, sem som, 52 MB). O cursor faz o caminho inteiro na tela: abre menus, digita, gira, puxa pontos e arrasta a linha do tempo.
  - Quem move o cursor é o Claude, por programa, com ritmo parecido com o de uma mão. Não é a gravação de uma pessoa trabalhando.
  - A tela foi gravada quadro a quadro, sem as esperas da prévia do Blender.
  - As peças mais pesadas, como o personagem, entram por comando, uma etapa por vez.
  - É a mesma montagem dos prints, refeita para a gravação. Os arquivos `.blend` desta pasta são os dos prints.

## O que é cada parte

| Parte | Como foi feita |
|---|---|
| Letras SYNC e BUXX | texto do Blender com volume e chanfro, fontes Anton (Arte 1) e Montserrat (Arte 2) |
| Contorno e corte do texto | nós de geometria, que acompanham qualquer palavra |
| Moedas e portal | modelos 3D |
| Personagem | 66 desenhos vetoriais, um para cada tom de cor, com 18.534 pontos editáveis |
| Raios e faíscas | nós de geometria |
| Fundo, fumaça, redemoinho e brilhos | materiais calculados por nós |
| Movimento | chaves de animação e curvas |

## Como foi feito, sem enrolação

- É uma **versão nova**, parecida com os GIFs originais, e não uma cópia pixel por pixel. Os prints e o vídeo provam esta versão, não os GIFs antigos.
- O personagem foi traçado em vetor por cima da imagem do GIF original.
- Quem operou o Blender foi o Claude, por programa. O texto foi criado na janela com mouse e teclado. As outras peças foram criadas por comandos do próprio Blender, uma etapa por vez.
- Nenhum gerador de imagens foi usado para fazer esta versão.

## O que foi conferido

- Os arquivos desta pasta são os que foram montados nos prints, a partir do Blender vazio.
- Seis quadros tirados deles foram comparados, pixel por pixel, com os quadros usados nos GIFs: 12, 44 e 83 da Arte 1; 20, 70 e 128 da Arte 2. A maior diferença foi de 1 em 255.
- Nenhum dos dois arquivos `.blend` tem imagem dentro. Isso foi conferido na lista do próprio Blender e também lendo o arquivo por fora.

As fontes são livres (licença OFL) e estão na pasta [fontes](fontes), com as licenças.
