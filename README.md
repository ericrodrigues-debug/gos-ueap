# Site da Pós-Graduação em Gestão de Operações e Serviços — UEAP

Site institucional estático do curso de Pós-Graduação Lato Sensu em Gestão de Operações e Serviços da UEAP.

## Stack
- HTML5 semântico
- CSS3 moderno (custom properties, grid, flex, clamp), mobile-first
- JavaScript vanilla (sem dependências externas)
- Fonte: Google Fonts (Inter)

## Estrutura

```
gos-ueap/
├── index.html              # Página inicial (hero + destaques + avisos)
├── apresentacao.html       # Apresentação institucional do curso
├── objetivos.html          # Objetivos geral e específicos
├── ppc.html                # Projeto Político-Pedagógico
├── estrutura-curricular.html
├── carga-horaria.html
├── linhas-pesquisa.html
├── calendario.html
├── coordenacao.html
├── docentes.html           # 13 docentes (cards com Lattes/SIGAA)
├── alunos.html             # 33 discentes ativos com filtros
├── normativas.html         # Regimentos e normativas
├── atas.html               # Atas do colegiado
├── requerimentos.html      # Formulários
├── laboratorios.html       # Infraestrutura
├── eventos.html            # Eventos e agenda
├── contato.html            # Canais de contato
├── assets/
│   ├── css/styles.css      # Folha de estilos única (~25 KB)
│   ├── js/scripts.js       # Scripts essenciais (~5 KB)
│   └── img/                # Para futuras fotos/logos
├── build.py                # Gerador estático (regenera todas as páginas)
└── README.md
```

## Como publicar

O site é 100% estático — basta hospedar o diretório em qualquer servidor web (Apache, Nginx, GitHub Pages, Netlify, hospedagem da UEAP).

### Visualização local

```bash
cd gos-ueap
python3 -m http.server 8080
# Abrir http://localhost:8080 no navegador
```

## Como atualizar conteúdo

### Editar uma página específica
Abra o arquivo `.html` correspondente e edite diretamente — todos os arquivos são standalone e auto-suficientes.

### Regenerar todas as páginas a partir do `build.py`
Se você editou listas de docentes, alunos, menu ou componentes compartilhados (header, sidebar, footer) dentro do `build.py`, rode:

```bash
python3 build.py
```

O script regenera todas as 17 páginas reaproveitando o cabeçalho, a barra lateral institucional e o rodapé.

### Atualizar lista de alunos
Edite a lista `ALUNOS` no topo do `build.py` (estrutura: nome, formação, orientador, coorientador, linha de pesquisa, título do TCC) e rode `python3 build.py` novamente.

### Atualizar corpo docente
Edite a lista `DOCENTES` no topo do `build.py` e rode novamente.

### Adicionar item ao menu
Edite a lista `NAV` no `build.py` e rode novamente — o menu é gerado em todas as páginas.

## Paleta institucional

- Azul UEAP: `#003D7A` (primary)
- Azul escuro: `#002855`
- Azul claro: `#0056A6`
- Dourado/amarelo: `#F4B400` (accent)
- Cinza institucional: `#F5F7FA`

Para alterar a paleta, edite as variáveis CSS em `assets/css/styles.css` (bloco `:root`).

## Acessibilidade

- Skip-link para conteúdo principal
- Navegação por teclado completa
- ARIA labels em controles interativos
- Contraste WCAG AA
- Suporte a `prefers-reduced-motion`

## Responsividade

Mobile-first com breakpoints em 640px, 768px e 1024px. Em mobile, o menu vira um drawer lateral (hamburger). Em desktop (≥1024px), menu horizontal com submenus dropdown.

## Observações

- Os links para PDFs (regimentos, atas, formulários) estão como placeholder com `aria-disabled="true"` — substituir pelos arquivos reais quando disponíveis.
- A seção de Calendário Acadêmico contém marcos típicos genéricos — atualizar com datas oficiais a cada semestre.
- A página de Laboratórios contém uma estrutura genérica baseada na página da Engenharia de Produção da UEAP — atualizar conforme infraestrutura específica do curso.

---

**Coordenação:** Me. Eric Gabriel Oliveira Rodrigues — egos@ueap.edu.br
