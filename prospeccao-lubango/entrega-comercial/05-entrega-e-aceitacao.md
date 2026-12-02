# Entrega e aceitação

**O documento que evita a discussão no fim.**

Um projecto não falha na venda. Falha na entrega, quando o cliente diz "não era isto" e tu não tens nada escrito que diga o contrário. Este ficheiro é esse "nada escrito" — escrito.

---

## A regra dos três documentos

Nenhuma entrega começa sem estes três papéis assinados ou confirmados por email:

| Documento | Quem assina | Quando |
|---|---|---|
| **Proposta** (Anexo I do contrato) | Cliente | Antes de começar |
| **Lista de dados a migrar** (Anexo III) | Cliente | Antes da configuração |
| **Critérios de aceitação** (Anexo II) | Ambos | Antes dos testes |

Se o cliente não assina a lista de dados, o prazo não começa. Isto não é burocracia — é a única forma de não seres responsabilizado por ficheiros que nunca recebeste.

---

## 1. Arranque (dia 0)

**Reunião de arranque — 60 minutos, no cliente.**

| Quem | O quê |
|---|---|
| Tu | Confirmar âmbito, calendário, critérios de aceitação |
| Dono / gerente | Nomear **um** responsável interno com autoridade para decidir |
| Responsável interno | Dar acessos, marcar as 4 horas de formação por pessoa |
| Contabilista (se existir) | Confirmar séries, impostos e o que espera do dossiê |

**Saída obrigatória da reunião:**

- [ ] Responsável interno nomeado, com telefone directo
- [ ] Calendário com datas de migração, formação e arranque
- [ ] Lista de dados a migrar, com formato e quem exporta
- [ ] Critérios de aceitação lidos em voz alta e aceites

**Frase para usar:** *"Se estas quatro coisas não estiverem fechadas hoje, o prazo conta a partir do dia em que estiverem. Prefiro dizê-lo agora do que justificá-lo depois."*

---

## 2. Checklist de implementação

### Antes de tocar no sistema

- [ ] Contrato assinado, primeira prestação recebida
- [ ] Proposta anexada ao processo
- [ ] Ficheiros de dados recebidos e guardados com data no nome
- [ ] Cópia dos dados originais intacta (nunca trabalhar sobre o único original)
- [ ] Acessos ao sistema antigo, se houver
- [ ] Lista de utilizadores, funções e permissões

### Configuração

- [ ] Empresa, NIF, endereço, logótipo
- [ ] Séries documentais e numeração
- [ ] Impostos e retenções conforme o contabilista
- [ ] Utilizadores criados com o mínimo de permissões necessárias
- [ ] Numeração de artigos, armazéns e unidades
- [ ] Dados de teste carregados e apagados (nunca ficam em produção)

### Migração

| Passo | Verificação |
|---|---|
| 1. Importar para ambiente de teste | Contagem de linhas importadas = contagem do ficheiro |
| 2. Comparar totais | Somatório de saldos e de stock bate com o original |
| 3. Listar divergências | Cada diferença tem explicação escrita |
| 4. Cliente valida | Email de "ok" guardado no processo |
| 5. Importar para produção | Só depois do passo 4 |

**Regra:** uma divergência sem explicação é um erro, não uma curiosidade. Não avanças para produção com divergências abertas.

### Formação

- [ ] Duas sessões de 2h, com dados reais do cliente (não dados de demo)
- [ ] Cada pessoa executa a tarefa com as próprias mãos, não vê o formador a fazer
- [ ] Manual de uma página por processo, entregue impresso
- [ ] Lista de presenças assinada

### Arranque assistido

- [ ] Dois dias de presença (local ou remota, combinado)
- [ ] Primeiro documento real emitido pelo cliente
- [ ] Primeiro fecho de dia / dia de stock feito pelo cliente
- [ ] Registo dos erros e dúvidas das primeiras 48h

---

## 3. Critérios de aceitação

Objectivos, testáveis, com número. Copiar para o Anexo II e adaptar.

### Conformidade 2027

- [ ] O cliente emite **3 documentos** (factura, recibo, nota de crédito) sem ajuda
- [ ] Os documentos aparecem na lista com estado correcto
- [ ] O ficheiro de exportação abre no programa do contabilista
- [ ] O contabilista confirma, por escrito, que recebeu o que precisa

### YobaTrace

- [ ] **20 lotes** reais registados com as 7 etapas
- [ ] Um lote bloqueado não pode avançar sem aprovação
- [ ] Uma pesquisa por código mostra a origem completa
- [ ] O responsável de qualidade confirma que o laudo sai correcto

### Vasilhame & Rotas

- [ ] Saldo de vasilhame de **5 clientes** bate com a contagem física
- [ ] Uma rota completa fecha com devoluções registadas
- [ ] O relatório de Kz em risco é compreendido pelo dono sem explicação

### PMS Hotel

- [ ] **10 reservas** criadas por 2 recepcionistas diferentes
- [ ] Uma tentativa de overbooking é bloqueada
- [ ] Check-in, check-out e folio de 3 hóspedes reais
- [ ] O fecho de caixa do dia bate

### POS Retalho

- [ ] **20 vendas** reais, com dinheiro, Multicaixa e fiado
- [ ] O stock baixa correctamente em todas
- [ ] Um cliente com fiado recebe e o saldo actualiza
- [ ] O fecho de caixa do dia bate com a gaveta

**Regra comum:** todos os testes são feitos **pelo cliente**, com o formador ao lado a olhar. Se tu é que carregas nos botões, não é aceitação — é demonstração.

---

## 4. Acta de aceitação (texto para assinar)

> **Acta de aceitação**
>
> Cliente: `[empresa]`, NIF `[ ]`
> Projecto: `[produto]`, conforme Proposta nº `[ ]`
> Data dos testes: `[ ]` a `[ ]`
>
> Os critérios de aceitação do Anexo II foram verificados com dados reais do Cliente, na presença de `[nome]`, responsável interno.
>
> Resultado: **aceite** / **aceite com reservas** / **não aceite**
>
> Reservas ou não conformidades:
> `[ ]`
>
> Prazo para correcção acordado: `[ ]`
>
> Declaro que a formação foi realizada e que a equipa indicada executa as tarefas do dia-a-dia sem apoio do Prestador.
>
> Lubango, `[ ]` de `[ ]` de `[ ]`
>
> O Cliente: _______________________ (`[nome]`)
> O Prestador: _______________________ (`[nome]`)

Sem esta acta, o prazo de garantia de 30 dias não começa — e o cliente pode alegar indefinidamente que "ainda não está pronto". A acta protege os dois lados.

---

## 5. Primeiros 30 dias

| Quando | O que fazes | O que o cliente recebe |
|---|---|---|
| Dia 1–3 | Telefonema diário de 10 min | Alguém do outro lado |
| Dia 7 | Visita de 2h, olhar os números reais | Relatório de 1 página |
| Dia 15 | Formação de reforço onde houve mais erros | Sessão de 1h |
| Dia 30 | Reunião de balanço | Proposta de acompanhamento mensal (S7) |

**O dia 7 é o mais importante.** É quando se percebe se a equipa usa o sistema ou voltou ao caderno. Quem não usa ao dia 7 não usa ao dia 30, e cancela ao mês 4.

**Pergunta do dia 7:** *"Mostre-me o último documento que emitiu."* Se demorar mais de 30 segundos a encontrar, a formação falhou — e a culpa é tua.

---

## 6. Fim de contrato

- [ ] Aviso de 30 dias registado
- [ ] Última factura emitida e paga
- [ ] Dados exportados em formato standard e entregues
- [ ] Acessos do prestador revogados
- [ ] Confirmação escrita de entrega dos dados
- [ ] Autorização (ou não) para usar o cliente como referência

**Nunca apagues dados do cliente antes de teres confirmação escrita de que ele os recebeu.** Uma semana de atraso no fecho é melhor do que um litígio de um ano.

---

## 7. Os cinco erros que estragam entregas

| Erro | O que acontece | Como evitar |
|---|---|---|
| Migrar sem cópia do original | Perde-se o único ficheiro | Duplicar sempre antes de importar |
| Formar a pessoa errada | O dono aprende, quem usa não | Formar quem executa, não quem paga |
| Aceitar "vamos ver depois" | O prazo arrasta-se meses | Acta ou email; sem aceitação, não há mensalidade |
| Alargar o âmbito "só esta vez" | O projecto nunca fecha | Adenda escrita ou nova proposta |
| Desaparecer após a instalação | Cliente sente-se abandonado, cancela | Visita ao dia 7, sem excepção |

---

## Uma frase para fechar

> "A entrega não termina quando o sistema funciona. Termina quando o cliente o usa sem ti — e assina que o usa."
