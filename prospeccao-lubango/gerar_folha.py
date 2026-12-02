# -*- coding: utf-8 -*-
"""
Gera a folha de prospeccao da Huila (30 alvos) em .xlsx e .csv
Executar:  python gerar_folha.py
"""
import csv
import math
import os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

BASE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- dados
COLS = [
    "#", "Empresa", "Sector", "Localidade", "Prior.", "Sinal observado",
    "Dor provavel (Kz em risco)", "Oferta a propor", "Contacto publico",
    "Fonte / como confirmar", "Estado", "Proximo passo", "Data alvo", "Notas",
]

L = "via AAPCIL (geral@aapcil.ao / 929 605 252)"

ROWS = [
    # ---------------- AGRO / AGRO-INDUSTRIA
    [1, "Jardins da Yoba", "Agro-industria / sementes", "Chibia + Humpata (sede Lubango)", "A",
     "Fabrica de sementes inaugurada 08/08/2026 (35.000 t/ano); +400 colaboradores; 7 unidades em Huila, Cunene e Cuanza Sul; 15 M USD investidos em 10 anos; marca de consumo 'Yoba' e projecto 'Oku Kolisa' (casa do produtor)",
     "Rastreio de lote de semente; contratos com multiplicadores; registo de tratamento industrial (TIS); ensaque e pesagem; stock de semente tratada por lote; distribuicao para produtores; validade dos produtos da marca Yoba",
     "Sistema de producao de semente + rastreabilidade + distribuicao (3 fases)",
     "+244 936 041 050 / 936 041 080 | info@jardinsdayoba.co.ao",
     "GiraNoticias 08/08/2026; jardinsdayoba.co.ao; ANGOP (DG Joao Saraiva)",
     "Novo", "Reuniao de diagnostico 60 min com DG + responsavel de operacoes",
     "2026-12-09", "Ja compram software a Portugal (site feito pela TAW Software). Plano completo no ficheiro 03."],

    [2, "Agrikuvango", "Agro / cereais", "Cuvango", "B",
     "1.000 ha; previsao de 8-9 mil toneladas de milho na campanha 2026/2027",
     "Custo por hectare, stock de inputs, planeamento de colheita, escoamento",
     "Gestao agricola + custo por talhao",
     "a confirmar", "ANGOP (agricultura)", "Novo",
     "Obter contacto via AAPCIL ou Governo Provincial", "2026-12-12",
     "Volume alto, mas longe do centro. Visita combinada com Cuvango/Matala."],

    [3, "A Nossa Terra Agro Industrial, SA", "Agro-industria", "Huila", "B",
     "Associada da AAPCIL (lista publica de associados)",
     "Producao, stock, facturacao; controlo de custos industriais",
     "Producao + stock + facturacao integrada", L,
     "aapcil.ao (lista de associados)", "Novo",
     "Pedir apresentacao ao secretariado da AAPCIL", "2026-12-15",
     "Sector exacto a confirmar na primeira conversa."],

    [4, "Nutriboty - Comercio e Distribuicao, Lda", "Distribuicao / FMCG", "Huila", "B",
     "Associada da AAPCIL (lista publica de associados)",
     "Rotas, stock por cliente, credito a retalhistas, devolucoes",
     "Distribuicao: rotas + POS movel + conta-corrente", L,
     "aapcil.ao (lista de associados)", "Novo",
     "Pedir apresentacao a AAPCIL", "2026-12-15",
     "Distribuidores sao o melhor vertical para comecar: dor diaria e mensuravel."],

    [5, "Chicoil", "Agro-industrial (a confirmar)", "Huila", "C",
     "Associada da AAPCIL (lista publica de associados)",
     "a confirmar", "Diagnostico 30 min", L, "aapcil.ao", "Novo",
     "Qualificar antes de visitar", "2027-01-10", ""],

    [6, "Chela", "Agro / servicos (a confirmar)", "Huila", "C",
     "Associada da AAPCIL (lista publica de associados)",
     "a confirmar", "Diagnostico 30 min", L, "aapcil.ao", "Novo",
     "Qualificar antes de visitar", "2027-01-10", ""],

    # ---------------- INDUSTRIA
    [7, "Luberg (Grupo Silvestre Tulumba)", "Bebidas / industria", "Lubango", "A",
     "Marca de cerveja Luberg lancada na Expo-Huila a 21/08/2026; fabrica no Lubango",
     "Garrafas retornaveis perdidas por mes; rotas de distribuicao; forca de vendas; credito a grossistas; paragens de producao",
     "Gestao de vasilhame + rotas + vendas no terreno",
     "a confirmar (grupo)", "Jornal 24 Horas 21/08/2026", "Novo",
     "Identificar responsavel comercial da Luberg e abordar pelo vasilhame",
     "2026-12-10", "A dor mais facil de quantificar em Kz: cada garrafa perdida tem preco de compra conhecido."],

    [8, "Emadel", "Industria (a confirmar)", "Huila", "C",
     "Associada da AAPCIL", "a confirmar", "Diagnostico 30 min", L,
     "aapcil.ao", "Novo", "Qualificar", "2027-01-10", ""],

    [9, "Planasul", "Industria / servicos (a confirmar)", "Huila", "C",
     "Associada da AAPCIL; 20 anos de actividade", "a confirmar",
     "Diagnostico 30 min", L, "aapcil.ao", "Novo", "Qualificar", "2027-01-10", ""],

    # ---------------- HOTELARIA
    [10, "Hotel Chik Chik Lubango", "Hotelaria 4*", "Lubango", "A",
     "Hotel 4 estrelas na Av. 4 de Fevereiro; suites ate 890.000 Kz/noite; rede Chik Chik",
     "Overbooking entre canais; reservas por WhatsApp nunca registadas; POS de restaurante; fecho de caixa diario; eventos e salas",
     "PMS + channel manager + POS + eventos",
     "recepcao / site da rede", "hoteisangola.com; icrisco.com", "Novo",
     "Visita presencial em hora morta (15h-17h); pedir 20 min ao director",
     "2026-12-08", "Comecar por aqui: e o hotel com mais quartos e maior ticket medio da cidade."],

    [11, "Pululukwa Resort", "Resort / lodge", "Mapunda, Lubango", "A",
     "9,3/10 (31 comentarios); pacotes de fim de ano 101.000-525.000 Kz; resort com eventos",
     "Reservas directas vs OTA; comissao de canal; eventos; restaurante; ocupacao em epoca baixa",
     "PMS + reservas directas + POS", "recepcao", "hoteisangola.com", "Novo",
     "Visitar; propor analise de comissoes OTA pagas em 2026", "2026-12-08",
     "O argumento e numerico: quanto pagou de comissao a plataformas este ano?"],

    [12, "Hotel Serra da Chela", "Hotelaria 4*", "Lubango", "B",
     "Suite presidencial a 201.000 Kz; 4 estrelas; Av. Almirante Americo Tomas",
     "Reservas, facturacao a empresas, POS", "PMS + facturacao corporativa",
     "recepcao", "hoteisangola.com", "Novo", "Visita", "2026-12-09", ""],

    [13, "Kimbo do Soba", "Resort / turismo", "Complexo Sr. do Monte, Lubango", "B",
     "Bungalows e casas T2-T5 ate 450.000 Kz; casino no complexo",
     "Gestao de casas e bungalows, eventos, consumos de casino", "PMS + gestao de unidades",
     "recepcao", "hoteisangola.com", "Novo", "Visita", "2026-12-11", ""],

    [14, "Huila Park Residence", "Hotel / residencia", "Lubango", "B",
     "Quartos, suites e familiar; estadias de medio prazo", "Reservas, contratos de empresa, facturacao mensal",
     "PMS + contratos corporativos", "recepcao", "hoteisangola.com", "Novo",
     "Visita", "2026-12-11", ""],

    [15, "Hotel Yona Lubango", "Hotelaria", "Av. 4 de Fevereiro (Estrada do Aeroporto)", "C",
     "Hotel com suites ate 88.000 Kz", "Reservas e caixa", "PMS leve",
     "recepcao", "hoteisangola.com", "Novo", "Incluir na ronda de hoteis", "2026-12-12", ""],

    [16, "Vila Mara Flats", "Aparthotel", "Lubango", "C",
     "Flats T2 e T3; estadias longas", "Ocupacao longa, contratos, facturacao",
     "PMS + contratos", "recepcao", "hoteisangola.com", "Novo",
     "Incluir na ronda", "2026-12-12", ""],

    # ---------------- RETALHO / COMERCIO
    [17, "Waf Center, Lda", "Retalho / centro comercial (a confirmar)", "Lubango", "B",
     "Associada da AAPCIL", "Gestao de espaco, vendas por loja, parque, seguranca",
     "Gestao de centro comercial + vendas por inquilino", L, "aapcil.ao", "Novo",
     "Confirmar se e centro comercial; se for, e um cliente-ancora", "2026-12-15",
     "Um centro comercial traz 20 lojas atras."],

    [18, "Auto Pecas", "Retalho automovel", "Lubango", "C",
     "Associada da AAPCIL", "Stock de referencias, fiado, margem por artigo",
     "POS + stock + conta-corrente", L, "aapcil.ao", "Novo", "Qualificar", "2027-01-10", ""],

    [19, "Kero Lubango (loja)", "Retalho alimentar", "Av. 11 de Novembro, Lubango", "C",
     "Loja da rede Kero na cidade", "Nao e cliente: a decisao de software esta em Luanda",
     "NENHUMA - apenas intelligence", "nao abordar a loja", "mapcarta / africabz", "Adiado",
     "Usar apenas para observar preços e sortido", "", "Nao gastar tempo com gerencia local."],

    [20, "Maxi Lubango (loja)", "Retalho alimentar", "Lubango", "C",
     "Loja Maxi (Grupo Teixeira Duarte) na cidade", "Nao e cliente: decisao em Luanda",
     "NENHUMA - apenas intelligence", "nao abordar a loja", "cybo / africabizinfo", "Adiado",
     "Usar apenas para observar", "", "Idem."],

    # ---------------- TRANSPORTE / LOGISTICA
    [21, "Fragas", "Transporte de mercadorias", "Lubango", "B",
     "Operador de camioes listado em directorio de Lubango", "Custo por km, combustivel, manutencao, prova de entrega",
     "TMS + app de motorista + combustivel", "a confirmar", "paginasamarelas.cybo.com", "Novo",
     "Confirmar dimensao da frota antes de visitar", "2026-12-16", ""],

    [22, "Angoreal Transporte", "Transporte / logistica", "Lubango", "B",
     "Operador de transporte listado em Lubango", "Rotas, facturacao por viagem, manutencao",
     "TMS + facturacao por viagem", "a confirmar", "paginasamarelas.cybo.com", "Novo",
     "Confirmar frota", "2026-12-16", ""],

    [23, "SIALA - Comercio e Servicos, Lda", "Transporte / comercio", "Lubango", "C",
     "Listada em directorio local", "a confirmar", "Diagnostico", "a confirmar",
     "paginasamarelas.cybo.com", "Novo", "Qualificar", "2027-01-10", ""],

    [24, "Frajolu", "Combustiveis + carga pesada", "Angola (confirmar base)", "B",
     "Especialista em transporte de combustiveis e carga pesada; ligacoes a RDC, Zambia e Namibia",
     "Controlo de combustivel, custo por viagem, documentacao transfronteirica",
     "TMS + controlo de combustivel + documentos", "site frajolu.com", "frajolu.com", "Novo",
     "Confirmar se tem base na Huila; se nao, passar para lista nacional", "2027-01-08",
     "Corredor Lubango-Namibe e fronteira de Santa Clara e o argumento local."],

    # ---------------- SAUDE
    [25, "Clinica Boa Esperanca", "Saude", "Lubango", "B",
     "Clinica privada com site proprio alojado em dominio gratuito (workers.dev)",
     "Marcacoes por telefone, processos em papel, facturacao a seguradoras",
     "Gestao clinica + marcacoes + facturacao", "site da clinica", "pesquisa web", "Novo",
     "Visita; levar demonstracao de marcacoes por WhatsApp", "2026-12-17",
     "Dominio gratuito = pouca maturidade digital = procura baixa = ganhavel."],

    [26, "Centro Optico", "Saude / retalho optico", "Huila", "C",
     "Associada da AAPCIL", "Stock de lentes, receitas, obras", "POS + stock + fichas",
     L, "aapcil.ao", "Novo", "Qualificar", "2027-01-12", ""],

    # ---------------- EDUCACAO
    [27, "Complexo Escolar Privado 'Os Pupilos'", "Educacao", "Santo Antonio, Lubango", "B",
     "Escola privada com presenca digital activa", "Propinas, recibos, pautas, comunicacao com pais",
     "Gestao escolar + propinas + portal de pais", "site/redes", "schoolandcollegelistings", "Novo",
     "Visita a direcao; falar de cobranca de propinas em atraso", "2026-12-17",
     "Propinas em atraso e caixa, nao e pedagogia. E por ai que se entra."],

    [28, "Universidade Mandume ya Ndemufayo (UMN)", "Ensino superior", "Lubango", "C",
     "Universidade publica sediada no Lubango", "Nao e cliente prioritario; e fonte de talento",
     "Parceria de estagios e recrutamento junior", "secretaria", "pesquisa web", "Novo",
     "Contactar gabinete de carreiras em Janeiro", "2027-01-15",
     "Tambem tem gestao academica, mas ciclo de compra publico e lento."],

    # ---------------- CONSTRUCAO
    [29, "Omatapalo", "Construcao", "Huila / Benguela (associada AAPCIL)", "B",
     "Grupo de construcao com actuacao nacional e presenca na Huila; associado AAPCIL",
     "Autos de medicao, materiais, mao-de-obra, subcontratados, equipamento",
     "Gestao de obra + materiais + equipamento", L, "aapcil.ao", "Novo",
     "Pedir apresentacao a AAPCIL; entrar pelo director de obra da Huila", "2026-12-15",
     "Se a barragem de Jamba la Oma avancar, os subcontratados locais multiplicam-se."],

    [30, "BH Construcoes Lubango", "Construcao", "Lubango", "C",
     "Empresa de construcao local listada em directorio", "Materiais, autos, mao-de-obra",
     "Gestao de obra leve", "a confirmar", "africabizinfo", "Novo",
     "Qualificar", "2027-01-12", ""],
]

RESERVA = [
    ["Sistec", "TIC / sistemas", "Provavel empresa de tecnologia", "PARCEIRO ou concorrente. Nao vender: propor alianca de implementacao."],
    ["Emaxicom", "TIC / telecomunicacoes", "Associada AAPCIL", "PARCEIRO potencial (rede e infraestrutura). Reuniao de alianca."],
    ["Grupo Liberatos", "Grupo empresarial", "Associada AAPCIL", "Qualificar: grupo com varias empresas = varias oportunidades."],
    ["Marlin Angola, Lda", "Servicos (a confirmar)", "Associada AAPCIL", "Qualificar via AAPCIL."],
    ["Mediag, SA", "Media / comunicacao", "Associada AAPCIL", "Cliente possivel para facturacao e assinaturas; tambem canal de publicidade."],
    ["Intercal", "Comercio / servicos", "Associada AAPCIL", "Qualificar."],
    ["JAT", "Servicos (a confirmar)", "Associada AAPCIL", "Qualificar."],
    ["LubAfrica", "Servicos (a confirmar)", "Associada AAPCIL", "Qualificar."],
    ["AI Santos", "Servicos (a confirmar)", "Associada AAPCIL", "Qualificar."],
    ["Edson Yuan", "Comercio", "Associada AAPCIL", "Qualificar."],
    ["O Pirilampo", "Retalho / educacao", "Associada AAPCIL", "Qualificar."],
    ["A Procura dos Cinco Sentidos", "Restauracao / retalho", "Associada AAPCIL", "Bom alvo para POS de restaurante."],
    ["Hiper Proteccao", "Seguranca privada", "Associada AAPCIL", "Gestao de rondas, escalas e facturacao de contratos."],
    ["Hospedaria S&I Freitas", "Hotelaria", "Lubango, Sr. do Monte", "Alvo pequeno; bom para o primeiro caso de sucesso barato."],
    ["Mask Hotel", "Hotelaria", "Lubango", "Alvo pequeno; incluir na ronda."],
    ["Hotel VIP Huila", "Hotelaria", "Av. Agostinho Neto, Lubango", "Incluir na ronda de hoteis."],
]

# ---------------------------------------------------------------- estilos
VERDE = "1F4E3D"
VERDE_CLARO = "DCEBE4"
CINZA = "F2F2F2"
LARANJA = "FCE4D6"
AMARELO = "FFF2CC"
BEIGE = "EDEDED"

FONTE_H = Font(bold=True, color="FFFFFF", size=10, name="Calibri")
FONTE_D = Font(size=9, name="Calibri")
BORDA = Border(*[Side(style="thin", color="BFBFBF")] * 4)
ALINHA = Alignment(wrap_text=True, vertical="top")
ALINHA_C = Alignment(wrap_text=True, vertical="center", horizontal="center")


def largura_texto(txt, largura):
    if not txt:
        return 1
    return max(1, math.ceil(len(str(txt)) / max(largura - 2, 8)))


def gerar_xlsx():
    wb = Workbook()

    # ---------- Painel
    ws0 = wb.active
    ws0.title = "Painel"
    ws0.sheet_view.showGridLines = False
    ws0["B2"] = "Prospeccao Huila - Lubango"
    ws0["B2"].font = Font(bold=True, size=18, color=VERDE)
    ws0["B3"] = "30 alvos identificados | Mercado: Huila, Angola | Base: sinais publicos de 2026"
    ws0["B3"].font = Font(size=10, italic=True, color="595959")

    ws0["B5"] = "Funil"
    ws0["B5"].font = Font(bold=True, size=12, color=VERDE)
    estados = ["Novo", "Contactado", "Reuniao", "Proposta", "Ganho", "Perdido", "Adiado"]
    for i, e in enumerate(estados):
        ws0.cell(row=6 + i, column=2, value=e).font = FONTE_D
        c = ws0.cell(row=6 + i, column=3,
                     value=f'=COUNTIF(Prospeccao!K:K,"{e}")')
        c.font = Font(bold=True, size=10)
        c.alignment = Alignment(horizontal="center")

    ws0["E5"] = "Por prioridade"
    ws0["E5"].font = Font(bold=True, size=12, color=VERDE)
    for i, p in enumerate(["A", "B", "C"]):
        ws0.cell(row=6 + i, column=5, value="Prioridade " + p).font = FONTE_D
        c = ws0.cell(row=6 + i, column=6, value=f'=COUNTIF(Prospeccao!E:E,"{p}")')
        c.font = Font(bold=True, size=10)
        c.alignment = Alignment(horizontal="center")

    ws0["B14"] = "Regra de ouro"
    ws0["B14"].font = Font(bold=True, size=12, color=VERDE)
    ws0["B15"] = ("Nao vendas 'um sistema'. Entra pela conformidade (factura electronica, prazo 1 Jan 2027), "
                  "quantifica a fuga em Kz na primeira reuniao, e so depois propoe o sistema operacional.")
    ws0["B15"].alignment = Alignment(wrap_text=True, vertical="top")
    ws0.merge_cells("B15:H15")
    ws0.row_dimensions[15].height = 42

    for col, w in {"A": 3, "B": 22, "C": 10, "D": 3, "E": 20, "F": 10}.items():
        ws0.column_dimensions[col].width = w

    # ---------- Prospeccao
    ws = wb.create_sheet("Prospeccao")
    ws.sheet_view.showGridLines = False

    for j, h in enumerate(COLS, start=1):
        c = ws.cell(row=1, column=j, value=h)
        c.font = FONTE_H
        c.fill = PatternFill("solid", fgColor=VERDE)
        c.alignment = ALINHA_C
        c.border = BORDA

    larguras = [4, 30, 22, 24, 6, 52, 42, 36, 32, 28, 13, 44, 11, 40]
    for j, w in enumerate(larguras, start=1):
        ws.column_dimensions[get_column_letter(j)].width = w

    for i, row in enumerate(ROWS, start=2):
        for j, val in enumerate(row, start=1):
            c = ws.cell(row=i, column=j, value=val)
            c.font = FONTE_D
            c.alignment = ALINHA
            c.border = BORDA
        # cor por prioridade
        prioridade = row[4]
        cor = {"A": LARANJA, "B": AMARELO, "C": BEIGE}.get(prioridade, "FFFFFF")
        ws.cell(row=i, column=5).fill = PatternFill("solid", fgColor=cor)
        ws.cell(row=i, column=5).alignment = ALINHA_C
        ws.cell(row=i, column=5).font = Font(bold=True, size=10)
        ws.cell(row=i, column=2).font = Font(bold=True, size=9)

        # altura estimada
        alturas = [largura_texto(row[k], larguras[k]) for k in (5, 6, 7, 11, 13)]
        ws.row_dimensions[i].height = max(34, min(150, max(alturas) * 11.5))

    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:N{len(ROWS) + 1}"

    dv_prior = DataValidation(type="list", formula1='"A,B,C"', allow_blank=True)
    dv_estado = DataValidation(
        type="list",
        formula1='"Novo,Contactado,Reuniao,Proposta,Ganho,Perdido,Adiado"',
        allow_blank=True,
    )
    ws.add_data_validation(dv_prior)
    ws.add_data_validation(dv_estado)
    dv_prior.add(f"E2:E{len(ROWS) + 30}")
    dv_estado.add(f"K2:K{len(ROWS) + 30}")

    # ---------- Reserva
    wr = wb.create_sheet("Reserva AAPCIL")
    wr.sheet_view.showGridLines = False
    cab = ["Empresa", "Sector", "Origem do nome", "Accao"]
    for j, h in enumerate(cab, start=1):
        c = wr.cell(row=1, column=j, value=h)
        c.font = FONTE_H
        c.fill = PatternFill("solid", fgColor=VERDE)
        c.alignment = ALINHA_C
        c.border = BORDA
    for j, w in enumerate([34, 26, 34, 70], start=1):
        wr.column_dimensions[get_column_letter(j)].width = w
    for i, row in enumerate(RESERVA, start=2):
        for j, val in enumerate(row, start=1):
            c = wr.cell(row=i, column=j, value=val)
            c.font = FONTE_D
            c.alignment = ALINHA
            c.border = BORDA
        wr.row_dimensions[i].height = max(28, largura_texto(row[3], 70) * 11.5)
    wr.freeze_panes = "A2"

    # ---------- Instrucoes
    wi = wb.create_sheet("Instrucoes")
    wi.sheet_view.showGridLines = False
    wi.column_dimensions["A"].width = 3
    wi.column_dimensions["B"].width = 118

    texto = [
        ("Como usar esta folha", True),
        ("", False),
        ("1. Ordem de ataque: todas as linhas com Prioridade A primeiro (5 alvos). Sao as que tem sinal "
         "publico recente e decisor local. Nao dispersar.", False),
        ("2. Actualiza a coluna Estado a cada contacto. Usa a lista pendente.", False),
        ("3. A coluna 'Data alvo' e um compromisso contigo proprio. Se passar, reagenda ou passa a Perdido.", False),
        ("4. Regra dos 3 toques: contacto 1 (mensagem), contacto 2 (telefone), contacto 3 (presencial). "
         "Sem resposta aos 3, passa a 'Adiado' e so voltas em 90 dias.", False),
        ("5. Nunca abras com 'vendemos software'. Abre com uma pergunta sobre dinheiro que esta a escapar.", False),
        ("", False),
        ("Qualificacao rapida (2 minutos, ao telefone)", True),
        ("", False),
        ("- Quem decide? Se a resposta for 'a sede em Luanda', desqualifica. Perdes o teu tempo.", False),
        ("- Quantas unidades/lojas/viaturas/funcionarios? Abaixo de 5, e cliente de pacote barato, nao de projecto.", False),
        ("- Como factura hoje? Se ja tem software certificado e contente, nao entras pela conformidade; entras pela operacao.", False),
        ("- Quanto perde por mes com o problema? Se nao consegue responder, ensina-o a medir na reuniao.", False),
        ("", False),
        ("As 3 coisas que so tu podes preencher", True),
        ("", False),
        ("a) O teu produto real: o que entregas em 5 dias, com que tecnologia, com que equipa.", False),
        ("b) O teu preco: usa como ancora o BOSS.ao a 59.000 Kz/mes. O teu setup deve ser 8-15x a mensalidade.", False),
        ("c) O teu nome e contacto: aparece em tudo o que sai daqui.", False),
        ("", False),
        ("Fonte dos nomes", True),
        ("", False),
        ("Todas as empresas desta folha sao reais e foram encontradas em fontes publicas: imprensa economica "
         "angolana (ANGOP, GiraNoticias, Jornal 24 Horas, O Pais), o site da AAPCIL (lista publica de associados), "
         "directorios de empresas e portais de hotelaria. As marcadas 'a confirmar' tem o nome confirmado mas o "
         "sector ou contacto por validar. Nenhum contacto foi inventado: onde nao ha numero publico, esta escrito "
         "'a confirmar' ou 'via AAPCIL'.", False),
        ("", False),
        ("AAPCIL - a porta de entrada", True),
        ("", False),
        ("Associacao Agro-Pecuaria, Comercial e Industrial da Huila. Fundada em 1991. Mais de 3.000 associados. "
         "Complexo da Nossa Senhora do Monte, Lubango. geral@aapcil.ao | 222 727 136 | 929 605 252. "
         "Organiza a Expo-Huila, a Feira da Batata e a Feira do Natal. Uma apresentacao feita por eles vale "
         "mais do que 50 chamadas frias.", False),
    ]

    r = 2
    for txt, bold in texto:
        c = wi.cell(row=r, column=2, value=txt)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if bold:
            c.font = Font(bold=True, size=12, color=VERDE)
            r += 1
        else:
            c.font = Font(size=10)
            wi.row_dimensions[r].height = max(15, largura_texto(txt, 118) * 14)
            r += 1

    caminho = os.path.join(BASE, "01-folha-prospeccao-huila.xlsx")
    wb.save(caminho)
    return caminho


def gerar_csv():
    caminho = os.path.join(BASE, "01-folha-prospeccao-huila.csv")
    with open(caminho, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(COLS)
        for row in ROWS:
            w.writerow(row)
    return caminho


if __name__ == "__main__":
    print(gerar_xlsx())
    print(gerar_csv())
