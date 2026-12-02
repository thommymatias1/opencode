# Produtos

Cinco produtos de software para o mercado da Huíla, cada um com **demo navegável** e **ficha comercial**.

Abre **`index.html`** no navegador. Funciona offline, sem instalação, sem servidor.

---

## Como abrir

**Opção A — versão autónoma (recomendada).** Abre `dist/index.html`. Cada demo é um único
ficheiro `.html` com tudo dentro: funciona em qualquer navegador, sem pasta de assets, e pode
ser enviado por email ou WhatsApp a um cliente.

**Opção B — versão de trabalho.** Abre `index.html` na raiz desta pasta (usa `assets/`).

1. Escolhe um produto → **Abrir demo**.
2. Na demo: **F11** para ecrã inteiro; botão **Modo apresentação** esconde o menu.
3. Botão **Ficha do produto** → preços e âmbito, pronto a imprimir.

> Se um navegador restrito bloquear o CSS/JS da Opção B, usa a pasta `dist/`.
> Não precisa de internet, nem de servidor, nem de instalação.

---

## Mapa

```
produtos/
├── index.html                  ← começa aqui (página inicial)
├── catalogo.md                 ← especificação comercial dos 5 produtos
├── README.md                   ← este ficheiro
├── build_standalone.py         ← gera a pasta dist/ (ficheiros únicos)
│
├── dist/                       ← VERSÃO A ENVIAR AO CLIENTE
│   ├── index.html              ← página inicial autónoma
│   ├── conformidade-2027.html
│   ├── yobatrace.html
│   ├── vasilhame-rotas.html
│   ├── pms-hotel.html
│   └── pos-retalho.html
│
├── assets/
│   ├── app.css                 ← sistema de design partilhado
│   └── app.js                  ← helpers (formatação, modais, exportação)
│
├── 01-conformidade/index.html  ← facturação certificada + AGT
├── 02-yobatrace/index.html     ← rastreabilidade de lote de semente
├── 03-vasilhame/index.html     ← garrafas retornáveis + rotas
├── 04-hotel/index.html         ← PMS: reservas, ocupação, canais
└── 05-pos/index.html           ← caixa, stock e fiado
```

Depois de alterar qualquer demo, corre `python build_standalone.py` para regenerar `dist/`.

---

## O que cada demo faz

| Produto | Ecrãs | O momento que vende |
|---|---|---|
| **Conformidade 2027** | Resumo · Facturas · Nova factura · Conformidade | Emitir uma factura em 20 segundos e vê-la passar a *Comunicada* |
| **YobaTrace** | Resumo · Lotes · Rastreio · Novo lote | Escrever `YB-26-0141` e ver a cadeia completa em milissegundos |
| **Vasilhame & Rotas** | Resumo · Clientes · Rota · Devolução | O número vermelho: *dinheiro em risco* |
| **PMS Hotel** | Resumo · Calendário · Reservas · Nova reserva | O cartão de *comissões do mês* a vermelho |
| **POS Retalho** | Resumo · Caixa · Stock · Fiado | Vender em 15 segundos e ver o *fiado vencido* a vermelho |

---

## O que é real e o que é fictício

| Real | Fictício |
|---|---|
| Os fluxos de trabalho (são os do cliente) | Os nomes das empresas e dos hóspedes |
| As regras de negócio (IVA, comissões, FEFO, germinação mínima) | Os valores e as datas |
| O cálculo dos indicadores | Os números apresentados |
| Os preços e o âmbito (catálogo) | — |

Os dados ficam guardados no `localStorage` do navegador. **Reiniciar demonstração** repõe tudo.
Nada é enviado para nenhum servidor — podes mostrar isto num portátil sem internet, num armazém.

---

## Antes de mostrar a um cliente

1. **Adapta o nome.** Abre o `index.html` do produto e troca o nome da empresa no cabeçalho, se for uma demo dedicada. Para demos genéricas, deixa como está.
2. **Escolhe um número.** Cada demo tem um número vermelho. É por aí que começa a conversa, não pelo menu.
3. **Não mostres tudo.** Três minutos, três ecrãs. O resto fica para a segunda reunião.
4. **Fecha com uma pergunta, não com uma funcionalidade.** "Quanto lhe custa isto por mês?"

---

## Limitações honestas

- **Não é um produto acabado.** É uma demonstração de fluxo e de valor. Não tem base de dados, autenticação, multiusuário nem integração real com a AGT.
- **Não emite facturas reais.** A comunicação à AGT é simulada. O produto real usa software certificado.
- **Não substitui um piloto.** Serve para vender o piloto, não para o entregar.
- **Os preços do catálogo são de referência.** Calibra-os com o valor em risco do cliente.

Se um cliente perguntar "isto já funciona?", a resposta honesta é:

> "Isto é o fluxo que lhe proponho, a funcionar com dados de exemplo. O que construímos para si é a mesma coisa, ligada aos seus dados reais, em X semanas."

---

## Como acrescentar um produto

1. Copia uma pasta existente (`03-vasilhame` é a mais simples).
2. Muda as cores no bloco `:root` do `<style>`.
3. Muda o `SEED` (dados iniciais) e os `data-view` do menu.
4. Acrescenta um cartão no `index.html` da raiz.
5. Acrescenta uma entrada no `catalogo.md`.

---

## Relação com os outros documentos

| Documento | Liga a |
|---|---|
| `../01-folha-prospeccao-huila.xlsx` | **Quem** contactar |
| `../02-pacote-conformidade-2027.md` | **Como** vender o produto 1 |
| `../03-jardins-da-yoba-plano.md` | **Como** vender o produto 2 |
| `../04-rotina-de-prospeccao.md` | **Quando** e com que ritmo |
| `catalogo.md` | **O que** é cada produto |
| `index.html` | **Ver** cada produto |
| `../entrega-comercial/00-COMECE-AQUI.md` | **Quanto custa** e **como se entrega** |
| `../05-sessao-aapcil/deck.html` | **Como** apresentar a linha numa sala |
