# 🔤 Fontes do motor

> **Módulo:** Ferramentas · Motor · **Status:** 🔵 Base pronta
> **Para que serve:** Guardar no repositório as famílias do [sistema tipográfico](../../../14-estilo-mestre/03-tipografia-e-texto.md) que não vêm instaladas no ambiente, para que todo render (motor e HTML) use a fonte certa, sempre igual.
> **Depende de:** [Tipografia e Texto](../../../14-estilo-mestre/03-tipografia-e-texto.md) · **Alimenta:** [`lib.js`](../lib.js) (registro automático) · prompts HTML (`@font-face`)
> **Dono(a):** ÓRBITA · **Última revisão:** 2026-12-20

---

## 1. O que tem aqui

| Pasta | Família | Pesos (arquivos `woff2`, subconjunto latino: cobre todo o português) | Papel no sistema |
|---|---|---|---|
| `montserrat/` | Montserrat | 400 · 500 · 600 · 700 · 800 · 900 · 700 itálico · 800 itálico | M1 Gelo e M3 Brilho (gramática do V11/V09) |
| `inter-tight/` | Inter Tight | 300 · 400 · 600 · 700 · 800 | M2 Halo e M6 Palco; títulos da Brand Bible |
| `instrument-serif/` | Instrument Serif | 400 · 400 itálico | a palavra de virada (1 por frase) |
| `archivo-black/` | Archivo Black | 400 | M5 Tipográfico (1 palavra gigante por batida) |
| `bricolage-grotesque/` | Bricolage Grotesque | 400 · 700 · 800 | M4 Gradiente (frase de 2 pesos) |

Inter e Inter Display já estão instaladas no sistema (`/usr/share/fonts/opentype/inter`).

## 2. Origem e licença
- **Origem:** pacotes `@fontsource/*` do npm (Fontsource), versões montserrat 5.3.1, inter-tight 5.3.1, instrument-serif 5.3.1, archivo-black 5.3.1, bricolage-grotesque 5.3.2. Baixados com `npm pack --ignore-scripts` (sem rodar código) em 2026-12-20; só os arquivos `woff2` e a licença foram copiados.
- **Licença:** todas são **SIL Open Font License 1.1** (o texto de cada uma está em `LICENSE-OFL.txt` na pasta). A OFL permite usar em vídeos e peças comerciais, embutir e redistribuir junto com o projeto; não permite vender a fonte sozinha.

## 3. Como o motor usa
- O [`lib.js`](../lib.js) registra cada arquivo com um **apelido único** (`OM montserrat 800`, `OM montserrat 700i`). Motivo: a `@napi-rs/canvas` 1.2 não escolhe o peso quando várias variantes têm o mesmo nome (medido: Montserrat 400 e 800 saíam idênticas).
- Nas cenas, use **sempre** `L.font(tamanho, peso, 'Montserrat', italico)` ou o campo `fam` dos estilos de texto. `L.font` escolhe o arquivo do peso mais próximo. Escrever `ctx.font = '800 90px Montserrat'` à mão **não funciona** com essas famílias.
- Em HTML/CSS: `@font-face { font-family: 'Montserrat'; font-weight: 800; src: url('…/fontes/montserrat/montserrat-latin-800-normal.woff2') format('woff2'); }` (um bloco por peso).

## 4. Para adicionar uma família
1. `npm pack --ignore-scripts @fontsource/NOME` numa pasta vazia do scratchpad e `tar -xzf`.
2. Copie só `files/NOME-latin-PESO-ESTILO.woff2` dos pesos necessários e o `LICENSE` (como `LICENSE-OFL.txt`) para `fontes/NOME/`.
3. Confira a licença (só OFL ou Apache) e adicione o nome bonito em `NOMES` no `lib.js`.
4. Teste se cada peso renderiza diferente (a "tinta" do texto tem que crescer com o peso) e atualize a tabela acima.

---

### ✅ Critério de pronto
- [x] 5 famílias OFL com os pesos do sistema tipográfico.
- [x] Licença junto de cada família e origem registrada.
- [x] Registro automático por peso no motor, testado (cada peso renderiza diferente).
- [ ] Confirmar com a OpenMind se a marca tem fontes oficiais próprias (K22) `[PREENCHER: K22]`.
