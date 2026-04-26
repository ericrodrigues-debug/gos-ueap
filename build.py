#!/usr/bin/env python3
"""
Gerador estático do site da Pós-Graduação Lato Sensu em
Gestão de Operações e Serviços - UEAP.

Uso:
    python3 build.py

Gera todas as páginas .html no diretório atual reaproveitando
header, sidebar institucional e rodapé comuns.
"""
from __future__ import annotations
import html
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# =========================================================
# DADOS DO CURSO
# =========================================================

DOCENTES = [
    ("Agenor Sousa Santos Neto", "Doutor", "AS",
     "http://lattes.cnpq.br/6615964725213306",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994182701"),
    ("Cleyson Santos de Paiva", "Doutor", "CP",
     "http://lattes.cnpq.br/1410785405628133",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994211401"),
    ("Eric Gabriel Oliveira Rodrigues", "Mestre", "ER",
     "http://lattes.cnpq.br/7184563968194261",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994226201"),
    ("Jackson Epaminondas de Sousa", "Mestre", "JE",
     "http://lattes.cnpq.br/4746824318791084",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994265301"),
    ("José Oduque Nascimento de Jesus", "Doutor", "JO",
     "http://lattes.cnpq.br/2444287966598848",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994751501"),
    ("Josiele Rizzari Pereira", "Especialista", "JR",
     "http://lattes.cnpq.br/9254940691888766",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994238601"),
    ("Juan Pereira Silva", "Mestre", "JP",
     "http://lattes.cnpq.br/6486541469728527",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=997634501"),
    ("Julyana Carvalho Kluck Silva", "Mestre", "JK",
     "http://lattes.cnpq.br/5311531398589122",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994291201"),
    ("Larissa de Arruda Xavier", "Doutora", "LX",
     "http://lattes.cnpq.br/7498088614146642",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994213001"),
    ("Michel Becker", "Mestre", "MB",
     "http://lattes.cnpq.br/7538262867230755",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994367601"),
    ("Paulo Eduardo Pissardini", "Doutor", "PP",
     "http://lattes.cnpq.br/4570604108944635",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994199101"),
    ("Rafael Fogarolli Vieira", "Mestre", "RF",
     "http://lattes.cnpq.br/5553157751699761",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994283101"),
    ("Tito Lívio Pinto de Freitas", "Mestre", "TF",
     "http://lattes.cnpq.br/2217364715645607",
     "https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=116624"),
]

# Alunos: lidos de SITE.xlsx (snapshot, mantido em código para o site ser standalone)
ALUNOS = [
    ("Adrielle de Castro Tomé", "Engenharia Sanitária e Ambiental", "AGENOR SOUSA SANTOS NETO", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Diagnóstico de Aderência das Operações Portuárias de Macapá aos Requisitos da ISO 9001:2025: Proposição de um Plano Adequado Baseado na Gestão por Processos"),
    ("Alessandra de Jesus Araújo", "Administração", "TITO LÍVIO PINTO DE FREITAS", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Automação da Atividade Administrativa de Escalas de Serviços da Maternidade Bem Nascer."),
    ("Alex Márcio Cabral do Rosário", "Engenharia Civil", "PAULO EDUARDO PISSARDINI", "—",
     "Gestão de Pessoas, Segurança e Sustentabilidade",
     "Rumo à Construção 5.0: Capabilidades Requeridas para um Gerenciamento de Operações Centrado no Humano Resiliente e Sustentável"),
    ("Allan Guilherme Lima Pena", "Engenharia Elétrica", "RONNAN DE BRITO CARDOSO", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Gestão Sustentável de Sistemas Fotovoltaicos em Comunidades Isoladas — Avaliação Técnica, Logística e Manutenção para Uso Contínuo"),
    ("Anderson Cardoso Barbosa", "Engenharia Mecânica", "RAFAEL FOGAROLLI VIEIRA", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Inteligência Artificial na Indústria: Visão Computacional Aplicada à Gestão e Controle de Qualidade de Peças Importadas"),
    ("Anderson Vilhena Valadares", "Administração", "JUAN PEREIRA SILVA", "ERIC GABRIEL OLIVEIRA RODRIGUES",
     "Gestão de Pessoas, Segurança e Sustentabilidade",
     "A Avaliação da Qualidade do Atendimento nos Shoppings de Macapá-AP"),
    ("Bernar Beserra Uliana", "Engenharia Elétrica", "RONNAN DE BRITO CARDOSO", "—",
     "Análise e Decisão Estratégica-Econômico-Financeira",
     "Planejamento Estratégico para Implantação de Eletropostos no Estado do Amapá — Estudo técnico-econômico para definição de pontos estratégicos de recarga"),
    ("Bianca Franco Bentes", "Engenharia de Produção", "JOSÉ ODUQUE NASCIMENTO DE JESUS", "ERIC GABRIEL OLIVEIRA RODRIGUES",
     "Gestão de Pessoas, Segurança e Sustentabilidade",
     "Elaboração da Matriz de Riscos de um Laboratório de Análises Clínicas"),
    ("Brenda Beserra Uliana", "Arquitetura e Urbanismo", "JOSÉ ODUQUE NASCIMENTO DE JESUS", "ERIC GABRIEL OLIVEIRA RODRIGUES",
     "Gestão Estratégica de Operações e Serviços",
     "Impactos da Adoção do BIM na Eficiência Operacional e Sustentabilidade em Obras de Pequeno e Médio Porte no Amapá"),
    ("Caio Túlio das Neves Furtado", "Análise e Desenvolvimento de Software", "CLEYSON SANTOS DE PAIVA", "—",
     "Gestão Estratégica de Operações e Serviços",
     "O Treinamento de Brigada de Incêndio como Estratégia de Gestão Organizacional: Segurança, Continuidade Operacional e Valorização Humana"),
    ("Christian Lennon Vilhena dos Santos", "Engenharia Ambiental", "JACKSON EPAMINONDAS DE SOUSA", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Gestão Pós-Consumo e Logística Reversa de Baterias Portáteis em Dispositivos Eletrônicos: uma Revisão da Literatura"),
    ("Claudson Carvalho Rodrigues", "Administração", "JOSÉ ODUQUE NASCIMENTO DE JESUS", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Estratégias Socioambientais Diante da Exploração Petrolífera na Margem Equatorial de Oiapoque-AP"),
    ("Cynthia Karina Silva Pereira", "Economia", "AGENOR SOUSA SANTOS NETO", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Tecnologia, Automação e Impacto na Qualidade de Vida no Trabalho — QVT"),
    ("Déborah Barcessat Neves", "Engenharia Civil", "JUAN PEREIRA SILVA", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Aplicação dos Princípios do Lean Construction na Melhoria da Produtividade em Obras Civis"),
    ("Edson Luis Pontes da Silva Junior", "Engenharia Elétrica", "RONNAN DE BRITO CARDOSO", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Gestão da Eficiência Energética em Prédios Públicos do Amapá"),
    ("Eduarda Maria Santos Ferreira", "Engenharia de Produção", "LARISSA DE ARRUDA XAVIER", "—",
     "Gestão de Pessoas, Segurança e Sustentabilidade",
     "Avaliação da Liderança e seus Impactos no Desempenho Operacional: Aplicação do Feedback 360° em uma Indústria de Açaí no Amapá"),
    ("Elyson Andrey Barros Macedo", "Arquitetura e Urbanismo", "CLEYSON SANTOS DE PAIVA", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Proposta de Aplicação do BIM para Redução de Retrabalho em Projetos Públicos, com Base em Estudo Exploratório ou Simulação"),
    ("Franciane Nascimento Vilhena", "Administração Geral", "MAILSON BATISTA DE VILHENA", "—",
     "Análise e Decisão Estratégica-Econômico-Financeira",
     "A Importância de Certificação Orgânica na Produção do Açaí: Os Desafios e Benefícios"),
    ("Jasmin Gonçalves Martel", "Engenharia Civil", "FRANCISCO TARCÍSIO ALVES JUNIOR", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Gerenciamento do Aproveitamento de Madeiras na Construção Civil de Macapá"),
    ("Júlio César Santos Amaral", "Engenharia Civil", "JACKSON EPAMINONDAS DE SOUSA", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Aplicação do Lean Construction na Produção de Pré-Moldados de Concreto"),
    ("Libna Gomes Fernandes", "Engenharia Ambiental", "JACKSON EPAMINONDAS DE SOUSA", "—",
     "Gestão de Pessoas, Segurança e Sustentabilidade",
     "Fatores de Risco e Causas Potenciais de Acidentes na Construção de um Terminal de Uso Privado (TUP) no Distrito Ilha de Santana, Santana/AP"),
    ("Lucas Vinicius Martins Sá", "Arquitetura e Urbanismo", "ERIC GABRIEL OLIVEIRA RODRIGUES", "—",
     "Gestão de Pessoas, Segurança e Sustentabilidade",
     "Modelos Flexíveis de Jornada de Trabalho na Construção Civil: uma Proposta de Gestão Baseada em Produtividade Aplicada a um Escritório de Arquitetura e Engenharia"),
    ("Luiz Wellin Alves da Silva", "Administração Empresarial", "JOSÉ ODUQUE NASCIMENTO DE JESUS", "—",
     "Análise e Decisão Estratégica-Econômico-Financeira",
     "Ciclo PDCA em uma Promotora de Crédito"),
    ("Marcelo de Jesus Veiga Carim Segundo", "Engenharia Civil", "PAULO EDUARDO PISSARDINI", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Técnicas de Gestão de Operações e Serviços: O Mínimo Necessário para o Bom Desempenho da Pequena Empresa"),
    ("Naira Cristina de Brito", "Engenharia de Produção", "LARISSA DE ARRUDA XAVIER", "—",
     "Gestão de Pessoas, Segurança e Sustentabilidade",
     "Produção Mais Limpa no Setor Público Amazônico: um Estudo de Caso sobre a Gestão de Operações Sustentáveis em um Órgão Municipal de Macapá-AP"),
    ("Neuza Maria Costa Rezende", "Ciências Contábeis", "JOSÉ ODUQUE NASCIMENTO DE JESUS", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Os Impactos e Perspectivas Futuras da Contabilidade na Nova Economia com Foco na Dimensão Socioambiental no Estado do Amapá"),
    ("Nilson Roberto dos Santos Melo Junior", "Administração", "TITO LÍVIO PINTO DE FREITAS", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Análise e Proposta de Melhoria de Processos Organizacionais através do Ciclo PDCA"),
    ("Rafael Amoras Lobato", "Engenharia Civil", "AGENOR SOUSA SANTOS NETO", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Impactos dos Conflitos do Oriente Médio na Produção e na Logística do Setor de Petróleo e Gás: Avaliação de Riscos Geopolíticos e Alternativas para Mitigação de Disrupções"),
    ("Raimundo Ivo de Azevedo Neto", "Engenharia Civil", "ERIC GABRIEL OLIVEIRA RODRIGUES", "—",
     "Gestão Estratégica de Operações e Serviços",
     "O Uso de Ferramentas de Inteligência Artificial para Otimizar Processos e Gestão na Construção Civil"),
    ("Rhuan Christopher Barbosa", "Administração", "CLEYSON SANTOS DE PAIVA", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Implantação do Lean Healthcare na Gestão de Compras e Logística de Medicamentos em um Serviço de Oncologia"),
    ("Rik Alexandre Correa Costa", "Engenharia de Produção", "CLEYSON SANTOS DE PAIVA", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Gestão de Perdas de Água em Sistemas de Abastecimento: uma Revisão Bibliográfica sobre Estratégias de Redução e Eficiência Operacional"),
    ("Saiara Brito Ferreira", "Engenharia Civil", "ERIC GABRIEL OLIVEIRA RODRIGUES", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Aplicação do Planejamento e Controle da Produção (PCP) para Aumentar a Produtividade e Reduzir Atrasos na Execução de Obras Viárias no Estado do Amapá"),
    ("Weslley Thiago da Silva Dutra", "Engenharia de Produção", "FRANCISCO TARCÍSIO ALVES JUNIOR", "—",
     "Gestão Estratégica de Operações e Serviços",
     "Implementação de Indicadores de Desempenho (KPIs) para Medir a Satisfação de Clientes em Serviços. Estudo de Caso: Grupo Boticário Macapá"),
]

# =========================================================
# ÍCONES SVG
# =========================================================
ICON_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>'
ICON_CLOSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
ICON_EXTERNAL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 3h7v7M21 3l-9 9M21 14v5a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2h5"/></svg>'
ICON_ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 5l7 7-7 7"/></svg>'
ICON_INSTAGRAM = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.16c3.2 0 3.58.01 4.85.07 1.17.05 1.8.25 2.23.41.56.22.96.48 1.38.9.42.42.68.82.9 1.38.16.42.36 1.06.41 2.23.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.05 1.17-.25 1.8-.41 2.23-.22.56-.48.96-.9 1.38-.42.42-.82.68-1.38.9-.42.16-1.06.36-2.23.41-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-1.17-.05-1.8-.25-2.23-.41a3.71 3.71 0 01-1.38-.9 3.71 3.71 0 01-.9-1.38c-.16-.42-.36-1.06-.41-2.23-.06-1.27-.07-1.65-.07-4.85s.01-3.58.07-4.85c.05-1.17.25-1.8.41-2.23.22-.56.48-.96.9-1.38.42-.42.82-.68 1.38-.9.42-.16 1.06-.36 2.23-.41 1.27-.06 1.65-.07 4.85-.07M12 0C8.74 0 8.33.01 7.05.07 5.78.13 4.9.33 4.14.63a5.92 5.92 0 00-2.13 1.39A5.92 5.92 0 00.63 4.14c-.3.76-.5 1.64-.56 2.91C.01 8.33 0 8.74 0 12s.01 3.67.07 4.95c.06 1.27.26 2.15.56 2.91a5.92 5.92 0 001.39 2.13 5.92 5.92 0 002.13 1.39c.76.3 1.64.5 2.91.56C8.33 23.99 8.74 24 12 24s3.67-.01 4.95-.07c1.27-.06 2.15-.26 2.91-.56a5.92 5.92 0 002.13-1.39 5.92 5.92 0 001.39-2.13c.3-.76.5-1.64.56-2.91.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.06-1.27-.26-2.15-.56-2.91a5.92 5.92 0 00-1.39-2.13A5.92 5.92 0 0019.86.63c-.76-.3-1.64-.5-2.91-.56C15.67.01 15.26 0 12 0zm0 5.84A6.16 6.16 0 105.84 12 6.16 6.16 0 0012 5.84zm0 10.16A4 4 0 1116 12a4 4 0 01-4 4zm6.4-11.85a1.44 1.44 0 11-1.44-1.44 1.44 1.44 0 011.44 1.44z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><path d="M22 6l-10 7L2 6"/></svg>'
ICON_FILE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/></svg>'

# =========================================================
# ESTRUTURA DO MENU
# =========================================================
NAV = [
    {"label": "Início", "href": "index.html"},
    {"label": "O Curso", "submenu": [
        ("Apresentação", "apresentacao.html"),
        ("Objetivos", "objetivos.html"),
        ("Projeto Político-Pedagógico", "ppc.html"),
        ("Estrutura Curricular", "estrutura-curricular.html"),
        ("Carga Horária", "carga-horaria.html"),
        ("Linhas de Pesquisa", "linhas-pesquisa.html"),
        ("Calendário Acadêmico", "calendario.html"),
    ]},
    {"label": "Pessoas", "submenu": [
        ("Coordenação", "coordenacao.html"),
        ("Corpo Docente", "docentes.html"),
        ("Discentes", "alunos.html"),
    ]},
    {"label": "Documentos", "submenu": [
        ("Normativas e Regimentos", "normativas.html"),
        ("Atas de Reunião", "atas.html"),
        ("Requerimentos", "requerimentos.html"),
    ]},
    {"label": "Infraestrutura", "href": "laboratorios.html"},
    {"label": "Eventos", "href": "eventos.html"},
    {"label": "Contato", "href": "contato.html"},
]

# =========================================================
# COMPONENTES
# =========================================================

def render_nav() -> str:
    items = []
    for item in NAV:
        if "submenu" in item:
            sub = "".join(
                f'<li><a href="{h}">{html.escape(t)}</a></li>'
                for t, h in item["submenu"]
            )
            items.append(
                f'<li class="has-submenu">'
                f'<button type="button" aria-expanded="false" aria-haspopup="true">{html.escape(item["label"])}</button>'
                f'<ul class="submenu" role="menu">{sub}</ul>'
                f'</li>'
            )
        else:
            items.append(f'<li><a href="{item["href"]}">{html.escape(item["label"])}</a></li>')
    return f'<nav class="main-nav" id="main-nav" aria-label="Menu principal"><ul role="menubar">{"".join(items)}</ul></nav>'


def render_header() -> str:
    return f'''
<a href="#main" class="skip-link">Pular para o conteúdo</a>

<div class="topbar">
  <div class="container">
    <div class="topbar__breadcrumb">
      <a href="https://ueap.edu.br" target="_blank" rel="noopener">UEAP</a>
      &nbsp;›&nbsp;
      <a href="https://ueap.edu.br/curso/engenharia-de-producao" target="_blank" rel="noopener">Engenharia de Produção</a>
      &nbsp;›&nbsp;
      Pós-Graduação em Gestão de Operações e Serviços
    </div>
    <div class="topbar__quick">
      <a href="https://sigaa.ueap.edu.br" target="_blank" rel="noopener">SIGAA {ICON_EXTERNAL}</a>
      <a href="mailto:egos@ueap.edu.br">{ICON_MAIL} egos@ueap.edu.br</a>
    </div>
  </div>
</div>

<header class="site-header" role="banner">
  <div class="container">
    <a href="index.html" class="brand" aria-label="Página inicial — Pós-Graduação em Gestão de Operações e Serviços">
      <span class="brand__logo" aria-hidden="true">GOS</span>
      <span class="brand__text">
        <span class="brand__title">Pós-Graduação em Gestão de Operações e Serviços</span>
        <span class="brand__subtitle">Lato Sensu · UEAP</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-controls="main-nav" aria-expanded="false" aria-label="Abrir menu de navegação">
      <span class="nav-toggle__open">{ICON_MENU}</span>
      <span class="nav-toggle__close">{ICON_CLOSE}</span>
    </button>
    {render_nav()}
  </div>
</header>
'''


def render_sidebar() -> str:
    return f'''
<aside class="sidebar" aria-label="Acessos institucionais">
  <div class="sidebar-card">
    <div class="sidebar-card__header">Acessos rápidos</div>
    <div class="sidebar-card__body">
      <ul>
        <li><a href="https://sigaa.ueap.edu.br" target="_blank" rel="noopener">{ICON_EXTERNAL}<span>SIGAA UEAP</span></a></li>
        <li><a href="https://ueap.edu.br" target="_blank" rel="noopener">{ICON_EXTERNAL}<span>Portal UEAP</span></a></li>
        <li><a href="https://ueap.edu.br/curso/engenharia-de-producao" target="_blank" rel="noopener">{ICON_EXTERNAL}<span>Engenharia de Produção</span></a></li>
        <li><a href="http://ueap.edu.br/storage/documents/general/1527.pdf" target="_blank" rel="noopener">{ICON_FILE}<span>PPC do Curso (PDF)</span></a></li>
        <li><a href="requerimentos.html">{ICON_FILE}<span>Formulários e Requerimentos</span></a></li>
        <li><a href="calendario.html">{ICON_FILE}<span>Calendário Acadêmico</span></a></li>
      </ul>
    </div>
  </div>

  <div class="sidebar-card">
    <div class="sidebar-card__header">Coordenação</div>
    <div class="sidebar-card__body">
      <p><strong>Me. Eric Gabriel O. Rodrigues</strong></p>
      <p style="padding-top:0">Coordenador do Curso<br>40h Dedicação Exclusiva</p>
      <ul>
        <li><a href="mailto:egos@ueap.edu.br">{ICON_MAIL}<span>egos@ueap.edu.br</span></a></li>
        <li><a href="https://instagram.com/prof.ericrodrigues" target="_blank" rel="noopener">{ICON_INSTAGRAM}<span>@prof.ericrodrigues</span></a></li>
      </ul>
    </div>
  </div>

  <div class="sidebar-card">
    <div class="sidebar-card__header">Linhas de Pesquisa</div>
    <div class="sidebar-card__body">
      <ul>
        <li><a href="linhas-pesquisa.html#linha-1"><span>Gestão Estratégica de Operações e Serviços</span></a></li>
        <li><a href="linhas-pesquisa.html#linha-2"><span>Gestão de Pessoas, Segurança e Sustentabilidade</span></a></li>
        <li><a href="linhas-pesquisa.html#linha-3"><span>Análise e Decisão Estratégica-Econômico-Financeira</span></a></li>
      </ul>
    </div>
  </div>

  <div class="sidebar-card">
    <div class="sidebar-card__header">Selos do Curso</div>
    <div class="sidebar-card__body">
      <p><span class="badge badge-primary">Lato Sensu</span> &nbsp; <span class="badge badge-accent">Presencial</span> &nbsp; <span class="badge badge-info">Noturno</span> &nbsp; <span class="badge">480 h</span> &nbsp; <span class="badge badge-success">40 vagas/turma</span></p>
    </div>
  </div>
</aside>
'''


def render_footer() -> str:
    return f'''
<footer class="site-footer" role="contentinfo">
  <div class="container">
    <div class="footer-grid">
      <div class="footer__brand">
        <h4>Sobre o Curso</h4>
        <p>Pós-Graduação Lato Sensu em Gestão de Operações e Serviços — Universidade do Estado do Amapá (UEAP). Curso vinculado ao Bacharelado em Engenharia de Produção.</p>
        <div class="footer__social">
          <a href="https://instagram.com/prof.ericrodrigues" target="_blank" rel="noopener" aria-label="Instagram do coordenador">{ICON_INSTAGRAM}</a>
          <a href="mailto:egos@ueap.edu.br" aria-label="E-mail do curso">{ICON_MAIL}</a>
        </div>
      </div>
      <div>
        <h4>Mapa do Site</h4>
        <ul>
          <li><a href="apresentacao.html">Apresentação do Curso</a></li>
          <li><a href="docentes.html">Corpo Docente</a></li>
          <li><a href="alunos.html">Discentes</a></li>
          <li><a href="estrutura-curricular.html">Estrutura Curricular</a></li>
          <li><a href="normativas.html">Normativas</a></li>
          <li><a href="contato.html">Contato</a></li>
        </ul>
      </div>
      <div>
        <h4>Contato</h4>
        <ul>
          <li>Universidade do Estado do Amapá</li>
          <li>Av. Presidente Vargas, 650 — Centro<br>Macapá/AP — CEP 68900-070</li>
          <li><a href="mailto:egos@ueap.edu.br">egos@ueap.edu.br</a></li>
          <li><a href="https://ueap.edu.br" target="_blank" rel="noopener">ueap.edu.br</a></li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom">
      © <span data-current-year>2026</span> UEAP — Coordenação da Pós-Graduação em Gestão de Operações e Serviços. Todos os direitos reservados.
    </div>
  </div>
</footer>
<script src="assets/js/scripts.js?v=2"></script>
'''


def page(title: str, body: str, *, sidebar: bool = True, description: str = "") -> str:
    """Monta página HTML completa."""
    desc = description or (
        "Curso de Pós-Graduação Lato Sensu em Gestão de Operações e Serviços — UEAP. "
        "Formação de especialistas em qualidade, processos produtivos e serviços no estado do Amapá."
    )
    layout_class = "page-layout" if sidebar else "page-layout page-layout--full"
    sidebar_html = render_sidebar() if sidebar else ""
    full_title = f"{title} · GOS UEAP" if title else "GOS UEAP — Pós-Graduação em Gestão de Operações e Serviços"
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{html.escape(desc)}">
  <meta name="author" content="UEAP — Pós-Graduação em Gestão de Operações e Serviços">
  <title>{html.escape(full_title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/styles.css?v=2">
</head>
<body>
{render_header()}
<main id="main" class="container" role="main">
  <div class="{layout_class}">
    <div class="main-content">
{body}
    </div>
{sidebar_html if sidebar else ""}
  </div>
</main>
{render_footer()}
</body>
</html>
'''


def write_page(filename: str, title: str, body: str, *, sidebar: bool = True, description: str = ""):
    out = ROOT / filename
    out.write_text(page(title, body, sidebar=sidebar, description=description), encoding="utf-8")
    print(f"  ✓ {filename}")


# =========================================================
# CONTEÚDO DAS PÁGINAS
# =========================================================

def build_index():
    body = f'''
<section class="hero" style="margin: -1.5rem -1.5rem 2rem; border-radius: 14px 14px 0 0;">
  <div class="container">
    <div class="hero__content">
      <span class="hero__eyebrow">Pós-Graduação Lato Sensu · UEAP</span>
      <h1>Especialização em Gestão de Operações e Serviços</h1>
      <p>Formando profissionais para liderar a otimização de processos, a melhoria contínua dos serviços e a gestão estratégica de operações nos setores produtivos do estado do Amapá.</p>
      <div class="hero__cta">
        <a href="apresentacao.html" class="btn btn-primary">Conheça o curso {ICON_ARROW}</a>
        <a href="estrutura-curricular.html" class="btn btn-outline">Estrutura curricular</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <h2 class="section__title">Por que cursar a especialização GOS UEAP?</h2>
  <p>O curso oferece formação <strong>interdisciplinar e multidimensional</strong>, combinando teoria e prática para preparar profissionais que possam integrar e aplicar estratégias avançadas de gestão de operações, controle de qualidade e otimização de processos produtivos em diversos setores da economia amapaense.</p>

  <div class="stats-grid">
    <div class="stat"><span class="stat__value">480h</span><span class="stat__label">Carga horária total</span></div>
    <div class="stat"><span class="stat__value">12</span><span class="stat__label">Meses de duração</span></div>
    <div class="stat"><span class="stat__value">40</span><span class="stat__label">Vagas por turma</span></div>
    <div class="stat"><span class="stat__value">13</span><span class="stat__label">Docentes titulados</span></div>
  </div>
</section>

<section class="section">
  <h2 class="section__title">Destaques</h2>
  <div class="card-grid">
    <article class="card">
      <span class="card__meta">Linha 1</span>
      <h3 class="card__title">Gestão Estratégica de Operações e Serviços</h3>
      <p class="card__body">Pesquisa aplicada em planejamento, controle e otimização de processos produtivos e de prestação de serviços.</p>
      <div class="card__footer"><a class="btn btn-ghost btn-sm" href="linhas-pesquisa.html#linha-1">Ver linha {ICON_ARROW}</a></div>
    </article>
    <article class="card">
      <span class="card__meta">Linha 2</span>
      <h3 class="card__title">Gestão de Pessoas, Segurança e Sustentabilidade</h3>
      <p class="card__body">Estudos sobre liderança, segurança do trabalho, ergonomia e práticas sustentáveis nas organizações.</p>
      <div class="card__footer"><a class="btn btn-ghost btn-sm" href="linhas-pesquisa.html#linha-2">Ver linha {ICON_ARROW}</a></div>
    </article>
    <article class="card">
      <span class="card__meta">Linha 3</span>
      <h3 class="card__title">Análise e Decisão Estratégica-Econômico-Financeira</h3>
      <p class="card__body">Tomada de decisão baseada em métodos quantitativos, viabilidade econômica e indicadores de desempenho.</p>
      <div class="card__footer"><a class="btn btn-ghost btn-sm" href="linhas-pesquisa.html#linha-3">Ver linha {ICON_ARROW}</a></div>
    </article>
  </div>
</section>

<section class="section section--accent">
  <h2 class="section__title">Avisos e Comunicados</h2>
  <div>
    <div class="news-item">
      <div class="news-item__date"><strong>—</strong><span>Em breve</span></div>
      <div class="news-item__content">
        <h4>Edital de Seleção 2026/2 — em divulgação</h4>
        <p>Confira em breve as datas e a documentação necessária para a próxima turma. As inscrições serão coordenadas pela Divisão de Pós-Graduação da UEAP.</p>
      </div>
    </div>
    <div class="news-item">
      <div class="news-item__date"><strong>—</strong><span>Aviso</span></div>
      <div class="news-item__content">
        <h4>Calendário acadêmico do semestre disponível</h4>
        <p>Acesse a página de <a href="calendario.html">calendário</a> para conferir o cronograma de aulas, seminários e defesas de TCC.</p>
      </div>
    </div>
  </div>
</section>
'''
    write_page("index.html", "", body,
               description="Pós-Graduação Lato Sensu em Gestão de Operações e Serviços — UEAP. Formação de especialistas em otimização de processos, qualidade e gestão de operações no Amapá.")


def build_apresentacao():
    body = '''
<h1 class="page-title">Apresentação do Curso</h1>
<p class="page-subtitle">Especialização Lato Sensu em Gestão de Operações e Serviços — UEAP</p>

<p>O curso de <strong>Pós-Graduação Lato Sensu em Gestão de Operações e Serviços</strong> tem o enfoque na qualificação da mão de obra local para atuar em setores específicos de serviços, qualidade e sistemas produtivos. Esta especialização visa preparar profissionais que possam <strong>integrar e aplicar estratégias avançadas de gestão de operações, controle de qualidade e otimização de processos produtivos</strong> em diversos setores.</p>

<p>A estrutura do curso foi cuidadosamente projetada para oferecer uma <strong>formação interdisciplinar e multidimensional</strong>. Através de uma abordagem que combina teoria e prática, o programa capacitará os alunos a atuarem eficazmente na melhoria contínua dos processos de produção e na gestão estratégica de serviços. O curso é direcionado não apenas para graduados de diversas áreas de formação da UEAP, mas também para profissionais que já atuam no setor produtivo do estado do Amapá, promovendo assim uma atualização e especialização contínua que se alinhem com as demandas locais e globais.</p>

<p>O programa tem como objetivo fortalecer as capacidades técnicas e gerenciais dos participantes, proporcionando uma visão abrangente e integrada das operações e serviços. Além disso, busca-se contribuir significativamente para o <strong>desenvolvimento econômico e social da região</strong>. Isso será alcançado por meio da aplicação de práticas inovadoras e da otimização dos recursos disponíveis, promovendo a sustentabilidade e a competitividade das empresas locais.</p>

<p>Essa iniciativa não apenas visa a formação de profissionais competentes, mas também se propõe a fomentar a criação e a implementação de novas tecnologias. Utilizando a biodiversidade e os recursos naturais da região, o curso auxilia no desenvolvimento regional e no aprimoramento da cadeia produtiva do estado do Amapá. A especialização em Gestão de Operações e Serviços visa, portanto, preparar líderes capazes de <strong>transformar desafios em oportunidades</strong>, contribuindo para o crescimento sustentável e para a melhoria contínua das organizações onde atuam.</p>

<h2>Informações Gerais</h2>
<dl class="definition-list">
  <dt>Curso</dt><dd>Pós-Graduação Lato Sensu em Gestão de Operações e Serviços</dd>
  <dt>Curso vinculado</dt><dd>Bacharelado em Engenharia de Produção</dd>
  <dt>Área</dt><dd>Gerência de Produção</dd>
  <dt>Habilitação</dt><dd>Especialista em Gestão de Operações e Serviços</dd>
  <dt>Turno</dt><dd>Noturno</dd>
  <dt>Vagas</dt><dd>40 por turma</dd>
  <dt>Periodicidade</dt><dd>Semestral</dd>
  <dt>Carga horária total</dt><dd>480 horas</dd>
  <dt>Integralização</dt><dd>12 meses</dd>
  <dt>Modalidade</dt><dd>Presencial</dd>
  <dt>Público-alvo</dt><dd>Egressos de qualquer curso de graduação, principalmente nas áreas das Engenharias, Ciências Contábeis, Arquitetura e Urbanismo, Administração e áreas de gestão</dd>
  <dt>Forma de acesso</dt><dd>A seleção de candidatos é feita conforme edital específico, realizado pela Divisão de Pós-Graduação da UEAP</dd>
</dl>

<div class="info-box">
  <h4>Inscrições e Seleção</h4>
  <p>O processo seletivo é divulgado por meio de <strong>edital específico</strong> da Divisão de Pós-Graduação da UEAP. Acompanhe a página inicial e os canais oficiais do curso para não perder os prazos.</p>
</div>
'''
    write_page("apresentacao.html", "Apresentação", body,
               description="Apresentação do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_objetivos():
    body = '''
<h1 class="page-title">Objetivos do Curso</h1>
<p class="page-subtitle">Geral e específicos da especialização</p>

<h2>Objetivo Geral</h2>
<p>O curso de especialização <em>lato sensu</em> em Gestão de Operações e Serviços tem como objetivo <strong>capacitar profissionais para atuarem em diversos setores produtivos, públicos e privados</strong>, do estado do Amapá. Focado na otimização dos recursos empregados na cadeia produtiva e na melhoria de outros setores da sociedade, o curso enfatiza a sustentabilidade e o uso responsável dos recursos naturais.</p>

<p>Os alunos estarão preparados para enfrentar os desafios do ambiente de negócios modernos, integrando estratégias avançadas de gestão de operações e serviços. A formação interdisciplinar oferecida capacitará os profissionais a <strong>implementar práticas inovadoras</strong> que promovam a melhoria contínua dos processos produtivos e de serviços, contribuindo para o desenvolvimento sustentável da região.</p>

<p>Ao final do curso, os profissionais estarão aptos a liderar iniciativas que melhorem a produtividade e a qualidade dos serviços, enquanto promovem a sustentabilidade ambiental e social, atendendo às demandas do mercado e contribuindo significativamente para o desenvolvimento econômico e social do estado do Amapá.</p>

<h2>Objetivos Específicos</h2>
<ol>
  <li><strong>Formar profissionais</strong> para atuar em diversos setores da economia do estado do Amapá, visando a melhoria contínua dos processos produtivos e de serviços, promovendo a sustentabilidade e a utilização responsável dos recursos naturais.</li>
  <li><strong>Capacitar profissionais</strong> de diversas áreas tecnológicas para obter a sensibilidade e o discernimento necessários para atuar em indústrias, empresas ou órgãos públicos, a fim de impulsionar seu desenvolvimento estratégico e operacional.</li>
  <li><strong>Promover o desenvolvimento</strong> e a criação de tecnologias inovadoras, com o objetivo de melhorar a eficiência e a produtividade das indústrias e prestadoras de serviços, contribuindo para o desenvolvimento econômico e social do estado.</li>
  <li><strong>Impulsionar o desenvolvimento tecnológico</strong> da região, levando em conta a preservação da natureza e a utilização consciente dos recursos naturais, integrando práticas inovadoras e eficientes na gestão de operações e serviços.</li>
  <li><strong>Preparar os discentes</strong> para enfrentar os desafios do ambiente de negócios moderno, capacitando-os a implementar estratégias avançadas de gestão de operações e serviços que promovam a sustentabilidade e a competitividade das empresas locais.</li>
  <li><strong>Fornecer subsídios teóricos avançados</strong> em Gestão de Operações e Serviços de tal forma que os concludentes possam contribuir de forma estratégica para que organizações possam operar de forma sustentável social, ambiental e economicamente.</li>
</ol>
'''
    write_page("objetivos.html", "Objetivos", body,
               description="Objetivos gerais e específicos do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_ppc():
    body = '''
<h1 class="page-title">Projeto Político-Pedagógico (PPC)</h1>
<p class="page-subtitle">Documento norteador do curso</p>

<p>O Curso de Especialização <em>lato sensu</em> em Gestão de Operações e Serviços tem como objetivo <strong>capacitar profissionais</strong> para atuarem em diversos setores produtivos, públicos e privados, do estado do Amapá. Focado na otimização dos recursos empregados na cadeia produtiva e na melhoria de outros setores da sociedade, o curso enfatiza a <strong>sustentabilidade e o uso responsável dos recursos naturais</strong>.</p>

<p>O Projeto Político-Pedagógico (PPC) consolida a identidade do curso, definindo perfil do egresso, matriz curricular, ementas, metodologias de ensino-aprendizagem, sistemática de avaliação, regras para o Trabalho de Conclusão de Curso e demais aspectos institucionais que asseguram a qualidade e a coerência da formação ofertada.</p>

<div class="info-box info-box--success">
  <h4>Acesse o documento completo</h4>
  <p>Para detalhes integrais, consulte o Projeto Político-Pedagógico oficial publicado no portal da UEAP.</p>
  <p><a class="btn btn-primary btn-sm" href="http://ueap.edu.br/storage/documents/general/1527.pdf" target="_blank" rel="noopener">Baixar PPC do Curso (PDF)</a></p>
</div>

<h2>O que o PPC apresenta</h2>
<ul>
  <li>Concepção, justificativa e contextualização do curso no cenário regional.</li>
  <li>Perfil do egresso e competências esperadas ao final da formação.</li>
  <li>Estrutura curricular completa, com disciplinas obrigatórias e optativas.</li>
  <li>Ementas e bibliografias básicas e complementares de cada componente.</li>
  <li>Metodologia de ensino e sistemática de avaliação da aprendizagem.</li>
  <li>Diretrizes para o Trabalho de Conclusão de Curso (TCC).</li>
  <li>Corpo docente e suas titulações.</li>
  <li>Infraestrutura física, laboratorial e bibliográfica.</li>
</ul>
'''
    write_page("ppc.html", "PPC", body,
               description="Projeto Político-Pedagógico do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_carga_horaria():
    body = '''
<h1 class="page-title">Carga Horária</h1>
<p class="page-subtitle">Distribuição da carga horária total do curso</p>

<p>A carga horária total do curso é de <strong>480 horas</strong>, distribuídas entre disciplinas obrigatórias, optativas e atividades de pesquisa para a elaboração do Trabalho de Conclusão de Curso (TCC).</p>

<div class="table-wrapper">
  <table class="table">
    <thead>
      <tr><th>Componente</th><th>Carga horária</th><th>Observação</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Disciplinas obrigatórias</strong></td><td>360 horas</td><td>Núcleo comum a todos os discentes</td></tr>
      <tr><td><strong>Disciplinas optativas</strong></td><td>90 a 180 horas</td><td>Escolha conforme linha de pesquisa</td></tr>
      <tr><td>Seminário de Pesquisa I — Projeto</td><td>15 horas</td><td>Elaboração do projeto de TCC</td></tr>
      <tr><td>Seminário de Pesquisa II — Defesa ou Entrega</td><td>15 horas</td><td>Apresentação final do TCC</td></tr>
      <tr><th>Total</th><th>480 horas</th><th>—</th></tr>
    </tbody>
  </table>
</div>

<div class="info-box">
  <h4>Trabalho de Conclusão de Curso (TCC)</h4>
  <p>O TCC é desenvolvido ao longo das disciplinas de <strong>Seminário de Pesquisa I e II</strong>, totalizando 30 horas, e representa a culminância da formação do especialista. As diretrizes específicas estão disponíveis na seção de <a href="normativas.html">Normativas</a>.</p>
</div>

<h2>Modalidade e Turno</h2>
<dl class="definition-list">
  <dt>Modalidade</dt><dd>Presencial</dd>
  <dt>Turno</dt><dd>Noturno</dd>
  <dt>Periodicidade</dt><dd>Oferta semestral</dd>
  <dt>Integralização</dt><dd>12 meses</dd>
</dl>
'''
    write_page("carga-horaria.html", "Carga Horária", body,
               description="Distribuição da carga horária do curso (480 horas) — UEAP.")


def build_linhas():
    body = '''
<h1 class="page-title">Linhas de Pesquisa</h1>
<p class="page-subtitle">Eixos de pesquisa e atuação dos docentes e discentes</p>

<p>O curso organiza sua produção acadêmica em <strong>três linhas de pesquisa</strong> que orientam tanto a atuação dos docentes quanto a definição dos temas de TCC dos discentes. Cada linha articula o estado da arte da Engenharia de Produção com os desafios do contexto amazônico e amapaense.</p>

<article class="section" id="linha-1">
  <h2 class="section__title">1. Gestão Estratégica de Operações e Serviços</h2>
  <p>Estuda o planejamento, controle, otimização e melhoria contínua dos processos produtivos e da prestação de serviços. Engloba temas como Lean Manufacturing, Lean Healthcare, Lean Construction, Indústria 4.0/5.0, sistemas de qualidade (ISO 9001), gestão por processos, planejamento e controle da produção (PCP), automação e aplicação de inteligência artificial em ambientes operacionais.</p>
  <p><span class="badge badge-primary">23 trabalhos em andamento</span></p>
</article>

<article class="section" id="linha-2">
  <h2 class="section__title">2. Gestão de Pessoas, Segurança e Sustentabilidade</h2>
  <p>Aborda os fatores humanos, organizacionais e ambientais nos processos produtivos. Inclui pesquisas sobre liderança e desempenho, qualidade de vida no trabalho (QVT), saúde e segurança ocupacional, ergonomia, modelos flexíveis de jornada, produção mais limpa, responsabilidade socioambiental e gestão sustentável de operações.</p>
  <p><span class="badge badge-primary">7 trabalhos em andamento</span></p>
</article>

<article class="section" id="linha-3">
  <h2 class="section__title">3. Análise e Decisão Estratégica-Econômico-Financeira</h2>
  <p>Concentra estudos voltados à tomada de decisão baseada em indicadores de desempenho, viabilidade técnico-econômica, análise de investimentos, modelagem financeira, planejamento estratégico e métodos quantitativos aplicados à gestão de operações e serviços.</p>
  <p><span class="badge badge-primary">3 trabalhos em andamento</span></p>
</article>
'''
    write_page("linhas-pesquisa.html", "Linhas de Pesquisa", body,
               description="Linhas de pesquisa do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_estrutura():
    body = '''
<h1 class="page-title">Estrutura Curricular e Ementas</h1>
<p class="page-subtitle">Componentes curriculares obrigatórios, optativos e atividades de TCC</p>

<p>A estrutura curricular do curso é composta por <strong>disciplinas obrigatórias (360h)</strong>, um conjunto de <strong>disciplinas optativas (90 a 180h)</strong> escolhidas conforme a linha de pesquisa do discente e os <strong>Seminários de Pesquisa I e II (30h)</strong>, dedicados à elaboração e defesa do Trabalho de Conclusão de Curso (TCC).</p>

<div class="info-box">
  <h4>Conteúdo programático completo</h4>
  <p>As ementas detalhadas, com bibliografia básica e complementar de cada componente, estão disponíveis no <a href="ppc.html">Projeto Político-Pedagógico</a> e no portal da UEAP.</p>
  <p><a class="btn btn-ghost btn-sm" href="https://ueap.edu.br" target="_blank" rel="noopener">Consultar no portal da UEAP</a></p>
</div>

<h2>Núcleo Obrigatório</h2>
<div class="accordion">
  <div class="accordion-item">
    <button class="accordion-trigger" type="button" aria-expanded="false">Fundamentos de Gestão de Operações e Serviços</button>
    <div class="accordion-panel">
      <p><strong>Ementa:</strong> Histórico e evolução da gestão de operações; sistemas de produção de bens e serviços; estratégia de operações; gestão por processos; indicadores de desempenho operacional. <em>Bibliografia conforme PPC.</em></p>
    </div>
  </div>
  <div class="accordion-item">
    <button class="accordion-trigger" type="button" aria-expanded="false">Planejamento e Controle da Produção (PCP)</button>
    <div class="accordion-panel">
      <p><strong>Ementa:</strong> Previsão de demanda; planejamento agregado; MPS, MRP e ERP; sequenciamento e programação da produção; controle e acompanhamento; sistemas puxados e empurrados. <em>Bibliografia conforme PPC.</em></p>
    </div>
  </div>
  <div class="accordion-item">
    <button class="accordion-trigger" type="button" aria-expanded="false">Gestão da Qualidade</button>
    <div class="accordion-panel">
      <p><strong>Ementa:</strong> Conceitos e evolução da qualidade; ferramentas básicas e gerenciais da qualidade; sistemas de gestão e normas ISO 9001; auditoria; melhoria contínua e Six Sigma. <em>Bibliografia conforme PPC.</em></p>
    </div>
  </div>
  <div class="accordion-item">
    <button class="accordion-trigger" type="button" aria-expanded="false">Logística e Cadeia de Suprimentos</button>
    <div class="accordion-panel">
      <p><strong>Ementa:</strong> Conceitos de logística e SCM; gestão de estoques; armazenagem; transporte; logística reversa e sustentabilidade; integração e visibilidade da cadeia de suprimentos. <em>Bibliografia conforme PPC.</em></p>
    </div>
  </div>
  <div class="accordion-item">
    <button class="accordion-trigger" type="button" aria-expanded="false">Gestão de Projetos</button>
    <div class="accordion-panel">
      <p><strong>Ementa:</strong> Ciclo de vida do projeto; PMBOK e metodologias ágeis; escopo, tempo, custo, qualidade e riscos; ferramentas e softwares de gerenciamento; estudos de caso aplicados. <em>Bibliografia conforme PPC.</em></p>
    </div>
  </div>
  <div class="accordion-item">
    <button class="accordion-trigger" type="button" aria-expanded="false">Metodologia da Pesquisa Científica</button>
    <div class="accordion-panel">
      <p><strong>Ementa:</strong> Natureza do conhecimento científico; tipos de pesquisa; problema, objetivos e justificativa; revisão bibliográfica; coleta e análise de dados; redação de projeto e artigo. <em>Bibliografia conforme PPC.</em></p>
    </div>
  </div>
  <div class="accordion-item">
    <button class="accordion-trigger" type="button" aria-expanded="false">Estatística Aplicada à Gestão</button>
    <div class="accordion-panel">
      <p><strong>Ementa:</strong> Estatística descritiva; probabilidades; distribuições; inferência estatística; testes de hipóteses; controle estatístico de processos (CEP); regressão aplicada. <em>Bibliografia conforme PPC.</em></p>
    </div>
  </div>
  <div class="accordion-item">
    <button class="accordion-trigger" type="button" aria-expanded="false">Engenharia Econômica e Análise de Investimentos</button>
    <div class="accordion-panel">
      <p><strong>Ementa:</strong> Matemática financeira; fluxo de caixa; métodos de avaliação (VPL, TIR, Payback); análise de sensibilidade e risco; viabilidade econômica de projetos. <em>Bibliografia conforme PPC.</em></p>
    </div>
  </div>
</div>

<h2>Núcleo Optativo</h2>
<p>O discente deve cursar entre <strong>90 e 180 horas</strong> em disciplinas optativas, que aprofundam temas vinculados às três linhas de pesquisa do curso. Exemplos de oferta:</p>
<div class="card-grid">
  <div class="card">
    <span class="card__meta">Linha 1</span>
    <h3 class="card__title">Lean Manufacturing e Lean Office</h3>
    <p class="card__body">Princípios e ferramentas do pensamento enxuto aplicados à indústria e a serviços administrativos.</p>
  </div>
  <div class="card">
    <span class="card__meta">Linha 1</span>
    <h3 class="card__title">Indústria 4.0 e 5.0</h3>
    <p class="card__body">IoT, big data, IA aplicada à manufatura e a transição para sistemas centrados no humano.</p>
  </div>
  <div class="card">
    <span class="card__meta">Linha 2</span>
    <h3 class="card__title">Saúde, Segurança e Ergonomia no Trabalho</h3>
    <p class="card__body">Normas regulamentadoras, análise de riscos, ergonomia e qualidade de vida no trabalho.</p>
  </div>
  <div class="card">
    <span class="card__meta">Linha 2</span>
    <h3 class="card__title">Produção Mais Limpa e Sustentabilidade</h3>
    <p class="card__body">Estratégias de eficiência ambiental e gestão sustentável de operações.</p>
  </div>
  <div class="card">
    <span class="card__meta">Linha 3</span>
    <h3 class="card__title">Pesquisa Operacional</h3>
    <p class="card__body">Programação linear, simulação e métodos quantitativos para tomada de decisão.</p>
  </div>
  <div class="card">
    <span class="card__meta">Linha 3</span>
    <h3 class="card__title">Estratégia e Inteligência Competitiva</h3>
    <p class="card__body">Análise de mercado, posicionamento estratégico e indicadores estratégicos.</p>
  </div>
</div>

<h2>Trabalho de Conclusão de Curso</h2>
<dl class="definition-list">
  <dt>Seminário de Pesquisa I</dt><dd>Projeto de TCC — 15 horas</dd>
  <dt>Seminário de Pesquisa II</dt><dd>Defesa ou entrega — 15 horas</dd>
</dl>
'''
    write_page("estrutura-curricular.html", "Estrutura Curricular", body,
               description="Estrutura curricular, ementas e disciplinas do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_calendario():
    body = '''
<h1 class="page-title">Calendário Acadêmico</h1>
<p class="page-subtitle">Cronograma do semestre vigente</p>

<div class="info-box info-box--warning">
  <h4>Calendário em atualização</h4>
  <p>O calendário oficial do semestre é divulgado pela Coordenação do Curso e pela Divisão de Pós-Graduação da UEAP. Esta página será atualizada com as datas confirmadas.</p>
</div>

<h2>Marcos típicos do semestre</h2>
<div class="table-wrapper">
  <table class="table table--striped">
    <thead><tr><th>Período</th><th>Atividade</th></tr></thead>
    <tbody>
      <tr><td>Início do semestre</td><td>Aula inaugural e apresentação do cronograma</td></tr>
      <tr><td>Mês 1 a 8</td><td>Disciplinas obrigatórias e optativas</td></tr>
      <tr><td>Mês 6</td><td>Seminário de Pesquisa I — Apresentação dos projetos de TCC</td></tr>
      <tr><td>Mês 9 a 11</td><td>Desenvolvimento do TCC sob orientação</td></tr>
      <tr><td>Mês 12</td><td>Seminário de Pesquisa II — Defesa do TCC</td></tr>
      <tr><td>Encerramento</td><td>Solenidade de conclusão e entrega de certificados</td></tr>
    </tbody>
  </table>
</div>

<p class="text-muted"><em>Atualizado conforme calendário oficial da Pró-Reitoria de Pós-Graduação da UEAP.</em></p>
'''
    write_page("calendario.html", "Calendário", body,
               description="Calendário acadêmico do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_coordenacao():
    body = f'''
<h1 class="page-title">Coordenação do Curso</h1>
<p class="page-subtitle">Equipe responsável pela gestão acadêmica</p>

<div class="card" style="max-width: 720px;">
  <div style="display: flex; align-items: center; gap: 1.5rem; flex-wrap: wrap;">
    <div style="width: 110px; height: 110px; border-radius: 50%; background: linear-gradient(135deg, var(--color-primary), var(--color-primary-light)); color: #fff; display: grid; place-items: center; font-size: 2.2rem; font-weight: 700; flex-shrink: 0;">ER</div>
    <div style="flex: 1; min-width: 240px;">
      <h2 style="margin-bottom: .25rem;">Me. Eric Gabriel Oliveira Rodrigues</h2>
      <p class="text-muted" style="margin-bottom: .75rem;"><strong>Coordenador do Curso</strong></p>
      <dl class="definition-list" style="margin: 0;">
        <dt>Regime</dt><dd>40 horas com Dedicação Exclusiva</dd>
        <dt>Titulação</dt><dd>Mestre</dd>
        <dt>E-mail</dt><dd><a href="mailto:egos@ueap.edu.br">egos@ueap.edu.br</a></dd>
        <dt>Instagram</dt><dd><a href="https://instagram.com/prof.ericrodrigues" target="_blank" rel="noopener">@prof.ericrodrigues</a></dd>
      </dl>
      <div style="margin-top: 1rem; display: flex; gap: .5rem; flex-wrap: wrap;">
        <a class="btn btn-ghost btn-sm" href="http://lattes.cnpq.br/7184563968194261" target="_blank" rel="noopener">Currículo Lattes {ICON_EXTERNAL}</a>
        <a class="btn btn-ghost btn-sm" href="https://sigaa.ueap.edu.br/sigaa/public/docente/portal.jsf?siape=994226201" target="_blank" rel="noopener">Página SIGAA {ICON_EXTERNAL}</a>
      </div>
    </div>
  </div>
</div>

<h2 class="mt-6">Atribuições da Coordenação</h2>
<ul>
  <li>Gestão acadêmica e administrativa do curso, incluindo planejamento de oferta de turmas e distribuição docente.</li>
  <li>Articulação com a Divisão de Pós-Graduação, com a Coordenação do Curso de Engenharia de Produção e com a UEAP.</li>
  <li>Acompanhamento do desempenho dos discentes e mediação de demandas.</li>
  <li>Coordenação dos processos de seleção, matrícula, defesa de TCC e emissão de certificados.</li>
  <li>Organização do colegiado do curso e de eventos acadêmicos.</li>
  <li>Atendimento à comunidade interna e externa.</li>
</ul>

<div class="info-box">
  <h4>Atendimento ao público</h4>
  <p>Para questões acadêmicas, encaminhe sua demanda preferencialmente por <a href="mailto:egos@ueap.edu.br">e-mail institucional</a>. Para atendimento presencial, agende horário com a Coordenação.</p>
</div>
'''
    write_page("coordenacao.html", "Coordenação", body,
               description="Coordenação do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_docentes():
    cards = []
    for nome, titulacao, iniciais, lattes, sigaa in DOCENTES:
        cards.append(f'''
        <article class="teacher-card">
          <div class="teacher-card__avatar">
            <div class="teacher-card__initials" aria-hidden="true">{html.escape(iniciais)}</div>
          </div>
          <div class="teacher-card__body">
            <h3 class="teacher-card__name">{html.escape(nome)}</h3>
            <p class="teacher-card__title">{html.escape(titulacao)}</p>
            <div class="teacher-card__links">
              <a href="{lattes}" target="_blank" rel="noopener" aria-label="Currículo Lattes de {html.escape(nome)}">Lattes</a>
              <a href="{sigaa}" target="_blank" rel="noopener" aria-label="Página SIGAA de {html.escape(nome)}">SIGAA</a>
            </div>
          </div>
        </article>''')
    body = f'''
<h1 class="page-title">Corpo Docente</h1>
<p class="page-subtitle">Professores titulados que compõem o curso</p>

<p>O corpo docente do curso é formado por <strong>doutores, mestres e especialistas</strong> com atuação em pesquisa, ensino e extensão na área da Engenharia de Produção e da Gestão de Operações e Serviços. Conheça abaixo cada professor e acesse seus currículos completos.</p>

<div class="stats-grid" style="margin-bottom: 2rem;">
  <div class="stat"><span class="stat__value">{sum(1 for d in DOCENTES if d[1].startswith("Doutor"))}</span><span class="stat__label">Doutores(as)</span></div>
  <div class="stat"><span class="stat__value">{sum(1 for d in DOCENTES if d[1] == "Mestre")}</span><span class="stat__label">Mestres</span></div>
  <div class="stat"><span class="stat__value">{sum(1 for d in DOCENTES if d[1] == "Especialista")}</span><span class="stat__label">Especialistas</span></div>
  <div class="stat"><span class="stat__value">{len(DOCENTES)}</span><span class="stat__label">Total</span></div>
</div>

<div class="card-grid" style="grid-template-columns: repeat(auto-fill, minmax(min(100%, 230px), 1fr));">
{''.join(cards)}
</div>

<div class="info-box mt-6">
  <h4>Sobre os currículos</h4>
  <p>O <strong>Currículo Lattes</strong> mantido pelo CNPq apresenta a trajetória acadêmica e profissional completa de cada docente. A <strong>página SIGAA</strong> reúne disciplinas ministradas, projetos vinculados e horários de atendimento institucional.</p>
</div>
'''
    write_page("docentes.html", "Corpo Docente", body,
               description="Corpo docente do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_alunos():
    # Coletar dados únicos para filtros
    linhas = sorted({a[4] for a in ALUNOS})
    orientadores = sorted({a[2] for a in ALUNOS})

    rows = []
    for nome, formacao, orientador, coorientador, linha, titulo in ALUNOS:
        rows.append(f'''
        <tr data-linha="{html.escape(linha)}" data-orientador="{html.escape(orientador)}">
          <td><strong>{html.escape(nome)}</strong></td>
          <td>{html.escape(formacao)}</td>
          <td>{html.escape(orientador.title())}{f"<br><small class='text-muted'>Coorientação: {html.escape(coorientador.title())}</small>" if coorientador != "—" else ""}</td>
          <td>{html.escape(linha)}</td>
          <td>{html.escape(titulo)}</td>
        </tr>''')

    linha_options = "".join(f'<option value="{html.escape(l)}">{html.escape(l)}</option>' for l in linhas)
    orientador_options = "".join(f'<option value="{html.escape(o)}">{html.escape(o.title())}</option>' for o in orientadores)

    body = f'''
<h1 class="page-title">Discentes Ativos</h1>
<p class="page-subtitle">Estudantes matriculados na turma atual</p>

<p>O curso conta atualmente com <strong>{len(ALUNOS)} discentes ativos</strong>, oriundos de diversas áreas de formação e desenvolvendo trabalhos de conclusão alinhados às três linhas de pesquisa do programa.</p>

<div class="filter-bar">
  <input type="search" placeholder="Buscar por nome, título ou formação…" data-filter-target="#alunos-table" aria-label="Buscar discentes">
  <select data-filter-linha aria-label="Filtrar por linha de pesquisa">
    <option value="">Todas as linhas</option>
    {linha_options}
  </select>
  <select data-filter-orientador aria-label="Filtrar por orientador">
    <option value="">Todos os orientadores</option>
    {orientador_options}
  </select>
  <span class="text-muted" style="font-size: var(--fs-xs);"><strong data-filter-count>{len(ALUNOS)}</strong> resultado(s)</span>
</div>

<div class="table-wrapper">
  <table class="table table--striped" id="alunos-table">
    <thead>
      <tr>
        <th style="min-width: 180px;">Nome</th>
        <th style="min-width: 140px;">Formação</th>
        <th style="min-width: 200px;">Orientação</th>
        <th style="min-width: 180px;">Linha de Pesquisa</th>
        <th style="min-width: 320px;">Título do Trabalho</th>
      </tr>
    </thead>
    <tbody>
      {''.join(rows)}
    </tbody>
  </table>
</div>

<p class="text-muted text-center" style="margin-top: 2rem;"><em>Lista atualizada com base nos registros do colegiado do curso.</em></p>
'''
    write_page("alunos.html", "Discentes", body,
               description=f"Discentes ativos ({len(ALUNOS)}) do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_normativas():
    body = f'''
<h1 class="page-title">Resoluções, Regimentos e Normativas</h1>
<p class="page-subtitle">Documentos oficiais que regulam o curso</p>

<p>Os documentos abaixo orientam o funcionamento do curso, definem direitos e deveres da comunidade acadêmica e estabelecem os procedimentos para o desenvolvimento e a defesa do Trabalho de Conclusão de Curso (TCC).</p>

<div class="card-grid">
  <article class="card">
    <span class="card__meta">Documento 01</span>
    <h3 class="card__title">Regimento Interno do Curso</h3>
    <p class="card__body">Estabelece a organização, as competências e os procedimentos internos da Coordenação e do Colegiado do curso.</p>
    <div class="card__footer">
      <a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a>
    </div>
  </article>
  <article class="card">
    <span class="card__meta">Documento 02</span>
    <h3 class="card__title">Normativas do Curso</h3>
    <p class="card__body">Conjunto de normas complementares relacionadas a matrícula, trancamento, frequência, avaliação e demais procedimentos acadêmicos.</p>
    <div class="card__footer">
      <a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a>
    </div>
  </article>
  <article class="card">
    <span class="card__meta">Documento 03</span>
    <h3 class="card__title">Diretrizes Gerais do TCC</h3>
    <p class="card__body">Orientações para a elaboração, formatação, depósito e defesa do Trabalho de Conclusão de Curso.</p>
    <div class="card__footer">
      <a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a>
    </div>
  </article>
</div>

<div class="info-box info-box--warning">
  <h4>Documentos institucionais da UEAP</h4>
  <p>Resoluções e normativas da Pró-Reitoria de Pós-Graduação aplicáveis aos cursos de especialização <em>lato sensu</em> também regem este curso. Consulte o portal da UEAP para acessá-las.</p>
  <p><a class="btn btn-ghost btn-sm" href="https://ueap.edu.br" target="_blank" rel="noopener">Portal UEAP {ICON_EXTERNAL}</a></p>
</div>
'''
    write_page("normativas.html", "Normativas", body,
               description="Resoluções, regimentos e normativas do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_atas():
    body = f'''
<h1 class="page-title">Atas de Reunião do Colegiado</h1>
<p class="page-subtitle">Registros das deliberações do colegiado do curso</p>

<p>O Colegiado do Curso reúne-se periodicamente para deliberar sobre questões acadêmicas, administrativas e pedagógicas. As atas das reuniões são públicas e ficam disponíveis para consulta da comunidade acadêmica.</p>

<div class="table-wrapper">
  <table class="table">
    <thead>
      <tr><th>Ata</th><th>Data</th><th>Pauta resumida</th><th>Documento</th></tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Ata 01</strong></td>
        <td>—</td>
        <td>Reunião inaugural do colegiado, deliberações iniciais sobre estrutura curricular, calendário acadêmico e atribuições de orientação.</td>
        <td><a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a></td>
      </tr>
    </tbody>
  </table>
</div>

<div class="info-box">
  <h4>Composição do Colegiado</h4>
  <p>O colegiado é composto pelo coordenador do curso, por representantes do corpo docente e por representação discente, conforme estabelecido no Regimento Interno do curso.</p>
</div>
'''
    write_page("atas.html", "Atas", body,
               description="Atas de reunião do colegiado do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_requerimentos():
    body = f'''
<h1 class="page-title">Requerimentos e Formulários</h1>
<p class="page-subtitle">Solicitações administrativas e acadêmicas</p>

<p>Os formulários abaixo são utilizados para solicitações acadêmicas e administrativas. Após preenchimento, os requerimentos devem ser encaminhados pelo SIGAA ou diretamente à Coordenação do Curso, conforme orientação específica.</p>

<div class="card-grid">
  <article class="card">
    <span class="card__meta">Acadêmico</span>
    <h3 class="card__title">Solicitação de Matrícula em Disciplina</h3>
    <p class="card__body">Para matrícula em disciplinas obrigatórias e optativas a cada semestre.</p>
    <div class="card__footer"><a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a></div>
  </article>
  <article class="card">
    <span class="card__meta">Acadêmico</span>
    <h3 class="card__title">Trancamento de Matrícula</h3>
    <p class="card__body">Solicitação formal de trancamento total ou parcial das atividades acadêmicas.</p>
    <div class="card__footer"><a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a></div>
  </article>
  <article class="card">
    <span class="card__meta">TCC</span>
    <h3 class="card__title">Indicação de Orientador(a)</h3>
    <p class="card__body">Formulário para formalização do orientador e do tema do TCC.</p>
    <div class="card__footer"><a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a></div>
  </article>
  <article class="card">
    <span class="card__meta">TCC</span>
    <h3 class="card__title">Solicitação de Banca de Defesa</h3>
    <p class="card__body">Pedido para constituição da banca examinadora e agendamento da defesa do TCC.</p>
    <div class="card__footer"><a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a></div>
  </article>
  <article class="card">
    <span class="card__meta">TCC</span>
    <h3 class="card__title">Termo de Depósito do TCC Final</h3>
    <p class="card__body">Documento obrigatório para depósito da versão definitiva do TCC após a defesa.</p>
    <div class="card__footer"><a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a></div>
  </article>
  <article class="card">
    <span class="card__meta">Administrativo</span>
    <h3 class="card__title">Declarações e Certificados</h3>
    <p class="card__body">Solicitação de declarações de matrícula, conclusão e segunda via de certificado.</p>
    <div class="card__footer"><a class="btn btn-ghost btn-sm" href="#" aria-disabled="true">Em breve {ICON_FILE}</a></div>
  </article>
</div>

<div class="info-box">
  <h4>Como protocolar</h4>
  <p>1. Baixe e preencha o formulário correspondente. <br> 2. Envie pelo SIGAA (módulo "Requerimentos") ou para o e-mail <a href="mailto:egos@ueap.edu.br">egos@ueap.edu.br</a>. <br> 3. Aguarde retorno em até <strong>5 dias úteis</strong>.</p>
</div>
'''
    write_page("requerimentos.html", "Requerimentos", body,
               description="Requerimentos e formulários do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_laboratorios():
    body = f'''
<h1 class="page-title">Infraestrutura e Laboratórios</h1>
<p class="page-subtitle">Espaços de ensino, pesquisa e extensão disponíveis para o curso</p>

<p>O curso utiliza a infraestrutura física e laboratorial do <strong>curso de Engenharia de Produção da UEAP</strong>, contando com salas de aula, laboratórios de informática, salas de pesquisa, biblioteca e demais espaços institucionais. Os laboratórios oferecem suporte às disciplinas teóricas e práticas, bem como ao desenvolvimento dos Trabalhos de Conclusão de Curso.</p>

<div class="card-grid">
  <article class="card">
    <span class="card__meta">Laboratório</span>
    <h3 class="card__title">Laboratório de Informática</h3>
    <p class="card__body">Computadores com softwares de simulação, planilhas eletrônicas e ferramentas estatísticas para apoio às disciplinas quantitativas.</p>
  </article>
  <article class="card">
    <span class="card__meta">Laboratório</span>
    <h3 class="card__title">Laboratório de Engenharia de Métodos</h3>
    <p class="card__body">Espaço dedicado ao estudo de tempos, movimentos, ergonomia e análise de processos produtivos.</p>
  </article>
  <article class="card">
    <span class="card__meta">Laboratório</span>
    <h3 class="card__title">Laboratório de Pesquisa em Gestão</h3>
    <p class="card__body">Espaço de estudo individual e coletivo, voltado ao desenvolvimento de pesquisas e elaboração de TCCs.</p>
  </article>
  <article class="card">
    <span class="card__meta">Espaço</span>
    <h3 class="card__title">Biblioteca Central da UEAP</h3>
    <p class="card__body">Acervo físico e digital com acesso ao Portal de Periódicos da CAPES e bases de dados nacionais e internacionais.</p>
  </article>
</div>

<div class="info-box">
  <h4>Atualização da página</h4>
  <p>A relação completa dos laboratórios e equipamentos está sendo consolidada em parceria com a coordenação do curso de Engenharia de Produção. Para informações atualizadas, consulte o portal da UEAP.</p>
  <p><a class="btn btn-ghost btn-sm" href="https://ueap.edu.br/pagina/engenharia-de-produ-o-laborat-rios-do-curso.html" target="_blank" rel="noopener">Laboratórios — Eng. de Produção {ICON_EXTERNAL}</a></p>
</div>
'''
    write_page("laboratorios.html", "Infraestrutura", body,
               description="Infraestrutura e laboratórios do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_eventos():
    body = '''
<h1 class="page-title">Eventos</h1>
<p class="page-subtitle">Seminários, palestras, defesas e atividades acadêmicas</p>

<p>O curso promove regularmente eventos acadêmicos voltados à integração entre discentes, docentes e profissionais do mercado. Acompanhe a agenda e as edições anteriores.</p>

<h2>Próximos Eventos</h2>
<div class="info-box info-box--warning">
  <h4>Agenda em consolidação</h4>
  <p>Os próximos eventos do semestre serão divulgados em breve. Acompanhe esta página e o Instagram do coordenador (<a href="https://instagram.com/prof.ericrodrigues" target="_blank" rel="noopener">@prof.ericrodrigues</a>) para novidades.</p>
</div>

<h2 class="mt-6">Tipos de Eventos do Curso</h2>
<div class="card-grid">
  <article class="card">
    <span class="card__meta">Seminários</span>
    <h3 class="card__title">Seminários de Pesquisa</h3>
    <p class="card__body">Apresentações dos projetos e trabalhos de conclusão dos discentes, integrando os Seminários de Pesquisa I e II do curso.</p>
  </article>
  <article class="card">
    <span class="card__meta">Palestras</span>
    <h3 class="card__title">Palestras com Profissionais do Mercado</h3>
    <p class="card__body">Encontros com gestores e especialistas atuantes nos setores produtivos do Amapá, abordando casos reais de gestão de operações e serviços.</p>
  </article>
  <article class="card">
    <span class="card__meta">Workshops</span>
    <h3 class="card__title">Workshops Técnicos</h3>
    <p class="card__body">Atividades práticas em ferramentas e metodologias como Lean, Six Sigma, BIM, IA aplicada à gestão e análise de dados.</p>
  </article>
  <article class="card">
    <span class="card__meta">Defesas</span>
    <h3 class="card__title">Defesas Públicas de TCC</h3>
    <p class="card__body">Apresentações finais dos trabalhos de conclusão dos especialistas em formação. Abertas à comunidade.</p>
  </article>
</div>
'''
    write_page("eventos.html", "Eventos", body,
               description="Eventos, seminários e palestras do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


def build_contato():
    body = f'''
<h1 class="page-title">Contato</h1>
<p class="page-subtitle">Canais oficiais para comunicação com a Coordenação</p>

<div class="card-grid" style="grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr));">
  <article class="card">
    <span class="card__meta">E-mail Institucional</span>
    <h3 class="card__title">egos@ueap.edu.br</h3>
    <p class="card__body">Canal oficial e prioritário para todas as solicitações acadêmicas, administrativas e dúvidas sobre o curso.</p>
    <div class="card__footer">
      <a class="btn btn-primary btn-sm" href="mailto:egos@ueap.edu.br">Enviar e-mail {ICON_MAIL}</a>
    </div>
  </article>

  <article class="card">
    <span class="card__meta">Coordenação</span>
    <h3 class="card__title">Me. Eric Gabriel O. Rodrigues</h3>
    <p class="card__body">Coordenador do Curso — atendimento mediante agendamento prévio.</p>
    <div class="card__footer">
      <a class="btn btn-ghost btn-sm" href="https://instagram.com/prof.ericrodrigues" target="_blank" rel="noopener">@prof.ericrodrigues {ICON_INSTAGRAM}</a>
    </div>
  </article>

  <article class="card">
    <span class="card__meta">Endereço</span>
    <h3 class="card__title">Universidade do Estado do Amapá</h3>
    <p class="card__body">Av. Presidente Vargas, 650 — Centro<br>Macapá/AP — CEP 68900-070</p>
    <div class="card__footer">
      <a class="btn btn-ghost btn-sm" href="https://ueap.edu.br" target="_blank" rel="noopener">Portal UEAP {ICON_EXTERNAL}</a>
    </div>
  </article>
</div>

<h2 class="mt-6">Outros Canais</h2>
<dl class="definition-list">
  <dt>Pró-Reitoria de Pós-Graduação</dt><dd>Procedimentos de seleção, matrícula e emissão de certificados</dd>
  <dt>Coordenação de Engenharia de Produção</dt><dd>Curso de graduação ao qual o programa está vinculado</dd>
  <dt>Divisão de Pós-Graduação</dt><dd>Editais de seleção e demais procedimentos institucionais</dd>
  <dt>SIGAA UEAP</dt><dd><a href="https://sigaa.ueap.edu.br" target="_blank" rel="noopener">sigaa.ueap.edu.br</a> — sistema acadêmico oficial</dd>
</dl>

<div class="info-box">
  <h4>Tempo de resposta</h4>
  <p>As solicitações enviadas pelo e-mail institucional são respondidas em até <strong>5 dias úteis</strong>. Para situações urgentes, indique no assunto da mensagem.</p>
</div>
'''
    write_page("contato.html", "Contato", body,
               description="Canais oficiais de contato do curso de Pós-Graduação em Gestão de Operações e Serviços da UEAP.")


# =========================================================
# RUNNER
# =========================================================
def main():
    print("Gerando site GOS UEAP…")
    build_index()
    build_apresentacao()
    build_objetivos()
    build_ppc()
    build_carga_horaria()
    build_linhas()
    build_estrutura()
    build_calendario()
    build_coordenacao()
    build_docentes()
    build_alunos()
    build_normativas()
    build_atas()
    build_requerimentos()
    build_laboratorios()
    build_eventos()
    build_contato()
    print("\nConcluído!")


if __name__ == "__main__":
    main()
