# 🚀 Livro de Regras Virais

> **Módulo:** 04 · Motor Viral · **Status:** 🔵 Base pronta
> **Para que serve:** a LEI de viralização da ÓRBITA. São regras numeradas (RV-xx), cada uma com fonte, porquê, como aplicar, como checar e o erro que a IA costuma cometer. Junta o que os 16 vídeos virais de referência ensinam (FONTE-004) com o que o Instagram confirmou e com pesquisa de mercado.
> **Depende de:** [Algoritmo do Instagram](05-algoritmo-instagram.md), [Dossiês dos vídeos](../14-estilo-mestre/README.md) · **Alimenta:** [Template de Roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md), [OM-06 · Camada Estilo Mestre](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md), [Templates](../14-estilo-mestre/templates/README.md), [Scorecard](../08-qualidade/01-scorecard.md)
> **Dono(a):** [PREENCHER: nome] · **Última revisão:** 2026-12-20

> ⚙️ **Arquivo gerado.** A fonte da verdade é [`regras-virais.json`](regras-virais.json). Para mudar uma regra, edite o JSON e rode `python3 -I motion/ferramentas/regras/gerar_livro.py` a partir da raiz do repositório. Não edite este `.md` à mão.

## 1. Como a IA usa este livro

1. **Leia a etapa certa na hora certa.** As regras estão em ordem de produção (E0 → E7). No brief, aplique E0; no roteiro, E1, E2, E4 e E5; nos style frames e na animação, E3; na exportação, E6; depois de publicar, E7.
2. **Regra ⛔ eliminatória que falha = o vídeo não sai.** Ela reprova no Gate 3, antes até do Scorecard.
3. **Na ficha de produção, preencha a tabela de conformidade:** `RV-xx | aplicada como | checada (sim/não)`. Toda regra ⛔ precisa de uma linha.
4. **Nunca invente dados para cumprir uma regra.** Se a regra pede prova e não há dado real, demonstre (UI, processo, antes × depois) e marque `[PREENCHER: …]`.
5. **Força da regra:** 🟦 Plataforma: Dito ou documentado pelo Instagram/Meta (Mosseri, central de ajuda, blog oficial). Vale até a plataforma mudar: revisar todo mês. · 🟩 Referência viral: Observado e medido nos 16 vídeos de referência (FONTE-004), que viralizaram e converteram. Técnica comprovada na prática. · 🟨 Mercado: Estudos e blogs de terceiros. Útil, mas tratar números como aproximados. · 🟪 Hipótese [VALIDAR]: Proposta da ÓRBITA. [VALIDAR] com os dados da conta (11-laboratorio).

## 2. Mapa das etapas

| Etapa | Nome | Quando | Regras |
|---|---|---|---|
| E0 | Ideia e tema | Antes de escrever o roteiro: no brief. | RV-01, RV-02, RV-03, RV-04, RV-05, RV-06, RV-07, RV-08, RV-09 |
| E1 | Gancho (0–3 s) | Primeira coisa do roteiro e do storyboard. | RV-10, RV-11, RV-12, RV-13, RV-14, RV-15, RV-16, RV-17, RV-18, RV-19 |
| E2 | Retenção (o corpo) | Roteiro em beats, edição e animação. | RV-20, RV-21, RV-22, RV-23, RV-24, RV-25, RV-26, RV-27, RV-28, RV-29, RV-30, RV-31, RV-32 |
| E3 | Beleza e acabamento | Style frames (Gate 2) e animação. | RV-40, RV-41, RV-42, RV-43, RV-44, RV-45 |
| E4 | Envio, salvamento e seguir | Roteiro e revisão final. | RV-50, RV-51, RV-52, RV-53, RV-54 |
| E5 | CTA e conversão | Último beat do roteiro e legenda. | RV-60, RV-61, RV-62, RV-63, RV-64 |
| E6 | Publicação | Exportação, capa, legenda e postagem. | RV-70, RV-71, RV-72, RV-73, RV-74, RV-75, RV-76, RV-77, RV-78, RV-79 |
| E7 | Medição e iteração | 24 h, 72 h e 7 dias depois de publicar. | RV-80, RV-81, RV-82, RV-83 |

## 3. Checklist eliminatório (Gate 3)

Copie para a ficha de produção. Qualquer caixa vazia = o vídeo volta.

- [ ] **RV-01 · Uma tese por vídeo**: Uma pessoa que viu o vídeo uma vez consegue repetir a tese com as próprias palavras.
- [ ] **RV-04 · Regra dos 3 C em todo vídeo**: As 3 marcas estão presentes no roteiro aprovado no Gate 1.
- [ ] **RV-07 · Pense no ENVIO antes de escrever**: O campo 'Motivo de envio' está preenchido com um destinatário concreto.
- [ ] **RV-09 · Originalidade de verdade**: Todos os assets da ficha têm origem própria ou licença.
- [ ] **RV-10 · Comece pelo mais impactante, nunca por 'oi, eu sou…'**: O frame de 0,0 s não é vazio nem logo, e não há saudação ou apresentação nos primeiros 3 s.
- [ ] **RV-11 · Entendido em 3 s, aterrissado em 1 s**: No contact sheet de 0–3 s a palavra-chave já se lê no frame de 0,5 s; a fala do gancho, cronometrada, dura ≤ 3 s.
- [ ] **RV-16 · Número + promessa + recorte de tempo**: Contar os itens entregues = o número prometido; duração ≤ o tempo prometido.
- [ ] **RV-17 · Gancho visual: nunca um quadro vazio**: Exporte o frame 0 e veja em tamanho de celular, com o overlay de zonas seguras.
- [ ] **RV-20 · Anuncie a estrutura e pague a promessa**: Para cada promessa do gancho existe uma cena de pagamento identificável no roteiro.
- [ ] **RV-21 · Ritmo: um evento visual novo a cada 1–3 s**: Rodar `ferramentas/estudo-de-video/analisar.py` no render e comparar cortes/min, % de quadro em movimento e maior trecho parado com a faixa do template.
- [ ] **RV-27 · Prova com caso concreto e número REAL**: Cada número da tela tem fonte registrada; nenhum caso sem autorização.
- [ ] **RV-31 · Legenda sempre (o vídeo se entende sem som)**: Assistir mudo: dá para entender tudo?
- [ ] **RV-42 · Acabamento de quem cobra caro**: Scorecard ≥ 85 e Padrão 'nada simples' aprovado.
- [ ] **RV-43 · Cada vídeo com cara própria, dentro da caixinha OpenMind**: O motor anti-repetição não aponta conflito com os últimos 6 posts.
- [ ] **RV-44 · Zero cara de IA**: Checklist anti-IA 100% aprovado.
- [ ] **RV-45 · Qualidade técnica que a plataforma exige**: ffprobe confere resolução, fps e áudio; revisão visual de 4 crops.
- [ ] **RV-52 · Autoridade emprestada, sem usar a marca alheia**: Nenhuma marca, logo ou foto de terceiro na arte.
- [ ] **RV-60 · Um CTA, no fim, com próximo passo concreto**: Contagem de CTAs = 1.
- [ ] **RV-63 · Ancoragem honesta de preço**: A âncora tem fonte na ficha e nenhum preço é inventado.
- [ ] **RV-70 · Duração: ~40 s em média, nunca acima de 3 min**: Duração ≤ 180 s (eliminatória). A média dos vídeos publicados no mês fica perto de 40 s.
- [ ] **RV-71 · No máximo 5 hashtags**: Contagem ≤ 5.
- [ ] **RV-73 · Capa legível no recorte 3:4**: O recorte 3:4, reduzido para 360 px de largura, continua legível.
- [ ] **RV-74 · Zonas seguras**: O style frame com overlay não tem texto essencial nas zonas.
- [ ] **RV-75 · Sem marca d'água, bordas ou logos de outros apps**: Revisão visual dos 4 cantos em 5 frames.
- [ ] **RV-76 · IA fotorrealista exige rótulo**: Asset de IA realista ⇒ rótulo ativado.
- [ ] **RV-79 · Sempre com som**: ffprobe mostra uma faixa de áudio; escuta de conferência.

## 4. As regras, etapa por etapa

### E0 · Ideia e tema

*Quando:* Antes de escrever o roteiro: no brief.

#### RV-01 · Uma tese por vídeo ⛔ eliminatória

**Regra.** Cada vídeo defende UMA tese que cabe numa frase de até 12 palavras. Cada cena serve a essa tese, e cada cena carrega uma ideia só.

**Por quê.** O espectador decide em segundos se a mensagem é para ele. Mensagem difusa vira deslize. O Instagram também classifica a conta por tópicos, e vídeo sem tese confunde essa classificação.

**Como aplicar.**
- Escreva a tese no campo 'Tese' da ficha de produção ANTES do roteiro.
- Corte toda frase que não prova, não ilustra ou não vende a tese.
- Uma ideia por cena: se a cena tem duas ideias, vira duas cenas.

**Como checar.** Uma pessoa que viu o vídeo uma vez consegue repetir a tese com as próprias palavras.

**Exemplo OpenMind.** Tese no molde do V11: 'Responder em 10 minutos já é perder o cliente.' O dado da OpenMind que sustenta a tese entra como [PREENCHER: dado real].

**Erro comum da IA.** A IA enfia cinco ideias soltas num vídeo de 20 s, e nenhuma fica na memória.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V14](../14-estilo-mestre/dossies/V14-regra-dos-3c-colagem-marketing.md) (00:21–00:37): 1º C: clareza, a marca tem que ser entendida em segundos. · ⚙️ Prompt base P5: 'Keep it to one idea per shot.'
  
**Ligações:** [01-template-de-roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md)

#### RV-02 · O cliente é o herói; a OpenMind é o guia

**Regra.** O protagonista do vídeo é o cliente e a vida dele depois do problema resolvido. A OpenMind aparece como o guia ou a ferramenta que leva até lá.

**Por quê.** As pessoas se interessam pela própria história. Vídeo que fala da empresa vira catálogo e é deslizado.

**Como aplicar.**
- O sujeito das frases é 'você' (o cliente), não 'nós'.
- Mostre o resultado na rotina do cliente: agenda cheia, menos horas perdidas, venda fechada.
- A OpenMind entra no meio ou no fim como o 'como'.

**Como checar.** No roteiro, 'você/seu/sua' aparece pelo menos 2× mais que 'nós/a OpenMind/eu'.

**Exemplo OpenMind.** 'Você cuida do seu negócio. A gente cuida de [PREENCHER: o que a OpenMind faz].' Mesma estrutura do fechamento do V09.

**Erro comum da IA.** A IA começa com 'A OpenMind é uma empresa inovadora que…'.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:25–00:36): Donald Miller: o cliente é o protagonista; você é o guia. · 🎞️ [V09](../14-estilo-mestre/dossies/V09-bastidores-anuncio-dentista-ia-whatsapp.md) (00:24–00:29): 'Você cuida do sorriso dos pacientes. A gente cuida de lotar a sua agenda.'
  
**Ligações:** [03-posicionamento-e-voz](../01-fundacao/03-posicionamento-e-voz.md)

#### RV-03 · Venda a ideia por trás do produto

**Regra.** Abra pela transformação, pela identidade ou pela história. Funcionalidade só entra como prova, nunca como abertura.

**Por quê.** As marcas que dominam vendem a ideia por trás do produto. Lista de funções não gera envio nem desejo.

**Como aplicar.**
- Pergunte: que identidade o cliente ganha ('a empresa que responde na hora', 'o dono que tirou férias')?
- Use a funcionalidade como cena de prova no meio do vídeo.

**Como checar.** Nenhuma cena da primeira metade do vídeo é uma lista de funcionalidades.

**Exemplo OpenMind.** Em vez de 'nossa IA tem 12 integrações', mostre 'o dono que dormiu e acordou com [PREENCHER: resultado real]'.

**Erro comum da IA.** A IA abre com 'Conheça os 5 recursos incríveis…'.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V14](../14-estilo-mestre/dossies/V14-regra-dos-3c-colagem-marketing.md) (00:37–00:51): A Nike não posta catálogo: posta história de atleta, superação e identidade.
  
**Ligações:** [01-pilares-e-mix](01-pilares-e-mix.md)

#### RV-04 · Regra dos 3 C em todo vídeo ⛔ eliminatória

**Regra.** Todo vídeo tem Clareza (tese entendida em até 3 s), Conteúdo (valor ou história que prende) e Conversão (um próximo passo).

**Por quê.** Sem clareza a pessoa desliza. Sem conteúdo não há motivo para ficar. Sem conversão a marca 'só diverte e não vende nada'.

**Como aplicar.**
- No roteiro, marque [C1] na linha da tese, [C2] no bloco de valor ou história e [C3] no CTA.
- Se faltar uma marca, o roteiro volta.

**Como checar.** As 3 marcas estão presentes no roteiro aprovado no Gate 1.

**Exemplo OpenMind.** [C1] 'Responder rápido vende mais.' [C2] demonstração da resposta automática em 3 s. [C3] 'Fale com a OpenMind: [PREENCHER: canal]'.

**Erro comum da IA.** Vídeo bonito sem CTA, ou CTA sem conteúdo antes.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V14](../14-estilo-mestre/dossies/V14-regra-dos-3c-colagem-marketing.md) (00:14–01:13): Regra dos 3 C: clareza, conteúdo, conversão; as marcas que dominam usam os três.
  
**Ligações:** [01-template-de-roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md)

#### RV-05 · Comece pelo porquê (pilar Manifesto)

**Regra.** De tempos em tempos, o vídeo é sobre POR QUE a OpenMind existe, não sobre o que ela faz.

**Por quê.** 'As pessoas não compram o que você faz, compram por que você faz.' O porquê cria identificação e envio.

**Como aplicar.**
- Pelo menos 1 a cada 6–8 vídeos no pilar Manifesto.
- O porquê vem do dono, nunca inventado pela IA.

**Como checar.** O calendário do mês tem pelo menos 1 vídeo de porquê.

**Exemplo OpenMind.** [PREENCHER: por que a OpenMind foi criada, nas palavras do fundador]

**Erro comum da IA.** A IA inventa uma história de origem emocionante que nunca aconteceu.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:35–00:43): Simon Sinek: comece pelo porquê; 'Por que você abriu o seu negócio? Isso também é conteúdo.'
  
**Ligações:** [01-pilares-e-mix](01-pilares-e-mix.md)

#### RV-06 · Fale de pessoas, com um personagem concreto

**Regra.** Todo roteiro tem uma pessoa ou situação concreta do público (profissão, cidade, momento do dia), não uma abstração.

**Por quê.** Os vídeos que viralizam 'não falam de algoritmo nem de horário de postar: falam de pessoas'. Personagem concreto gera o 'isso sou eu'.

**Como aplicar.**
- Nos primeiros 10 s, nomeie quem sofre o problema: 'você, que é dentista…', 'empresário de [cidade] e região…'.
- Varie o personagem entre vídeos (nicho, porte, momento).

**Como checar.** Há um personagem ou situação concreta nos primeiros 10 s.

**Exemplo OpenMind.** 'Você, que tem uma clínica e recebe 80 mensagens por dia…' (só se o público-alvo da OpenMind incluir esse nicho: [PREENCHER: nichos reais]).

**Erro comum da IA.** 'Empresas de todos os tamanhos podem se beneficiar…'.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:43–00:51): 'Nenhum deles fala de algoritmo… Todos falam de pessoas.' · 🎞️ [V09](../14-estilo-mestre/dossies/V09-bastidores-anuncio-dentista-ia-whatsapp.md) (00:00–00:11): O dentista que recebe mensagens e perde pacientes. · 🎞️ [V10](../14-estilo-mestre/dossies/V10-bastidores-anuncio-agencia-trafego-local.md) (00:00–00:06): 'Você, empresário de Pitanga e região…'
  
**Ligações:** [02-avatar-e-publico](../01-fundacao/02-avatar-e-publico.md)

#### RV-07 · Pense no ENVIO antes de escrever ⛔ eliminatória

**Regra.** Antes do roteiro, responda: quem manda este vídeo para quem, e por quê?

**Por quê.** Envios por alcance estão entre os 3 sinais que mais pesam nos Reels e pesam mais para alcançar quem não segue a conta.

**Como aplicar.**
- Campo 'Motivo de envio' no brief: utilidade ('manda pro sócio'), identificação ('isso é você'), humor ou tese polêmica.
- Se a resposta for 'ninguém mandaria', reescreva a ideia.

**Como checar.** O campo 'Motivo de envio' está preenchido com um destinatário concreto.

**Exemplo OpenMind.** 'O dono manda para a secretária: "é isso que acontece com a gente".'

**Erro comum da IA.** Vídeo genérico que ninguém tem motivo para repassar.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://buffer.com/resources//instagram-algorithms/>: Watch time, likes/reach e sends/reach são os sinais de maior peso; envios pesam mais para não seguidores. · 🌐 <https://t3n.de/news/instagram-chef-mosseri-warum-viele-reels-views-kein-zeichen-fuer-erfolg-sind-1744320/>: Mosseri, fev/2025.
  
**Ligações:** [05-algoritmo-instagram](05-algoritmo-instagram.md), [02-playbook-de-publicacao](../09-distribuicao/02-playbook-de-publicacao.md)

#### RV-08 · Poucos temas, sempre os mesmos

**Regra.** Todo vídeo pertence a um dos pilares da conta. Nada de tema solto fora dos pilares.

**Por quê.** O usuário agora vê e edita os tópicos do próprio algoritmo ('Your Algorithm'). Conta coerente é recomendada para quem pediu aquele tema.

**Como aplicar.**
- Marque o pilar na ficha.
- Se o tema não cabe em nenhum pilar, ele não entra no calendário.

**Como checar.** O pilar está marcado na ficha de produção.

**Exemplo OpenMind.** Pilares em [Pilares & Mix](01-pilares-e-mix.md).

**Erro comum da IA.** Seguir uma trend que não tem nada a ver com a OpenMind.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://about.instagram.com/blog/announcements/reels-algorithm-control>: 'Your Algorithm': lançado em 10/12/2025 e global em inglês (Feed, Reels, Explore) desde 10/06/2026.
  
**Ligações:** [01-pilares-e-mix](01-pilares-e-mix.md)

#### RV-09 · Originalidade de verdade ⛔ eliminatória

**Regra.** Só conteúdo próprio. Referência entra como TÉCNICA, nunca como recorte. Nada de repost, marca d'água ou trecho de vídeo alheio.

**Por quê.** O Instagram tira das recomendações quem reposta ou faz edição de baixo esforço. Borda, marca d'água, legenda ou crédito não tornam algo original, nem mudar a velocidade ou postar print. A conta volta a ser elegível quando a maioria dos posts dos últimos 30 dias é original.

**Como aplicar.**
- Liste todos os assets na ficha com a origem de cada um (próprio, licenciado, gerado).
- Nada de clipes dos vídeos de referência, nem como 'exemplo'.

**Como checar.** Todos os assets da ficha têm origem própria ou licença.

**Exemplo OpenMind.** Recriar a mecânica de cor do V02 com tela, cartões e cores próprios da OpenMind.

**Erro comum da IA.** Usar o meme ou o trecho viral original 'porque todo mundo usa'.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://creators.instagram.com/blog/rewarding-original-creators-on-instagram> · 🌐 <https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/>: Abr/2026: a regra foi estendida a fotos e carrosséis. · 🌐 <https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/>
  
**Ligações:** [05-algoritmo-instagram](05-algoritmo-instagram.md)

### E1 · Gancho (0–3 s)

*Quando:* Primeira coisa do roteiro e do storyboard.

#### RV-10 · Comece pelo mais impactante, nunca por 'oi, eu sou…' ⛔ eliminatória

**Regra.** A primeira frase e o primeiro frame entregam o mais forte do vídeo: tese, consequência, número ou imagem. Zero saudação, zero apresentação, zero logo no começo.

**Por quê.** 'O seu cliente decide em um segundo se fica ou não.' O Instagram mede o deslize nos primeiros segundos (skip rate).

**Como aplicar.**
- Frase 1 = a frase mais forte do roteiro. Se ela está no meio, traga para o começo.
- Frame 0,0 s já mostra a palavra, o objeto ou o rosto com gesto.
- A logo só aparece no end card.

**Como checar.** O frame de 0,0 s não é vazio nem logo, e não há saudação ou apresentação nos primeiros 3 s.

**Exemplo OpenMind.** Abrir com 'Seu cliente já foi para o concorrente.' em vez de 'Olá, aqui é a OpenMind'.

**Erro comum da IA.** Fade-in de 1 s do preto, logo animada e depois o assunto.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:03–00:15): MrBeast: 'os primeiros segundos decidem tudo… comece pelo mais impactante. Não com um oi, eu sou a Maria.' · 🌐 <https://metricool.com/instagram-reel-analytics/>: Skip rate e gráfico de retenção.
  
**Ligações:** [03-banco-de-ganchos](03-banco-de-ganchos.md), [04-arquitetura-de-retencao](04-arquitetura-de-retencao.md)

#### RV-11 · Entendido em 3 s, aterrissado em 1 s ⛔ eliminatória

**Regra.** A palavra-chave do gancho está legível até 0,6 s. A fala do gancho termina em até 3 s, ou seja, no máximo ~12 palavras.

**Por quê.** 'Se a tua mensagem não é entendida nos primeiros 3 segundos, a pessoa vai continuar rolando a tela.'

**Como aplicar.**
- Gancho falado com ≤ 12 palavras (a 4 palavras/s).
- A palavra-chave entra animada e assenta até 0,6 s, em tamanho legível no celular (altura de letra ≥ 6% da altura do quadro).
- Se não cabe em 3 s, corte palavras, não acelere a fala.

**Como checar.** No contact sheet de 0–3 s a palavra-chave já se lê no frame de 0,5 s; a fala do gancho, cronometrada, dura ≤ 3 s.

**Exemplo OpenMind.** '10 minutos sem resposta = cliente perdido.' (7 palavras)

**Erro comum da IA.** Gancho de 25 palavras com a ideia no fim.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V14](../14-estilo-mestre/dossies/V14-regra-dos-3c-colagem-marketing.md) (00:32–00:37): Mensagem entendida nos 3 primeiros segundos. · 🌐 <https://metricool.com/instagram-reel-analytics/>: O skip rate mede quem desliza nos primeiros 3 segundos.
  
**Ligações:** [03-banco-de-ganchos](03-banco-de-ganchos.md), [02-texto-cinetico-e-legendas](../03-motion-system/02-texto-cinetico-e-legendas.md)

#### RV-12 · Empilhe camadas no gancho (método V15)

**Regra.** Construa o gancho em camadas: (1) tema ou pergunta, (2) superlativo, (3) resultado ou negação, (4) número, (5) prova, (6) urgência. O gancho final usa pelo menos 3 camadas e cabe em 3 s.

**Por quê.** O V15 mostra a mesma frase ganhando força a cada camada, e o contador de views sobe de 100 para 10,2 mi à medida que as camadas entram. Cada camada responde a um 'e daí?' do espectador.

**Como aplicar.**
- Escreva as 6 versões, uma por camada: 'Como responder clientes?' → 'A melhor forma de responder clientes' → '…sem perder nenhum' → 'As 3 formas…' → 'Testei [PREENCHER] formas…' → '…e você aplica hoje'.
- Escolha a versão com ≥ 3 camadas que caiba em 3 s.
- Prova (camada 5) só com dado real; sem dado, use outra camada.

**Como checar.** O gancho final tem ≥ 3 camadas e nenhuma prova inventada.

**Exemplo OpenMind.** 'As 3 respostas automáticas que nenhum cliente percebe que são de IA.' (número + resultado + curiosidade)

**Erro comum da IA.** Gancho de uma camada só ('Dicas de atendimento').

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V15](../14-estilo-mestre/dossies/V15-camadas-de-gancho-contador-views.md) (00:00–00:20): 'Como criar um bom gancho?' → 'a melhor forma' → 'que ninguém pula' → 'as 3 melhores formas' → 'eu testei 30 ganchos… impossível de pular'; o contador vai de 100 a 10,2 mi.
  
**Ligações:** [03-banco-de-ganchos](03-banco-de-ganchos.md), [06-dicas-de-viralizacao](../14-estilo-mestre/06-dicas-de-viralizacao.md)

#### RV-13 · As 10 aberturas que sempre funcionam (V01)

**Regra.** Use uma das 10 aberturas do V01 como primeira frase e complete com o tema em até 3 s. A mesma abertura não pode repetir em 2 vídeos seguidos.

**Por quê.** São interruptores de padrão testados: criam curiosidade, urgência ou identificação antes do assunto.

**Como aplicar.**
- As 10 aberturas: 1 'Ninguém comenta isso' · 2 'Eu queria ter sabido disso antes' · 3 'Pare por um segundo' · 4 'Já reparou nesse padrão?' · 5 'Eis a verdade' · 6 'Deixa eu te poupar horas' · 7 'Isso pode te surpreender' · 8 'Você precisa disso agora' · 9 'Você pode não concordar com isso' · 10 'Acabei de descobrir isso'.
- Abertura + tema: 'Ninguém comenta isso sobre atender no WhatsApp: …'.
- Registre a abertura usada no registro de variação.

**Como checar.** A abertura é diferente das usadas nos 2 últimos vídeos (registro de variação).

**Exemplo OpenMind.** 'Deixa eu te poupar horas: estas 3 mensagens o seu time não precisa mais digitar.'

**Erro comum da IA.** Usar sempre a mesma abertura até ela virar ruído.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V01](../14-estilo-mestre/dossies/V01-10-ganchos-talking-head.md) (00:00–00:19): Lista na tela sob o título fixo '10 ganchos que sempre funcionam'; termina em 'ME SEGUIR'.
  
**Ligações:** [03-banco-de-ganchos](03-banco-de-ganchos.md)

#### RV-14 · Gancho condicional espelhado (V13)

**Regra.** 'Se você fizer A → resultado ruim. Se fizer B → resultado bom.' As duas condições em até 10 s; a explicação vem logo depois.

**Por quê.** O espelho cria contraste imediato e uma pergunta ('por quê?') que só o vídeo responde.

**Como aplicar.**
- Escreva A e B com as mesmas palavras, trocando só o ponto-chave (depois/antes, demora/rapidez).
- Na tela: duas linhas espelhadas, a ruim e a boa, com cores de contraste e a palavra que muda destacada.

**Como checar.** As duas condições aparecem em ≤ 10 s, com a palavra que muda destacada.

**Exemplo OpenMind.** 'Se você responde em 10 minutos, o cliente esfria. Se responde em 10 segundos, ele compra.' (números só se forem reais ou ilustrativos e marcados como exemplo)

**Erro comum da IA.** Explicar o conceito antes de mostrar o contraste.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V13](../14-estilo-mestre/dossies/V13-truque-preco-antecipado.md) (00:00–00:09): 'Se você falar o preço depois… vai pedir desconto. Se falar antes… não vai pedir.'
  
**Ligações:** [03-banco-de-ganchos](03-banco-de-ganchos.md)

#### RV-15 · Dor concreta + consequência imediata + nicho nomeado

**Regra.** Pergunta sobre um erro cotidiano e específico do público (tempo, canal, situação) + a consequência concreta, em até 6 s. Quando possível, nomeie o nicho.

**Por quê.** A pessoa se reconhece no erro ('isso acontece comigo') e a consequência cria urgência.

**Como aplicar.**
- Erro com número ou detalhe: '10 minutos para responder no WhatsApp'.
- Consequência na frase seguinte: 'o cliente já foi falar com o concorrente'.
- O visual mostra a cena: UI de chat, relógio correndo, notificação sem resposta.

**Como checar.** O erro é específico (tem número, canal ou situação) e a consequência é concreta.

**Exemplo OpenMind.** 'Sabe quantos clientes desistem enquanto esperam sua resposta?' + a UI mostra a conversa 'visualizada' sem resposta. Número real = [PREENCHER].

**Erro comum da IA.** 'Você quer melhorar seu atendimento?' (genérico, sem dor).

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V11](../14-estilo-mestre/dossies/V11-anuncio-motion-atendimento-ia-mundos-de-cor.md) (00:00–00:07): 'Sabe o que acontece quando você demora 10 minutos para responder no WhatsApp? O cliente já foi falar com o concorrente.' · 🎞️ [V09](../14-estilo-mestre/dossies/V09-bastidores-anuncio-dentista-ia-whatsapp.md) (00:00–00:11): Dentista: mensagens que só pedem preço e somem, secretária perdendo horas, agenda vazia.
  
**Ligações:** [03-banco-de-ganchos](03-banco-de-ganchos.md)

#### RV-16 · Número + promessa + recorte de tempo ⛔ eliminatória

**Regra.** Quando o vídeo é lista ou aula, o título traz número + promessa e, se couber, um recorte de tempo ('em 30 segundos'). O número prometido é entregue inteiro.

**Por quê.** Número dá tamanho à promessa e cria contagem mental; o tempo curto reduz o custo de ficar.

**Como aplicar.**
- '3 erros que…', '4 ideias que…', 'Regra de… em 30 segundos'.
- Mostre o contador ou a numeração (1/3, 2/3, 3/3).

**Como checar.** Contar os itens entregues = o número prometido; duração ≤ o tempo prometido.

**Exemplo OpenMind.** '3 automações que pagam a conta em 30 dias' (só se for verdade: [PREENCHER])

**Erro comum da IA.** Prometer 5 e entregar 3, ou prometer 30 s e durar 50.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V12](../14-estilo-mestre/dossies/V12-regra-aurea-cores-30s.md) (00:00–00:03): 'Regrinha… de design em 30 segundos, bora?' com contagem regressiva. · 🎞️ [V01](../14-estilo-mestre/dossies/V01-10-ganchos-talking-head.md) (00:00): '10 ganchos que sempre funcionam'. · 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:00–00:03): 'Quatro ideias que eu trouxe dos Estados Unidos… Parte 2'.
  
**Ligações:** [02-biblioteca-de-formatos](02-biblioteca-de-formatos.md)

#### RV-17 · Gancho visual: nunca um quadro vazio ⛔ eliminatória

**Regra.** No frame 0, uma palavra ou número grande, o objeto herói ou o rosto com gesto. Tudo fora das zonas da interface do Instagram.

**Por quê.** No feed, o primeiro frame é a 'capa em movimento': quadro vazio ou escuro = deslize.

**Como aplicar.**
- Palavra ou número ocupando ≥ 25% da largura útil, ou objeto herói ≥ 30% da área.
- Nada essencial no topo (~250–270 px), na base (~420 px) nem na direita (~140 px) em 1080×1920.

**Como checar.** Exporte o frame 0 e veja em tamanho de celular, com o overlay de zonas seguras.

**Exemplo OpenMind.** '10 MIN' gigante com o ponteiro de um relógio correndo atrás das letras.

**Erro comum da IA.** Começar com fundo gradiente vazio e o texto entrando aos 0,8 s.

**Força:** 🟩 Referência viral · **Fontes:** ⚙️ Prompt base P5: Palavra/número gigante atrás da cabeça; 'nothing waits on an empty frame'. · 🌐 <https://www.hopperhq.com/blog/instagram-reel-size/>: Zonas seguras derivadas da Meta.
  
**Ligações:** [02-specs-instagram-e-render](../07-producao/02-specs-instagram-e-render.md)

#### RV-18 · Título-âncora fixo enquanto o corpo muda

**Regra.** Em listas e aulas, um título curto fica fixo no alto (dentro da zona segura) o vídeo todo, enquanto o item atual muda embaixo.

**Por quê.** Quem entra no meio do loop entende o assunto na hora, e a lista vira uma 'barra de progresso' mental.

**Como aplicar.**
- Título-âncora de 3–6 palavras.
- Item atual numerado e em destaque, sincronizado com a fala.

**Como checar.** Quem começa a ver no segundo 10 entende o assunto sem voltar.

**Exemplo OpenMind.** Âncora: '3 sinais de que você perde vendas no WhatsApp' + item '2. Cliente sem resposta à noite'.

**Erro comum da IA.** Título que aparece e some no primeiro segundo.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V01](../14-estilo-mestre/dossies/V01-10-ganchos-talking-head.md) (00:00–00:19): Título fixo no topo; itens numerados no centro-baixo.
  
**Ligações:** [02-texto-cinetico-e-legendas](../03-motion-system/02-texto-cinetico-e-legendas.md)

#### RV-19 · Teste ganchos com Trial Reels

**Regra.** Para ideias importantes, publique 2–3 versões com ganchos diferentes como Trial Reels e promova a vencedora. Compare trial com trial.

**Por quê.** Trial Reels vão só para não seguidores. Como alcançam menos, quase sempre, Mosseri manda comparar trial com trial.

**Como aplicar.**
- Mesmo corpo, só o gancho muda (texto e primeiro frame).
- Esperar ~24 h pelos insights e comparar o skip rate e o % assistido.
- Registrar em Testes & Hall da Fama.

**Como checar.** O teste está registrado com o vencedor e o motivo.

**Exemplo OpenMind.** A: 'Seu cliente já foi para o concorrente.' × B: 'Pare de perder venda à noite.'

**Erro comum da IA.** Comparar o trial com Reels normais e concluir que 'trial não funciona'.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://creators.instagram.com/blog/instagram-trial-reels> · 🌐 <https://buffer.com/resources/instagram-trial-reels/>: Mosseri: compare trials com outros trials.
  
**Ligações:** [03-testes-e-hall-da-fama](../11-laboratorio/03-testes-e-hall-da-fama.md)

### E2 · Retenção (o corpo)

*Quando:* Roteiro em beats, edição e animação.

#### RV-20 · Anuncie a estrutura e pague a promessa ⛔ eliminatória

**Regra.** Diga quantas partes o vídeo tem ('duas regras importantíssimas', 'em primeiro lugar…'), numere na tela e entregue na ordem. Promessa feita é promessa paga.

**Por quê.** Loop aberto: o cérebro quer fechar a lista. Promessa não paga destrói a confiança e o % assistido.

**Como aplicar.**
- Anuncie a estrutura até 30% da duração.
- Numeração grande na tela a cada item ('Regra nº 1').
- Cada promessa do gancho tem uma cena de pagamento.

**Como checar.** Para cada promessa do gancho existe uma cena de pagamento identificável no roteiro.

**Exemplo OpenMind.** 'Existem 2 regras para a IA responder como gente. Regra nº 1: …'

**Erro comum da IA.** Prometer 'o segredo' e nunca dizer qual é.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V13](../14-estilo-mestre/dossies/V13-truque-preco-antecipado.md) (00:22–00:55): 'Existem duas regras importantíssimas…', 'Regra número 1', 'regra número 2'. · 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:03–00:43): 'Em primeiro lugar… em quarto lugar'.
  
**Ligações:** [04-arquitetura-de-retencao](04-arquitetura-de-retencao.md)

#### RV-21 · Ritmo: um evento visual novo a cada 1–3 s ⛔ eliminatória

**Regra.** Sempre há algo mudando: corte, zoom, palavra, elemento entrando, troca de cor. Em vídeo falado, no máximo 2–3 s sem novidade visual; em motion puro, no máximo 1,5 s. Nenhum trecho totalmente parado acima de 0,6 s, salvo demonstração com fala.

**Por quê.** As referências virais medem de 9 a 38 cortes/min, com plano médio de 1,4 a 5,8 s e trecho parado máximo de 0,35–0,6 s nas peças dinâmicas.

**Como aplicar.**
- Planeje os eventos no beat sheet com o tempo de cada um.
- Talking-head didático: 13–22 cortes ou punch-ins por minuto. Motion/anúncio: 20–38.
- Demonstração longa (ex.: seletor de cor) só com fala contínua e algo se mexendo.

**Como checar.** Rodar `ferramentas/estudo-de-video/analisar.py` no render e comparar cortes/min, % de quadro em movimento e maior trecho parado com a faixa do template.

**Exemplo OpenMind.** Reel de 20 s com 8 cortes + 6 punch-ins + texto a cada frase.

**Erro comum da IA.** A IA faz cenas de 4–5 s com um único texto aparecendo e nada mais.

**Força:** 🟩 Referência viral · **Fontes:** 📏 Dado medido: FONTE-004: Métricas medidas: V04 38,2 cortes/min (plano 1,38 s); V16 9,2 (5,82 s); V01 maior trecho parado 0,6 s; V16 0,35 s; V12 parado 10,85 s com fala e seletor.
  
**Ligações:** [04-arquitetura-de-retencao](04-arquitetura-de-retencao.md), [02-dna-de-movimento](../14-estilo-mestre/02-dna-de-movimento.md)

#### RV-22 · Fala densa, sem respiro morto

**Regra.** Na fala de dica, ritmo de 3,5–4,5 palavras por segundo, cortando silêncios acima de 0,3–0,4 s. Mantenha as respirações curtas naturais.

**Por quê.** O V02 fala a 4,45 palavras/s: densidade prende. Silêncio longo é ponto de saída. Corte total de respiração soa robótico.

**Como aplicar.**
- Jump cut nos silêncios > 0,4 s.
- Não acelere o áudio: corte palavras do roteiro.

**Como checar.** Número de palavras ÷ duração da fala entre 3,5 e 4,5; nenhum silêncio > 0,4 s.

**Exemplo OpenMind.** Roteiro de 20 s com 70–85 palavras.

**Erro comum da IA.** Locução lenta e 'de comercial', com pausas dramáticas sem imagem nova.

**Força:** 🟩 Referência viral · **Fontes:** 📏 Dado medido: V02: 4,45 palavras/s medido na transcrição com timestamps.
  
**Ligações:** [01-template-de-roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md)

#### RV-23 · Texto dinâmico na ordem da fala, com zoom

**Regra.** A palavra-chave entra na tela no frame em que é dita (±2 frames) e, no mesmo instante, a câmera dá um punch-in de 6–12%.

**Por quê.** 'Você consegue chamar a atenção muito facilmente com a ordem que as palavras estão em tela'; o zoom com texto dinâmico é o modelo preferido do editor do V05.

**Como aplicar.**
- Use os timestamps por palavra da transcrição para cravar a entrada.
- Punch-in com ease-out-expo de 200–300 ms e depois um 'creep' lento de +1–2%.

**Como checar.** Na timeline, cada palavra-chave começa a entrar até 2 frames antes de ser dita.

**Exemplo OpenMind.** Na fala '…responde em 3 segundos', o '3 SEGUNDOS' bate junto com o zoom.

**Erro comum da IA.** Legenda atrasada 0,5 s ou texto entrando todo de uma vez.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V05](../14-estilo-mestre/dossies/V05-modelos-de-edicao-texto-dinamico.md) (00:02–00:25): Texto dinâmico e 'zoom com o texto dinâmico' (o preferido).
  
**Ligações:** [02-texto-cinetico-e-legendas](../03-motion-system/02-texto-cinetico-e-legendas.md)

#### RV-24 · Alterne modelos de edição

**Regra.** Em vídeo falado acima de 20 s, use pelo menos 2 modelos de edição, e nenhum modelo dura mais que 8 s seguidos.

**Por quê.** A troca de modelo funciona como um mini-gancho dentro do vídeo.

**Como aplicar.**
- Modelos do V05: zoom com texto dinâmico, texto dinâmico, tela dividida, B-roll e 'embrulho' (nomes exatos: [VERIFICAR com o dossiê V05]).
- Planeje o modelo de cada trecho no beat sheet.

**Como checar.** A ficha lista o modelo de cada trecho; ≥ 2 modelos; nenhum trecho > 8 s.

**Exemplo OpenMind.** 0–5 s zoom + texto; 5–9 s tela dividida (cliente esperando × IA respondendo); 9–14 s B-roll de UI; 14–20 s texto dinâmico + CTA.

**Erro comum da IA.** Os 30 s inteiros no mesmo enquadramento com legenda.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V05](../14-estilo-mestre/dossies/V05-modelos-de-edicao-texto-dinamico.md) (00:00–00:25): Apresentação de modelos de edição com um meme de gato.
  
**Ligações:** [02-biblioteca-de-formatos](02-biblioteca-de-formatos.md)

#### RV-25 · Antes × depois (cru × finalizado)

**Regra.** Mostre primeiro o estado ruim (1–2 s) e depois a transformação, com um efeito de virada (wipe, flash, slider).

**Por quê.** 'Se vê assim ninguém dá nada, agora bote assim pra ver se não fica…' O contraste prova o valor sem explicação.

**Como aplicar.**
- Antes e depois no mesmo enquadramento.
- A virada acontece num beat da música ou numa palavra da fala.

**Como checar.** A diferença se vê no celular sem som e sem explicação.

**Exemplo OpenMind.** Caixa de entrada lotada e sem resposta → a mesma caixa organizada e respondida pela IA [PREENCHER: produto real].

**Erro comum da IA.** Mostrar só o 'depois', bonito mas sem referência.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V08](../14-estilo-mestre/dossies/V08-antes-depois-paleta-cobrar-10k.md) (00:00–00:16): 'Cru desse jeito fica peba' → finalizado → 'consegue cobrar uns 10 mil'.
  
**Ligações:** [02-biblioteca-de-formatos](02-biblioteca-de-formatos.md)

#### RV-26 · Todo conceito abstrato vira imagem concreta

**Regra.** Para cada conceito do roteiro, escolha um objeto, diagrama, UI ou adereço que o mostre. Nunca só texto sobre fundo.

**Por quê.** As referências explicam com coisas: o bastão amarelo e as caixas de rótulo ('70 MIL', '30 MIL') no V13, o seletor de cor real no V12, o diagrama de Venn dos 3 C no V14.

**Como aplicar.**
- Faça a tabela 'conceito → imagem' na ficha.
- Prefira o objeto físico ou a UI real ao ícone genérico.

**Como checar.** A tabela 'conceito → imagem' está completa e nenhum conceito ficou só em texto.

**Exemplo OpenMind.** 'Tempo de resposta' vira um cronômetro físico na mesa; 'lead frio' vira uma xícara de café esfriando (vapor some).

**Erro comum da IA.** Ícone de lâmpada para 'ideia' e cérebro brilhante para 'IA'.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V13](../14-estilo-mestre/dossies/V13-truque-preco-antecipado.md) (00:00–01:25): Bastão amarelo e caixas de rótulo com números. · 🎞️ [V12](../14-estilo-mestre/dossies/V12-regra-aurea-cores-30s.md) (00:07–00:46): Seletor de cor HSB na tela. · 🎞️ [V14](../14-estilo-mestre/dossies/V14-regra-dos-3c-colagem-marketing.md) (00:14–01:13): Venn dos 3 C em colagem branca.
  
**Ligações:** [02-universo-3d](../02-marca-visual/02-universo-3d.md), [09-biblioteca-de-elementos](../14-estilo-mestre/09-biblioteca-de-elementos.md)

#### RV-27 · Prova com caso concreto e número REAL ⛔ eliminatória

**Regra.** A prova é um caso concreto (quem, antes, o que fez, depois) com números reais e autorizados. Sem dado real, sem número: demonstre em vez de afirmar.

**Por quê.** O caso 'Fernando' do V13 (investiu ~70 mil, passou de 100 a 300 mil/mês) torna a tese crível. Número falso destrói a marca e pode violar a lei.

**Como aplicar.**
- Todo número na tela tem fonte na ficha.
- Caso de cliente só com autorização (LGPD).
- Sem caso real: demonstração ao vivo da ferramenta.

**Como checar.** Cada número da tela tem fonte registrada; nenhum caso sem autorização.

**Exemplo OpenMind.** [PREENCHER: caso real autorizado] ou uma demonstração gravada da ferramenta.

**Erro comum da IA.** A IA inventa '+347% de vendas' para 'ficar mais forte'.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V13](../14-estilo-mestre/dossies/V13-truque-preco-antecipado.md) (00:36–00:54): Caso Fernando: ~70 mil investidos; de 100 a 300 mil reais/mês.
  
**Ligações:** [01-norte-e-metas](../00-comando/01-norte-e-metas.md)

#### RV-28 · Time box visível quando a promessa é rapidez

**Regra.** Se o gancho promete 'em X segundos', mostre um contador ou barra correndo e termine antes do tempo prometido.

**Por quê.** O contador transforma a promessa em tensão visível e segura até o fim.

**Como aplicar.**
- Contador discreto num canto dentro da zona segura.
- Duração real ≤ prometida.

**Como checar.** Duração real ≤ tempo prometido; o contador está visível o tempo todo.

**Exemplo OpenMind.** 'Configuro uma resposta automática em 30 segundos' + cronômetro real [PREENCHER: se for verdade].

**Erro comum da IA.** Prometer 30 s e o vídeo durar 55.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V12](../14-estilo-mestre/dossies/V12-regra-aurea-cores-30s.md) (00:00–00:50): 'Regrinha… em 30 segundos' com contagem regressiva.
  
**Ligações:** [02-biblioteca-de-formatos](02-biblioteca-de-formatos.md)

#### RV-29 · Storytelling: ruptura → jornada → aprendizado → mudança

**Regra.** Vídeos de história abrem com uma confissão ou ruptura real, mostram a jornada em imagens rápidas, entregam UM aprendizado e terminam com a mudança e o próximo passo.

**Por quê.** Vulnerabilidade real + transformação criam conexão e expectativa ('esta página está diferente agora').

**Como aplicar.**
- Abertura: 'Vamos tentar de novo.' / 'Eu sumi por um ano.' (só se for verdade).
- Jornada: 3–5 imagens em menos de 1 s cada, com tipografia editorial e texturas.
- Aprendizado em uma frase; mudança e CTA.

**Como checar.** Há um antes e um depois claros, e nada da história é inventado.

**Exemplo OpenMind.** [PREENCHER: história real do fundador ou do time da OpenMind]

**Erro comum da IA.** A IA cria uma 'jornada do herói' fictícia e genérica.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V07](../14-estilo-mestre/dossies/V07-reapresentacao-storytelling-editado.md) (00:00–00:39): 'Vamos tentar de novo… desapareci por mais de um ano… fiquei sem profundidade… esta página está diferente agora… Comente intro.'
  
**Ligações:** [02-biblioteca-de-formatos](02-biblioteca-de-formatos.md)

#### RV-30 · Gancho → história → oferta

**Regra.** Em vídeo de venda, a ordem é: algo que chama a atenção, uma história que conecta e só então a oferta. Em vídeos acima de 15 s, a oferta não aparece antes de 60% da duração.

**Por quê.** 'Se você começar pela oferta, ninguém chega a ouvi-la.'

**Como aplicar.**
- Marque no roteiro o segundo da 1ª menção à oferta.
- Anúncio curto (≤ 15 s): dor → mecanismo → oferta, em 3 blocos.

**Como checar.** 1ª menção à oferta ≥ 60% da duração (exceto anúncios ≤ 15 s).

**Exemplo OpenMind.** Dor (cliente esperando) → história (o dono que vivia isso) → oferta OpenMind [PREENCHER].

**Erro comum da IA.** Abrir com 'Conheça a OpenMind, a solução de IA…'.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:15–00:25): Russell Brunson: gancho, história, oferta. · 🎞️ [V11](../14-estilo-mestre/dossies/V11-anuncio-motion-atendimento-ia-mundos-de-cor.md) (00:00–00:36): Anúncio: dor (0–7 s) → contraste (7–14 s) → mecanismo (14–30 s) → CTA (30–36 s).
  
**Ligações:** [01-funil-reel-para-venda](../10-vendas/01-funil-reel-para-venda.md)

#### RV-31 · Legenda sempre (o vídeo se entende sem som) ⛔ eliminatória

**Regra.** Toda fala vira legenda queimada no vídeo: 1 linha, curta, com uma palavra destacada, fora do rosto e das zonas da interface.

**Por quê.** Grande parte do público assiste sem som; estudos do Facebook relatam +12% de tempo de visualização com legendas.

**Como aplicar.**
- 1 linha, até ~5 palavras por vez, palavra a palavra.
- Estilo da legenda definido pelo template (cor, peso, sombra).

**Como checar.** Assistir mudo: dá para entender tudo?

**Exemplo OpenMind.** Legenda branca, Inter Tight 700, palavra-chave na cor de acento da paleta do vídeo.

**Erro comum da IA.** Legenda em bloco de 3 linhas cobrindo o rosto.

**Força:** 🟨 Mercado · **Fontes:** 🌐 <https://vimeo.com/blog/post/video-caption-benefits>: Facebook: +12% de tempo de visualização com legendas. · 🌐 <https://kapwing.com/resources/subtitle-statistics>: 85% dos vídeos do Facebook assistidos sem som (dado antigo).
  
**Ligações:** [02-texto-cinetico-e-legendas](../03-motion-system/02-texto-cinetico-e-legendas.md)

#### RV-32 · Feche em loop

**Regra.** O último frame emenda no primeiro: mesma composição, cor ou movimento contínuo, e a frase final completa a primeira.

**Por quê.** As views contam repetições. Uma emenda invisível faz a pessoa ver duas vezes sem perceber.

**Como aplicar.**
- Planeje o fim olhando para o frame 0.
- Evite fade para preto no fim.

**Como checar.** Assistir 3× seguidas: a emenda não tem 'salto' de cor, posição ou som.

**Exemplo OpenMind.** Termina com o cliente mandando mensagem; o vídeo recomeça na notificação dessa mensagem.

**Erro comum da IA.** Fade para preto de 1 s e logo parada por 2 s.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://creators.facebook.com/blog/introducing-views-to-simplify-content>: Plays viraram Views; repetições contam.
  
**Ligações:** [03-transicoes](../03-motion-system/03-transicoes.md)

### E3 · Beleza e acabamento

*Quando:* Style frames (Gate 2) e animação.

#### RV-40 · Base que combina + uma cor inesperada

**Regra.** Duas cores que combinam fazem a base (≈ 60% + 30%). Uma terceira cor, de contraste forte e inesperada, faz o acento (≈ 10%) e marca só o que importa.

**Por quê.** 'Rosa com bege fica bom… agora se tu joga um azul… todo mundo vai parar pra ver.' O acento inesperado para o polegar; o óbvio ('azul com branco') é 'normal demais'.

**Como aplicar.**
- Escolha a paleta na Biblioteca de Paletas ou gere pelo método do V12.
- O acento vai na palavra-chave, no objeto herói ou no CTA, nunca no fundo inteiro.

**Como checar.** O acento ocupa ≤ 10–15% do quadro e marca a palavra ou o objeto principal.

**Exemplo OpenMind.** Base areia + grafite, acento azul-elétrico da logo, só na palavra 'AGORA'.

**Erro comum da IA.** Azul e roxo neon em tudo (a 'cara de IA') ou cinco acentos competindo.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V02](../14-estilo-mestre/dossies/V02-paletas-hex-talking-head.md) (00:00–00:20): Rosa + bege + azul; verde + bege + vermelho; azul + branco (normal demais) + verde.
  
**Ligações:** [10-sistema-de-cores](../14-estilo-mestre/10-sistema-de-cores.md)

#### RV-41 · Paleta pela matemática (método V12)

**Regra.** Na dúvida, gere a paleta pela regra do V12: cor principal; destaque = matiz −137,5° com brilho 95; tom claro = saturação −61,8 com brilho 81%; tom escuro = brilho × 0,382.

**Por quê.** Proporções áureas (137,5° é o ângulo áureo; 61,8% e 38,2% vêm da razão áurea) dão harmonia previsível e repetível.

**Como aplicar.**
- `python3 motion/ferramentas/cores/paleta.py --base "#HEX"`
- Confira o contraste do texto antes de usar.

**Como checar.** Texto sobre fundo com contraste ≥ 4,5:1 (≥ 3:1 em títulos grandes).

**Exemplo OpenMind.** Base = azul da logo #3178E6 → o script devolve destaque, claro e escuro.

**Erro comum da IA.** Escolher cores 'no olho' e acabar sempre na mesma paleta.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V12](../14-estilo-mestre/dossies/V12-regra-aurea-cores-30s.md) (00:07–00:46): Principal; 'subtrai 137,5 do matiz', 'brilho em 95'; 'reduz a saturação em 61,8', 'brilho em 81%'; 'brilho × 0,382' (70 → ~27%).
  
**Ligações:** [10-sistema-de-cores](../14-estilo-mestre/10-sistema-de-cores.md)

#### RV-42 · Acabamento de quem cobra caro ⛔ eliminatória

**Regra.** O mesmo conteúdo vale muito mais com hierarquia (um elemento dominante), alinhamento, respiro, luz, sombra e textura. Todo vídeo passa no Padrão 'nada simples'.

**Por quê.** 'Cru desse jeito fica peba… desse jeito aí tu consegue cobrar uns 10 mil.' O craft vira curtida e confiança.

**Como aplicar.**
- Um elemento dominante por quadro.
- Profundidade em pelo menos 3 camadas (fundo, meio, frente).
- Textura ou grão sutil.

**Como checar.** Scorecard ≥ 85 e Padrão 'nada simples' aprovado.

**Exemplo OpenMind.** Ver Bonito × Feio no Estilo Mestre.

**Erro comum da IA.** Texto branco centralizado num gradiente liso.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V08](../14-estilo-mestre/dossies/V08-antes-depois-paleta-cobrar-10k.md) (00:03–00:15): Cru × finalizado; 'cobrar uns 10 mil'.
  
**Ligações:** [01-scorecard](../08-qualidade/01-scorecard.md), [08-padrao-nada-simples](../14-estilo-mestre/08-padrao-nada-simples.md), [13-bonito-x-feio](../14-estilo-mestre/13-bonito-x-feio.md)

#### RV-43 · Cada vídeo com cara própria, dentro da caixinha OpenMind ⛔ eliminatória

**Regra.** Cada vídeo sorteia template, paleta, tipografia, mundo de fundo, objeto herói e família de transição diferentes dos últimos. Só as constantes de marca se repetem.

**Por quê.** O gargalo nº 1 do Instagram antigo do dono: os vídeos pareciam todos iguais (mesmas cores, símbolos e componentes).

**Como aplicar.**
- Rodar a roleta criativa antes do roteiro.
- Registrar a combinação no registro de variação.

**Como checar.** O motor anti-repetição não aponta conflito com os últimos 6 posts.

**Exemplo OpenMind.** Post 1: T07 Lousa Viva em papel e grafite; post 2: T05 Estúdio Noturno em preto e lima; post 3: T04 Paleta na Mesa em areia e azul.

**Erro comum da IA.** Fundo azul-escuro com Orbe em todo vídeo.

**Força:** 🟪 Hipótese [VALIDAR] · **Fontes:** 🗣️ Dono da OpenMind: Mensagens do dono em 2026-12-19: 'o gargalo principal é todos os vídeos não ficarem iguais'.
  
**Ligações:** [11-motor-anti-repeticao](../14-estilo-mestre/11-motor-anti-repeticao.md), [README](../14-estilo-mestre/templates/README.md)

#### RV-44 · Zero cara de IA ⛔ eliminatória

**Regra.** Nenhum dos sinais de 'feito por IA' do checklist anti-IA. Mão humana visível: imperfeição intencional, textura, tipografia com personalidade, fala natural, foto e UI reais.

**Por quê.** Com cara de IA, o cliente perde a confiança na hora. Além disso, IA fotorrealista sem rótulo perde as recomendações.

**Como aplicar.**
- Passar o checklist de Anti-cara-de-IA no Gate 2 e no Gate 3.

**Como checar.** Checklist anti-IA 100% aprovado.

**Exemplo OpenMind.** Rabisco feito à mão sobre o print real da UI, em vez de holograma azul genérico.

**Erro comum da IA.** Cérebro brilhante, robô, partículas azuis e texto 'Desbloqueie o poder da IA'.

**Força:** 🟪 Hipótese [VALIDAR] · **Fontes:** 🗣️ Dono da OpenMind: 'Não ter aquela cara forte de IA… ser o mais humano possível.'
  
**Ligações:** [12-anti-cara-de-ia](../14-estilo-mestre/12-anti-cara-de-ia.md)

#### RV-45 · Qualidade técnica que a plataforma exige ⛔ eliminatória

**Regra.** Master 2160×3840, entrega 1080×1920, 30 fps, com áudio, sem bordas, sem borrão, sem baixa resolução.

**Por quê.** O Instagram recomenda menos Reels mudos, borrados, em baixa resolução ou com bordas, logos e marcas d'água.

**Como aplicar.**
- Seguir as Specs de render.
- Conferir com ffprobe e ver crops em resolução cheia.

**Como checar.** ffprobe confere resolução, fps e áudio; revisão visual de 4 crops.

**Exemplo OpenMind.** Ver Specs Instagram & Render.

**Erro comum da IA.** Exportar em 720p ou com barra preta.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://help.instagram.com/313829416281232> · 🌐 <https://creators.instagram.com/blog/instagram-recommendations-eligibility-tips-creators>
  
**Ligações:** [02-specs-instagram-e-render](../07-producao/02-specs-instagram-e-render.md)

### E4 · Envio, salvamento e seguir

*Quando:* Roteiro e revisão final.

#### RV-50 · Utilidade que se aplica hoje

**Regra.** Todo vídeo educativo entrega pelo menos uma ação que a pessoa faz hoje: uma regra, um número, uma frase pronta ou um checklist.

**Por quê.** Utilidade imediata gera salvamento e envio ('manda pro time').

**Como aplicar.**
- Escreva no brief: 'Depois de ver, a pessoa vai ___'.
- Mostre a ação na tela, não só na fala.

**Como checar.** O brief tem a ação do espectador preenchida e ela aparece na tela.

**Exemplo OpenMind.** 'Copie esta mensagem de boas-vindas automática' + a mensagem na tela.

**Erro comum da IA.** Conteúdo motivacional vago, sem ação.

**Força:** 🟨 Mercado · **Fontes:** 🎞️ [V12](../14-estilo-mestre/dossies/V12-regra-aurea-cores-30s.md): Regra aplicável na hora (paleta em 30 s). · 🎞️ [V13](../14-estilo-mestre/dossies/V13-truque-preco-antecipado.md): Duas regras aplicáveis na próxima venda.
  
**Ligações:** [01-pilares-e-mix](01-pilares-e-mix.md)

#### RV-51 · Framework com nome

**Regra.** Dê um nome curto e memorável ao método ensinado e mostre esse nome na tela e na fala.

**Por quê.** Nome é fácil de repetir e repassar ('regra dos 3 C', 'viés de ancoragem').

**Como aplicar.**
- Nome de 2–4 palavras.
- O nome vira o título-âncora ou a capa.

**Como checar.** O nome aparece na fala e na tela.

**Exemplo OpenMind.** 'Regra dos 10 segundos' para tempo de resposta [VALIDAR].

**Erro comum da IA.** Explicar um método sem nome que ninguém consegue citar depois.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V14](../14-estilo-mestre/dossies/V14-regra-dos-3c-colagem-marketing.md) (00:08–00:16): 'Regra dos 3C'. · 🎞️ [V13](../14-estilo-mestre/dossies/V13-truque-preco-antecipado.md) (01:10–01:14): 'Isso é psicologia, especificamente viés de ancoragem.'
  
**Ligações:** [01-template-de-roteiro](../05-roteiro-e-copy/01-template-de-roteiro.md)

#### RV-52 · Autoridade emprestada, sem usar a marca alheia ⛔ eliminatória

**Regra.** Cite ideias públicas de nomes conhecidos (MrBeast, Brunson, Miller, Sinek; Apple, Nike, Coca-Cola) com atribuição correta. Nunca use logo, foto, voz ou trecho deles na arte.

**Por quê.** Nomes conhecidos emprestam credibilidade e curiosidade ('4 ideias dos EUA'). Usar a marca alheia é risco jurídico e de originalidade.

**Como aplicar.**
- Tipografia e ilustração próprias para representar o nome.
- Frase citada fiel à ideia pública.

**Como checar.** Nenhuma marca, logo ou foto de terceiro na arte.

**Exemplo OpenMind.** 'O que o maior youtuber do mundo ensina sobre atendimento' com cartões tipográficos próprios.

**Erro comum da IA.** Colar a foto e o logo da empresa citada.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:00–00:52): 4 nomes, cada um com uma ideia. · 🎞️ [V14](../14-estilo-mestre/dossies/V14-regra-dos-3c-colagem-marketing.md) (00:24–01:02): Apple, Nike e Coca-Cola como exemplos.
  
**Ligações:** [01-norte-e-metas](../00-comando/01-norte-e-metas.md)

#### RV-53 · Séries com 'Parte 2' e retorno

**Regra.** Formatos em série mostram o número do episódio na tela. Só prometa 'parte 2' quando ela já estiver roteirizada.

**Por quê.** A série cria hábito e motivo para seguir.

**Como aplicar.**
- Selo 'PARTE 2' no gancho.
- Parte 1 linkada na legenda.

**Como checar.** A série está registrada no calendário com todas as partes.

**Exemplo OpenMind.** 'IA no atendimento: erro nº 2' (série de 5).

**Erro comum da IA.** Prometer parte 2 e nunca publicar.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:02–00:03): 'Parte 2'. · 🎞️ [V07](../14-estilo-mestre/dossies/V07-reapresentacao-storytelling-editado.md) (00:01–00:06): 'A última vez que me apresentei aqui…'
  
**Ligações:** [01-calendario-editorial](../09-distribuicao/01-calendario-editorial.md)

#### RV-54 · Identificação: 'isso é você'

**Regra.** Descreva a cena do problema com detalhes que o público reconhece na própria rotina.

**Por quê.** Identificação gera envio ('olha a gente aqui') e comentário.

**Como aplicar.**
- 3 detalhes concretos da rotina do público (hora, ferramenta, frase que ele ouve).
- Validar com 2 pessoas do público.

**Como checar.** 2 pessoas do público reconhecem a situação sem explicação.

**Exemplo OpenMind.** 'São 22h, você ainda está respondendo cliente no WhatsApp pessoal…'

**Erro comum da IA.** Dor genérica ('dificuldades no atendimento').

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V09](../14-estilo-mestre/dossies/V09-bastidores-anuncio-dentista-ia-whatsapp.md) (00:00–00:11) · 🎞️ [V10](../14-estilo-mestre/dossies/V10-bastidores-anuncio-agencia-trafego-local.md) (00:00–00:12)
  
**Ligações:** [02-avatar-e-publico](../01-fundacao/02-avatar-e-publico.md)

### E5 · CTA e conversão

*Quando:* Último beat do roteiro e legenda.

#### RV-60 · Um CTA, no fim, com próximo passo concreto ⛔ eliminatória

**Regra.** Exatamente um CTA, no último beat, falado e escrito: verbo de ação + o que a pessoa ganha.

**Por quê.** 'Toda campanha termina numa ação.' Dois CTAs dividem a atenção e nenhum acontece.

**Como aplicar.**
- Verbo + benefício: 'Fale com a gente no WhatsApp e [benefício]'.
- Botão ou selo visual do CTA na tela.

**Como checar.** Contagem de CTAs = 1.

**Exemplo OpenMind.** 'Chama no WhatsApp e veja a IA respondendo em tempo real.' [PREENCHER: canal e oferta reais]

**Erro comum da IA.** 'Curta, comente, compartilhe, salve e siga!'

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V14](../14-estilo-mestre/dossies/V14-regra-dos-3c-colagem-marketing.md) (00:52–01:09): 3º C: conversão; 'toda campanha termina numa ação'. · 🎞️ [V11](../14-estilo-mestre/dossies/V11-anuncio-motion-atendimento-ia-mundos-de-cor.md) (00:30–00:36): 'Clique em Saiba Mais e coloque a IA pra vender por você.' · 🎞️ [V09](../14-estilo-mestre/dossies/V09-bastidores-anuncio-dentista-ia-whatsapp.md) (00:29–00:31): 'Fale agora com a gente no WhatsApp.'
  
**Ligações:** [02-ctas-dm-e-atribuicao](../10-vendas/02-ctas-dm-e-atribuicao.md)

#### RV-61 · Palavra-chave nos comentários só em vídeo de conversão

**Regra.** O CTA 'Comente PALAVRA e eu te mando…' é usado só em vídeos do pilar de conversão, com entrega real por DM. Em vídeos de alcance, prefira CTA de seguir ou de enviar.

**Por quê.** Funcionou nas referências (V07, V16). Mas o próprio Instagram disse que pedir uma palavra, número ou emoji pode reduzir o alcance, e há relatos mistos sobre automação.

**Como aplicar.**
- Frase natural: 'Comenta GUIA que eu te mando o passo a passo'.
- A automação de DM está pronta ANTES de publicar.

**Como checar.** O vídeo é do pilar de conversão e a entrega por DM foi testada.

**Exemplo OpenMind.** 'Comenta IA que eu te mando o checklist de atendimento' [PREENCHER: material real].

**Erro comum da IA.** Usar 'comente X' em todo vídeo e derrubar o alcance.

**Força:** 🟦 Plataforma · **Fontes:** 🎞️ [V07](../14-estilo-mestre/dossies/V07-reapresentacao-storytelling-editado.md) (00:37–00:39): 'Comente intro e eu te enviarei…' · 🎞️ [V16](../14-estilo-mestre/dossies/V16-4-ideias-eua-cartoes-ui.md) (00:50–00:52): 'Comente a palavra ideia e eu te mando…' · 🌐 <https://www.socialmediatoday.com/news/instagram-says-using-certain-ctas-can-impact-post-reach/717732/>: Pedir uma palavra pode reduzir o alcance. · 🌐 <https://www.socialmediatoday.com/news/instagram-clarifies-advice-on-single-word-ctas-and-longer-reels/718151/>: Esclarecimento posterior [VERIFICAR o texto]. · 🌐 <https://fastcompany.com/91646353/how-comment-commandeered-your-instagram-feed>
  
**Ligações:** [02-ctas-dm-e-atribuicao](../10-vendas/02-ctas-dm-e-atribuicao.md)

#### RV-62 · CTA de seguir disfarçado de dica

**Regra.** Quando o objetivo é seguidor, transforme o 'siga' num benefício imediato, com humor.

**Por quê.** 'Tem uma coisa que você pode fazer nos próximos 2 segundos para criar ganchos melhores, e é seguir…' O CTA vira a última dica.

**Como aplicar.**
- 'A dica nº 4 é…' + seguir.
- O botão 'Seguir' aparece animado.

**Como checar.** O CTA de seguir tem um benefício explícito.

**Exemplo OpenMind.** 'Quer a parte 2 antes de todo mundo? Ela sai amanhã aqui.'

**Erro comum da IA.** 'Me siga para mais conteúdos' seco.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V15](../14-estilo-mestre/dossies/V15-camadas-de-gancho-contador-views.md) (00:13–00:20) · 🎞️ [V01](../14-estilo-mestre/dossies/V01-10-ganchos-talking-head.md) (00:19): 'ME SEGUIR' no fim da lista.
  
**Ligações:** [02-ctas-dm-e-atribuicao](../10-vendas/02-ctas-dm-e-atribuicao.md)

#### RV-63 · Ancoragem honesta de preço ⛔ eliminatória

**Regra.** Em vídeos de oferta, o primeiro número aparece cedo e de forma despretensiosa, como uma âncora REAL (custo da alternativa, caso real). O preço real vem depois. Nunca invente um preço 'de' falso.

**Por quê.** O cérebro se apoia na primeira informação (viés de ancoragem). Sem âncora, o cliente compara com o concorrente. Âncora falsa é enganação e fere o Código de Defesa do Consumidor.

**Como aplicar.**
- Âncora real: 'contratar 2 atendentes custa [PREENCHER: valor real] por mês'.
- Preço real depois do valor demonstrado.

**Como checar.** A âncora tem fonte na ficha e nenhum preço é inventado.

**Exemplo OpenMind.** [PREENCHER: âncora real e preço real]

**Erro comum da IA.** A IA inventa 'de R$ 997 por R$ 97'.

**Força:** 🟩 Referência viral · **Fontes:** 🎞️ [V13](../14-estilo-mestre/dossies/V13-truque-preco-antecipado.md) (00:28–01:25): Regra 1: o preço surge como comentário despretensioso. Regra 2: o 1º valor é 2–3× maior. Viés de ancoragem.
  
**Ligações:** [01-funil-reel-para-venda](../10-vendas/01-funil-reel-para-venda.md)

#### RV-64 · 'Link na bio' pode

**Regra.** Quando o destino é site, agenda ou WhatsApp, 'link na bio' é um CTA válido.

**Por quê.** Mosseri desmentiu que dizer 'link na bio' reduza o alcance.

**Como aplicar.**
- Link da bio atualizado ANTES de publicar.

**Como checar.** O link da bio leva ao destino do CTA.

**Exemplo OpenMind.** 'O diagnóstico gratuito está no link da bio.' [PREENCHER: oferta real]

**Erro comum da IA.** Evitar o link por medo de perder alcance.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://petapixel.com/2025/07/25/link-in-bio-rumor-not-true-says-instagram-chief/>
  
**Ligações:** [02-ctas-dm-e-atribuicao](../10-vendas/02-ctas-dm-e-atribuicao.md)

### E6 · Publicação

*Quando:* Exportação, capa, legenda e postagem.

#### RV-70 · Duração: ~40 s em média, nunca acima de 3 min ⛔ eliminatória

**Regra.** Padrão ÓRBITA: ~40 s em média (decisão do dono, D-026). O tempo serve para apresentar a OpenMind e mostrar ao empresário o resultado (D-027), nunca para encher. Nunca passe de 3 min, porque acima disso o vídeo não é recomendado.

**Por quê.** O dono definiu a média de ~40 s: cabem a dor, a virada, o resultado e a OpenMind. Reels de até 3 min são elegíveis a recomendação (jan/2025). Mosseri diz que não há duração ideal. Um estudo de terceiros (2026) viu mais alcance em 90 s–3 min: teste antes de mudar o padrão.

**Como aplicar.**
- Mire ~40 s; a faixa de trabalho é 30–50 s [VALIDAR].
- Cada trecho entrega algo novo (dor, virada, resultado, OpenMind, CTA). Corte tudo que não serve à tese.
- Teste 60–90 s via Trial Reels antes de adotar.

**Como checar.** Duração ≤ 180 s (eliminatória). A média dos vídeos publicados no mês fica perto de 40 s.

**Exemplo OpenMind.** Reel de apresentação para o empresário: ~40 s (dor que não escala → e se um agente cuidasse de tudo? → resultado → OpenMind → CTA). História do fundador: 45–75 s.

**Erro comum da IA.** Encher linguiça para 'aumentar o tempo assistido', ou cortar a OpenMind e o resultado para caber em 15 s.

**Força:** 🟦 Plataforma · **Fontes:** 🗣️ Dono da OpenMind: D-026 (2026-12-20): 'os vídeos devem ser de em média 40 segundos'. · 🌐 <https://www.socialmediatoday.com/news/instagram-reels-tips-3-minutes-unfiltered-nyc/741722/> · 🌐 <https://buffer.com/resources/instagram-reels-length>: 2,7 mi de Reels (jan–ago/2026): 90 s–3 min com mais alcance.
  
**Ligações:** [05-algoritmo-instagram](05-algoritmo-instagram.md)

#### RV-71 · No máximo 5 hashtags ⛔ eliminatória

**Regra.** De 3 a 5 hashtags específicas do tema, somando a legenda e os comentários.

**Por quê.** Desde dez/2025 o Instagram limita a 5 por post ou Reel, e hashtag não é o motor do alcance.

**Como aplicar.**
- Hashtags de tema e nicho, nada de genéricas (#viral, #fyp).

**Como checar.** Contagem ≤ 5.

**Exemplo OpenMind.** #atendimentoaocliente #inteligenciaartificial #whatsappbusiness (exemplo; validar com a pesquisa de SEO).

**Erro comum da IA.** 30 hashtags genéricas.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://www.businesstoday.in/technology/news/story/no-more-hashtag-stuffing-instagram-limits-hashtag-usage-to-just-5-per-reel-and-post-507444-2025-12-19> · 🌐 <https://www.socialmediatoday.com/news/instagrams-implementing-new-limits-on-hashtag-use/808309/>
  
**Ligações:** [02-legenda-seo-e-hashtags](../05-roteiro-e-copy/02-legenda-seo-e-hashtags.md)

#### RV-72 · Palavra-chave em 3 lugares

**Regra.** A palavra-chave do tema aparece na fala, no texto da tela e na primeira linha da legenda.

**Por quê.** A busca do Instagram e o Google (desde 10/07/2025 para contas profissionais públicas) leem a legenda e o texto do post.

**Como aplicar.**
- Escolha 1 palavra-chave principal por vídeo, com base no que o público digita.

**Como checar.** A palavra-chave está nos 3 lugares.

**Exemplo OpenMind.** 'atendimento automático no WhatsApp' na fala, na tela e na 1ª linha da legenda.

**Erro comum da IA.** Legenda poética sem nenhuma palavra buscável.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://metricool.com/instagram-indexing-on-google/> · 🌐 <https://buffer.com/library/instagram-search/>
  
**Ligações:** [02-legenda-seo-e-hashtags](../05-roteiro-e-copy/02-legenda-seo-e-hashtags.md)

#### RV-73 · Capa legível no recorte 3:4 ⛔ eliminatória

**Regra.** O título da capa fica no miolo 3:4 do quadro (1080×1440 central) e se lê em tamanho de grade.

**Por quê.** A grade do perfil mostra os Reels em 3:4 desde 2025.

**Como aplicar.**
- Exporte a capa e recorte em 3:4 para conferir.
- A capa segue a paleta do vídeo e varia no grid (ver o motor anti-repetição).

**Como checar.** O recorte 3:4, reduzido para 360 px de largura, continua legível.

**Exemplo OpenMind.** Capa com 2–4 palavras grandes + objeto herói.

**Erro comum da IA.** Título no topo do quadro 9:16, cortado na grade.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://www.kapwing.com/resources/instagrams-new-grid-layout-size-and-dimensions-2025/>
  
**Ligações:** [02-specs-instagram-e-render](../07-producao/02-specs-instagram-e-render.md)

#### RV-74 · Zonas seguras ⛔ eliminatória

**Regra.** Nada essencial no topo (~250–270 px), na base (~420 px; anúncio pago: ~670 px) nem na faixa direita (~140 px) de 1080×1920.

**Por quê.** A interface do Instagram (nome, legenda, áudio, botões) cobre essas áreas.

**Como aplicar.**
- Overlay de zonas seguras ligado em todo style frame.
- Legendas acima da faixa da base.

**Como checar.** O style frame com overlay não tem texto essencial nas zonas.

**Exemplo OpenMind.** Ver Specs.

**Erro comum da IA.** CTA escrito embaixo, coberto pela legenda do post.

**Força:** 🟨 Mercado · **Fontes:** 🌐 <https://www.hopperhq.com/blog/instagram-reel-size/>: Topo 14% (~270 px), base 35% (~670 px). · 🌐 <https://www.lilachbullock.com/ideal-size-instagram-reels-avoid-cropping/>: Base de 340 px sem texto.
  
**Ligações:** [02-specs-instagram-e-render](../07-producao/02-specs-instagram-e-render.md)

#### RV-75 · Sem marca d'água, bordas ou logos de outros apps ⛔ eliminatória

**Regra.** Publique o master limpo exportado pela ÓRBITA. Nada de marca d'água de outros editores ou apps.

**Por quê.** O Instagram recomenda menos o que tem marca d'água ou logo de outro app.

**Como aplicar.**
- Não exporte por apps que carimbam marca d'água.

**Como checar.** Revisão visual dos 4 cantos em 5 frames.

**Erro comum da IA.** Repostar o vídeo baixado de outra rede.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://help.instagram.com/313829416281232>
  
**Ligações:** [05-algoritmo-instagram](05-algoritmo-instagram.md)

#### RV-76 · IA fotorrealista exige rótulo ⛔ eliminatória

**Regra.** Prefira motion gráfico e estilizado. Se usar imagem, vídeo ou voz fotorrealista gerados por IA, ative o rótulo de IA.

**Por quê.** A Meta exige o rótulo para fotorrealismo e áudio realista, e o estilo cartoon fica isento. Desde dez/2026 o post realista sem rótulo perde as recomendações.

**Como aplicar.**
- Ficha: origem de cada asset (próprio, licenciado, gerado por IA).
- Voz clonada ou sintética realista = rótulo.

**Como checar.** Asset de IA realista ⇒ rótulo ativado.

**Exemplo OpenMind.** Objetos 3D estilizados em código: sem rótulo. Ator gerado por IA: com rótulo.

**Erro comum da IA.** Usar avatar de IA realista sem avisar.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://www.meta.com/help/artificial-intelligence/1783222608822690/> · 🌐 <https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/>
  
**Ligações:** [12-anti-cara-de-ia](../14-estilo-mestre/12-anti-cara-de-ia.md)

#### RV-77 · Constância sem sumir

**Regra.** Siga a cadência do calendário e evite pausas longas. Não é preciso postar todo dia.

**Por quê.** Mosseri: não precisa postar diariamente, mas uma pausa longa pode reduzir um pouco o alcance.

**Como aplicar.**
- Banco de 2 semanas de vídeos prontos.

**Como checar.** Nenhum intervalo maior que o definido no calendário.

**Exemplo OpenMind.** Ver Calendário Editorial.

**Erro comum da IA.** Postar 10 vídeos numa semana e sumir por um mês.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://planoly.com/blog/debunking-common-instagram-myths>
  
**Ligações:** [01-calendario-editorial](../09-distribuicao/01-calendario-editorial.md)

#### RV-78 · Editar depois não prejudica

**Regra.** Erro na legenda, local ou marcação se corrige editando. Não apague o post para repostar.

**Por quê.** Mosseri: editar depois de publicar não prejudica o alcance.

**Como aplicar.**
- Corrigir em até 1 h.

**Como checar.** —

**Erro comum da IA.** Apagar e repostar, perdendo o histórico.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://planoly.com/blog/debunking-common-instagram-myths>
  
**Ligações:** [02-playbook-de-publicacao](../09-distribuicao/02-playbook-de-publicacao.md)

#### RV-79 · Sempre com som ⛔ eliminatória

**Regra.** Todo vídeo tem áudio: voz, trilha licenciada ou trilha própria, mais a assinatura sonora da OpenMind no fim.

**Por quê.** O Instagram recomenda menos Reels mudos. A música dá ritmo aos cortes (V03 e V04 são só música e funcionam).

**Como aplicar.**
- Cortes no beat da trilha.
- Níveis de mixagem e loudness conforme o OM-04.

**Como checar.** ffprobe mostra uma faixa de áudio; escuta de conferência.

**Exemplo OpenMind.** Ver OM-04 · Sound Design.

**Erro comum da IA.** Exportar sem a faixa de áudio.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://help.instagram.com/313829416281232>
  
**Ligações:** [OM-04-sound-design](../06-fabrica-de-prompts/openmind/OM-04-sound-design.md)

### E7 · Medição e iteração

*Quando:* 24 h, 72 h e 7 dias depois de publicar.

#### RV-80 · Skip rate comparado com a sua média

**Regra.** Anote o skip rate de cada Reel e compare com a média dos últimos 10. Não existe benchmark oficial.

**Por quê.** O Instagram não publica um skip rate 'bom'; o termômetro é a sua própria tendência.

**Como aplicar.**
- Registrar em KPIs 24 h e 7 dias depois.

**Como checar.** Registro preenchido.

**Erro comum da IA.** Comparar com números de anúncios de outras marcas.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://metricool.com/instagram-reel-analytics/> · 🌐 <https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/>
  
**Ligações:** [01-kpis-e-metas](../11-laboratorio/01-kpis-e-metas.md)

#### RV-81 · Gráfico de retenção: ache o segundo da queda

**Regra.** Para cada Reel, anote o segundo da maior queda, o que acontecia no vídeo naquele instante e o padrão a evitar no próximo.

**Por quê.** A queda mostra exatamente qual cena, fala ou transição fez a pessoa sair.

**Como aplicar.**
- Post-mortem em 72 h.

**Como checar.** Post-mortem registrado com o segundo e a causa provável.

**Erro comum da IA.** Olhar só as views.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/>
  
**Ligações:** [02-post-mortem](../11-laboratorio/02-post-mortem.md)

#### RV-82 · Envios e curtidas por alcance, vídeo a vídeo

**Regra.** Meça envios ÷ alcance e curtidas ÷ alcance de cada vídeo e compare por template e por paleta.

**Por quê.** São dois dos três sinais de maior peso. Comparar por template mostra quais estilos funcionam e evita repetir só o que 'parece' funcionar.

**Como aplicar.**
- Coluna de template e paleta no registro de KPIs.

**Como checar.** Planilha atualizada por template.

**Erro comum da IA.** Repetir o template que fez sucesso até o perfil ficar igual de novo.

**Força:** 🟦 Plataforma · **Fontes:** 🌐 <https://buffer.com/resources//instagram-algorithms/>
  
**Ligações:** [01-kpis-e-metas](../11-laboratorio/01-kpis-e-metas.md), [11-motor-anti-repeticao](../14-estilo-mestre/11-motor-anti-repeticao.md)

#### RV-83 · Aprendizado vira regra

**Regra.** Todo aprendizado confirmado em 2+ vídeos vira uma regra nova neste livro (RV-9x) ou ajusta uma existente, com data e evidência.

**Por quê.** O livro é vivo: a conta ensina mais que qualquer referência.

**Como aplicar.**
- Adicionar a regra no JSON e rodar o gerador do livro.
- Registrar em Decisões & Changelog.

**Como checar.** A regra nova tem fonte 'dado' com o link do post-mortem.

**Erro comum da IA.** O aprendizado fica só na cabeça de quem viu.

**Força:** 🟪 Hipótese [VALIDAR] · **Fontes:** 🗣️ Dono da OpenMind: Processo ÓRBITA.
  
**Ligações:** [03-testes-e-hall-da-fama](../11-laboratorio/03-testes-e-hall-da-fama.md), [05-decisoes-e-changelog](../00-comando/05-decisoes-e-changelog.md)

## 5. Bloco compacto LEI VIRAL (para colar em prompts)

Os prompts [OM-06](../06-fabrica-de-prompts/openmind/OM-06-camada-estilo-mestre.md) e os [Templates](../14-estilo-mestre/templates/README.md) já trazem este bloco. Se colar à parte, cole inteiro.

```text
LEI VIRAL ÓRBITA (aplique todas; ⛔ = eliminatória; nunca invente dados: sem dado real, demonstre e marque [PREENCHER])
[E0 · IDEIA E TEMA]
⛔ RV-01 Uma tese por vídeo: Cada vídeo defende UMA tese que cabe numa frase de até 12 palavras. Cada cena serve a essa tese, e cada cena carrega uma ideia só.
RV-02 O cliente é o herói; a OpenMind é o guia: O protagonista do vídeo é o cliente e a vida dele depois do problema resolvido. A OpenMind aparece como o guia ou a ferramenta que leva até lá.
RV-03 Venda a ideia por trás do produto: Abra pela transformação, pela identidade ou pela história. Funcionalidade só entra como prova, nunca como abertura.
⛔ RV-04 Regra dos 3 C em todo vídeo: Todo vídeo tem Clareza (tese entendida em até 3 s), Conteúdo (valor ou história que prende) e Conversão (um próximo passo).
RV-05 Comece pelo porquê (pilar Manifesto): De tempos em tempos, o vídeo é sobre POR QUE a OpenMind existe, não sobre o que ela faz.
RV-06 Fale de pessoas, com um personagem concreto: Todo roteiro tem uma pessoa ou situação concreta do público (profissão, cidade, momento do dia), não uma abstração.
⛔ RV-07 Pense no ENVIO antes de escrever: Antes do roteiro, responda: quem manda este vídeo para quem, e por quê?
RV-08 Poucos temas, sempre os mesmos: Todo vídeo pertence a um dos pilares da conta. Nada de tema solto fora dos pilares.
⛔ RV-09 Originalidade de verdade: Só conteúdo próprio. Referência entra como TÉCNICA, nunca como recorte. Nada de repost, marca d'água ou trecho de vídeo alheio.
[E1 · GANCHO (0–3 S)]
⛔ RV-10 Comece pelo mais impactante, nunca por 'oi, eu sou…': A primeira frase e o primeiro frame entregam o mais forte do vídeo: tese, consequência, número ou imagem. Zero saudação, zero apresentação, zero logo no começo.
⛔ RV-11 Entendido em 3 s, aterrissado em 1 s: A palavra-chave do gancho está legível até 0,6 s. A fala do gancho termina em até 3 s, ou seja, no máximo ~12 palavras.
RV-12 Empilhe camadas no gancho (método V15): Construa o gancho em camadas: (1) tema ou pergunta, (2) superlativo, (3) resultado ou negação, (4) número, (5) prova, (6) urgência. O gancho final usa pelo menos 3 camadas e cabe em 3 s.
RV-13 As 10 aberturas que sempre funcionam (V01): Use uma das 10 aberturas do V01 como primeira frase e complete com o tema em até 3 s. A mesma abertura não pode repetir em 2 vídeos seguidos.
RV-14 Gancho condicional espelhado (V13): 'Se você fizer A → resultado ruim. Se fizer B → resultado bom.' As duas condições em até 10 s; a explicação vem logo depois.
RV-15 Dor concreta + consequência imediata + nicho nomeado: Pergunta sobre um erro cotidiano e específico do público (tempo, canal, situação) + a consequência concreta, em até 6 s. Quando possível, nomeie o nicho.
⛔ RV-16 Número + promessa + recorte de tempo: Quando o vídeo é lista ou aula, o título traz número + promessa e, se couber, um recorte de tempo ('em 30 segundos'). O número prometido é entregue inteiro.
⛔ RV-17 Gancho visual: nunca um quadro vazio: No frame 0, uma palavra ou número grande, o objeto herói ou o rosto com gesto. Tudo fora das zonas da interface do Instagram.
RV-18 Título-âncora fixo enquanto o corpo muda: Em listas e aulas, um título curto fica fixo no alto (dentro da zona segura) o vídeo todo, enquanto o item atual muda embaixo.
RV-19 Teste ganchos com Trial Reels: Para ideias importantes, publique 2–3 versões com ganchos diferentes como Trial Reels e promova a vencedora. Compare trial com trial.
[E2 · RETENÇÃO (O CORPO)]
⛔ RV-20 Anuncie a estrutura e pague a promessa: Diga quantas partes o vídeo tem ('duas regras importantíssimas', 'em primeiro lugar…'), numere na tela e entregue na ordem. Promessa feita é promessa paga.
⛔ RV-21 Ritmo: um evento visual novo a cada 1–3 s: Sempre há algo mudando: corte, zoom, palavra, elemento entrando, troca de cor. Em vídeo falado, no máximo 2–3 s sem novidade visual; em motion puro, no máximo 1,5 s. Nenhum trecho totalmente parado acima de 0,6 s, salvo demonstração com fala.
RV-22 Fala densa, sem respiro morto: Na fala de dica, ritmo de 3,5–4,5 palavras por segundo, cortando silêncios acima de 0,3–0,4 s. Mantenha as respirações curtas naturais.
RV-23 Texto dinâmico na ordem da fala, com zoom: A palavra-chave entra na tela no frame em que é dita (±2 frames) e, no mesmo instante, a câmera dá um punch-in de 6–12%.
RV-24 Alterne modelos de edição: Em vídeo falado acima de 20 s, use pelo menos 2 modelos de edição, e nenhum modelo dura mais que 8 s seguidos.
RV-25 Antes × depois (cru × finalizado): Mostre primeiro o estado ruim (1–2 s) e depois a transformação, com um efeito de virada (wipe, flash, slider).
RV-26 Todo conceito abstrato vira imagem concreta: Para cada conceito do roteiro, escolha um objeto, diagrama, UI ou adereço que o mostre. Nunca só texto sobre fundo.
⛔ RV-27 Prova com caso concreto e número REAL: A prova é um caso concreto (quem, antes, o que fez, depois) com números reais e autorizados. Sem dado real, sem número: demonstre em vez de afirmar.
RV-28 Time box visível quando a promessa é rapidez: Se o gancho promete 'em X segundos', mostre um contador ou barra correndo e termine antes do tempo prometido.
RV-29 Storytelling: ruptura → jornada → aprendizado → mudança: Vídeos de história abrem com uma confissão ou ruptura real, mostram a jornada em imagens rápidas, entregam UM aprendizado e terminam com a mudança e o próximo passo.
RV-30 Gancho → história → oferta: Em vídeo de venda, a ordem é: algo que chama a atenção, uma história que conecta e só então a oferta. Em vídeos acima de 15 s, a oferta não aparece antes de 60% da duração.
⛔ RV-31 Legenda sempre (o vídeo se entende sem som): Toda fala vira legenda queimada no vídeo: 1 linha, curta, com uma palavra destacada, fora do rosto e das zonas da interface.
RV-32 Feche em loop: O último frame emenda no primeiro: mesma composição, cor ou movimento contínuo, e a frase final completa a primeira.
[E3 · BELEZA E ACABAMENTO]
RV-40 Base que combina + uma cor inesperada: Duas cores que combinam fazem a base (≈ 60% + 30%). Uma terceira cor, de contraste forte e inesperada, faz o acento (≈ 10%) e marca só o que importa.
RV-41 Paleta pela matemática (método V12): Na dúvida, gere a paleta pela regra do V12: cor principal; destaque = matiz −137,5° com brilho 95; tom claro = saturação −61,8 com brilho 81%; tom escuro = brilho × 0,382.
⛔ RV-42 Acabamento de quem cobra caro: O mesmo conteúdo vale muito mais com hierarquia (um elemento dominante), alinhamento, respiro, luz, sombra e textura. Todo vídeo passa no Padrão 'nada simples'.
⛔ RV-43 Cada vídeo com cara própria, dentro da caixinha OpenMind: Cada vídeo sorteia template, paleta, tipografia, mundo de fundo, objeto herói e família de transição diferentes dos últimos. Só as constantes de marca se repetem.
⛔ RV-44 Zero cara de IA: Nenhum dos sinais de 'feito por IA' do checklist anti-IA. Mão humana visível: imperfeição intencional, textura, tipografia com personalidade, fala natural, foto e UI reais.
⛔ RV-45 Qualidade técnica que a plataforma exige: Master 2160×3840, entrega 1080×1920, 30 fps, com áudio, sem bordas, sem borrão, sem baixa resolução.
[E4 · ENVIO, SALVAMENTO E SEGUIR]
RV-50 Utilidade que se aplica hoje: Todo vídeo educativo entrega pelo menos uma ação que a pessoa faz hoje: uma regra, um número, uma frase pronta ou um checklist.
RV-51 Framework com nome: Dê um nome curto e memorável ao método ensinado e mostre esse nome na tela e na fala.
⛔ RV-52 Autoridade emprestada, sem usar a marca alheia: Cite ideias públicas de nomes conhecidos (MrBeast, Brunson, Miller, Sinek; Apple, Nike, Coca-Cola) com atribuição correta. Nunca use logo, foto, voz ou trecho deles na arte.
RV-53 Séries com 'Parte 2' e retorno: Formatos em série mostram o número do episódio na tela. Só prometa 'parte 2' quando ela já estiver roteirizada.
RV-54 Identificação: 'isso é você': Descreva a cena do problema com detalhes que o público reconhece na própria rotina.
[E5 · CTA E CONVERSÃO]
⛔ RV-60 Um CTA, no fim, com próximo passo concreto: Exatamente um CTA, no último beat, falado e escrito: verbo de ação + o que a pessoa ganha.
RV-61 Palavra-chave nos comentários só em vídeo de conversão: O CTA 'Comente PALAVRA e eu te mando…' é usado só em vídeos do pilar de conversão, com entrega real por DM. Em vídeos de alcance, prefira CTA de seguir ou de enviar.
RV-62 CTA de seguir disfarçado de dica: Quando o objetivo é seguidor, transforme o 'siga' num benefício imediato, com humor.
⛔ RV-63 Ancoragem honesta de preço: Em vídeos de oferta, o primeiro número aparece cedo e de forma despretensiosa, como uma âncora REAL (custo da alternativa, caso real). O preço real vem depois. Nunca invente um preço 'de' falso.
RV-64 'Link na bio' pode: Quando o destino é site, agenda ou WhatsApp, 'link na bio' é um CTA válido.
[E6 · PUBLICAÇÃO]
⛔ RV-70 Duração: ~40 s em média, nunca acima de 3 min: Padrão ÓRBITA: ~40 s em média (decisão do dono, D-026). O tempo serve para apresentar a OpenMind e mostrar ao empresário o resultado (D-027), nunca para encher. Nunca passe de 3 min, porque acima disso o vídeo não é recomendado.
⛔ RV-71 No máximo 5 hashtags: De 3 a 5 hashtags específicas do tema, somando a legenda e os comentários.
RV-72 Palavra-chave em 3 lugares: A palavra-chave do tema aparece na fala, no texto da tela e na primeira linha da legenda.
⛔ RV-73 Capa legível no recorte 3:4: O título da capa fica no miolo 3:4 do quadro (1080×1440 central) e se lê em tamanho de grade.
⛔ RV-74 Zonas seguras: Nada essencial no topo (~250–270 px), na base (~420 px; anúncio pago: ~670 px) nem na faixa direita (~140 px) de 1080×1920.
⛔ RV-75 Sem marca d'água, bordas ou logos de outros apps: Publique o master limpo exportado pela ÓRBITA. Nada de marca d'água de outros editores ou apps.
⛔ RV-76 IA fotorrealista exige rótulo: Prefira motion gráfico e estilizado. Se usar imagem, vídeo ou voz fotorrealista gerados por IA, ative o rótulo de IA.
RV-77 Constância sem sumir: Siga a cadência do calendário e evite pausas longas. Não é preciso postar todo dia.
RV-78 Editar depois não prejudica: Erro na legenda, local ou marcação se corrige editando. Não apague o post para repostar.
⛔ RV-79 Sempre com som: Todo vídeo tem áudio: voz, trilha licenciada ou trilha própria, mais a assinatura sonora da OpenMind no fim.
[E7 · MEDIÇÃO E ITERAÇÃO]
RV-80 Skip rate comparado com a sua média: Anote o skip rate de cada Reel e compare com a média dos últimos 10. Não existe benchmark oficial.
RV-81 Gráfico de retenção: ache o segundo da queda: Para cada Reel, anote o segundo da maior queda, o que acontecia no vídeo naquele instante e o padrão a evitar no próximo.
RV-82 Envios e curtidas por alcance, vídeo a vídeo: Meça envios ÷ alcance e curtidas ÷ alcance de cada vídeo e compare por template e por paleta.
RV-83 Aprendizado vira regra: Todo aprendizado confirmado em 2+ vídeos vira uma regra nova neste livro (RV-9x) ou ajusta uma existente, com data e evidência.
```

## 6. Fontes (acesso em 2026-12-19)

- <https://buffer.com/resources//instagram-algorithms/>
- <https://t3n.de/news/instagram-chef-mosseri-warum-viele-reels-views-kein-zeichen-fuer-erfolg-sind-1744320/>
- <https://about.instagram.com/blog/announcements/reels-algorithm-control>
- <https://creators.instagram.com/blog/rewarding-original-creators-on-instagram>
- <https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/>
- <https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/>
- <https://metricool.com/instagram-reel-analytics/>
- <https://www.hopperhq.com/blog/instagram-reel-size/>
- <https://creators.instagram.com/blog/instagram-trial-reels>
- <https://buffer.com/resources/instagram-trial-reels/>
- <https://vimeo.com/blog/post/video-caption-benefits>
- <https://kapwing.com/resources/subtitle-statistics>
- <https://creators.facebook.com/blog/introducing-views-to-simplify-content>
- <https://help.instagram.com/313829416281232>
- <https://creators.instagram.com/blog/instagram-recommendations-eligibility-tips-creators>
- <https://www.socialmediatoday.com/news/instagram-says-using-certain-ctas-can-impact-post-reach/717732/>
- <https://www.socialmediatoday.com/news/instagram-clarifies-advice-on-single-word-ctas-and-longer-reels/718151/>
- <https://fastcompany.com/91646353/how-comment-commandeered-your-instagram-feed>
- <https://petapixel.com/2025/07/25/link-in-bio-rumor-not-true-says-instagram-chief/>
- <https://www.socialmediatoday.com/news/instagram-reels-tips-3-minutes-unfiltered-nyc/741722/>
- <https://buffer.com/resources/instagram-reels-length>
- <https://www.businesstoday.in/technology/news/story/no-more-hashtag-stuffing-instagram-limits-hashtag-usage-to-just-5-per-reel-and-post-507444-2025-12-19>
- <https://www.socialmediatoday.com/news/instagrams-implementing-new-limits-on-hashtag-use/808309/>
- <https://metricool.com/instagram-indexing-on-google/>
- <https://buffer.com/library/instagram-search/>
- <https://www.kapwing.com/resources/instagrams-new-grid-layout-size-and-dimensions-2025/>
- <https://www.lilachbullock.com/ideal-size-instagram-reels-avoid-cropping/>
- <https://www.meta.com/help/artificial-intelligence/1783222608822690/>
- <https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/>
- <https://planoly.com/blog/debunking-common-instagram-myths>
- <https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/>
- Vídeos de referência: [Registro de Fontes · FONTE-004](../12-referencias/00-registro-de-fontes.md) e [Dossiês](../14-estilo-mestre/README.md).

---
### ✅ Critério de pronto
- [ ] Toda regra tem fonte, como aplicar e como checar
- [ ] O bloco LEI VIRAL está atualizado no OM-06 e nos templates (rode o gerador depois de mudar o JSON)
- [ ] Revisão mensal das regras 🟦 Plataforma feita em [Algoritmo do Instagram](05-algoritmo-instagram.md)
- [ ] Regras 🟪 Hipótese validadas ou descartadas com dados de 30 dias
