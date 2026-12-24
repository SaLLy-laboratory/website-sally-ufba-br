# Site do SaLLy / SaLLy website

Site do **Statistical Learning Laboratory (SaLLy)**, Universidade Federal da Bahia, feito com [Quarto](https://quarto.org).
Website of the **Statistical Learning Laboratory (SaLLy)**, Federal University of Bahia, built with [Quarto](https://quarto.org).

- Português na raiz do site (`/`), inglês em `/en/`. Cada página existe nas duas línguas, **com o mesmo nome de arquivo**.
- Portuguese at the site root (`/`), English under `/en/`. Every page exists in both languages **with the same file name**.

---

## Português

### Gerar o site no seu computador

1. Instale o [Quarto](https://quarto.org/docs/get-started/) (testado com a versão 1.11). Não é preciso R nem Python.
2. Abra um terminal na pasta do site e rode, nesta ordem:

```bash
quarto render --profile pt
quarto render --profile en --no-clean
```

O site completo fica na pasta `_site/`. Para ver no navegador: `python -m http.server -d _site 8000` e abra <http://localhost:8000>.
Para editar só o português com atualização automática: `quarto preview --profile pt`.

### Onde está cada coisa

| Pasta ou arquivo | O que contém |
|---|---|
| `index.qmd`, `people.qmd`, `research/`, `news/`, `events/`... | Páginas em português |
| `en/` | As mesmas páginas em inglês |
| `data/people.yml` | **Todas as pessoas** (as duas línguas). A página Pessoas, as equipes de cada área e os números da página inicial vêm daqui |
| `data/publications.yml` | **Todas as publicações**. A página Publicações, as listas de cada área e o gráfico da página inicial vêm daqui |
| `data/news.yml` | **Todas as notícias** (as duas línguas). A página Notícias e as notícias da página inicial vêm daqui |
| `_quarto-pt.yml`, `_quarto-en.yml` | Menus, rodapé e língua de cada versão |
| `_quarto.yml` | Configurações comuns |
| `_templates/` | Modelos (EJS) que transformam os arquivos de dados em páginas |
| `assets/` | Estilo (`styles.scss`), fontes, fotos (`img/people/`, 360×360 px), logotipos e PDFs |
| `tools/` | `lang-merge.ts` (junta a busca das duas línguas, roda sozinho) e `bib2yaml.py` |

### Tarefas comuns

**Adicionar ou atualizar uma pessoa.** Edite `data/people.yml`. Copie um registro parecido e mude os campos. `group` define a seção (director, leader, postdoc, phd, msc, undergrad, collaborator, alumni); `themes` define em quais áreas de pesquisa a pessoa aparece (forecasting, ml, deeplearning, genai, bigdata, spatiotemporal, genetics, sports); `leads` lista as áreas que a pessoa coordena e aparece na página de pessoas. As biografias (`bio_pt`, `bio_en`) trazem só cargo, instituição e interesses de pesquisa, sem detalhes de artigos, projetos ou trabalhos de conclusão. Quem termina o curso passa a colaborador; a seção de ex-membros (alumni) fica com quem já estava nela no site antigo e mostra só o nome, com link para o Lattes ou para um site pessoal (`links: {lattes: ...}` ou `links: {website: ...}`). Ponha a foto (quadrada, 360×360 px, JPG) em `assets/img/people/` e o nome do arquivo em `photo`. Sem foto, o site mostra as iniciais. O campo `origin` (código de duas letras do país de origem, ou uma lista como `[CU, BR]`) mostra uma bandeira ao lado do nome; os arquivos das bandeiras ficam em `assets/img/flags/` (do pacote flag-icons, licença MIT). Para um país novo, copie o SVG de `flags/4x3/` do flag-icons para essa pasta. Quando alguém sair do grupo, mude `group` para `alumni`. Se não houver mais pós-doutorandos, a seção mostra o convite para a chamada aberta (edite o texto em `people.qmd`).

**Publicar uma notícia.** Acrescente um item no início de `data/news.yml`, com `date`, `type` (pub, award, talk, course, visit, team, event, project ou role), o texto em português (`pt`) e em inglês (`en`). O texto aceita Markdown, por exemplo *itálico* e [links](https://...). A página Notícias tem botões para filtrar por ano e por assunto; um link como `news/index.html#2025` abre a lista já filtrada pelo ano. A página inicial mostra as 6 notícias mais recentes. Para uma notícia com texto longo e fotos, crie também uma página em `news/posts/AAAA-MM-DD-assunto/index.qmd` e em `en/news/posts/` (copie uma existente) e ponha o caminho em `link` (por exemplo `news/posts/2026-12-02-josue-afrimedlink/index.html`). A lista começou com as notícias do site do Paulo (reescritas na terceira pessoa), as notícias do SaLLy e o que encontramos no LinkedIn. Artigos só entram nas notícias se estiverem na lista de publicações do SaLLy.

**Adicionar um evento.** Crie `events/nome-do-evento.qmd` e `en/events/nome-do-evento.qmd` (copie `sally-day-2025.qmd`). Ponha PDFs em `assets/docs/` e fotos em `assets/img/events/`.

**Atualizar as publicações.** Edite `data/publications.yml`, ou exporte um `.bib` do Google Scholar/Zotero e rode `python tools/bib2yaml.py exportacao.bib data/publications.yml > novo.yml` (mantém as áreas já marcadas). Confira as áreas (`themes`) e substitua o arquivo. A lista contém só os trabalhos do perfil do SaLLy no Google Scholar (conferido em 21 de dezembro de 2026), com o ano que o Scholar mostra; quando o trabalho tem registro no Crossref, o DOI foi mantido, e os demais (marcados com `source: scholar`) levam a uma busca no Scholar. A página de publicações tem botões para filtrar por ano e por área; um link como `publications.html#2025` abre a lista já filtrada pelo ano. Trabalhos sem área ficam em "Outras áreas". **O site mostra só artigos em periódicos indexados no JCR (fator de impacto) ou no SCImago (Scopus), e sempre os do Brazilian Journal of Biometrics.** Os demais registros (anais, livros, capítulos e periódicos não indexados) ficam no arquivo com `show: false` e não aparecem; para mostrar um trabalho, apague essa linha. A indexação no SCImago foi conferida em scimagojr.com em dezembro de 2026. Não foram encontrados no SCImago, e por isso estão escondidos: Media Statistika, Journal of the Nigerian Mathematical Society, KnE Life Sciences e o periódico que aparece no Scholar como "Int. J. Innov. Stud." (identidade incerta). O Journal of Information Systems Engineering & Management e o Frontiers in Health Informatics saíram do Scopus em 2024; só os artigos até 2024 aparecem. O artigo sobre PM2.5 em Minas Gerais está num periódico novo da Taylor & Francis (Journal of Applied Statistics: Environmental Statistics and Data Science), ainda sem indexação. Como o dono do perfil pode exportar o perfil inteiro do Scholar em BibTeX, esse é o caminho mais simples para atualizar e trazer os DOIs.

**Logotipo.** O logotipo é um cérebro: a metade esquerda é uma rede neural (*learning*) e a direita são distribuições empilhadas nas cores viridis (*statistical*). As letras do SaLLy são um desenho próprio, e o nome completo usa a fonte Golos Text, já convertida em desenho. Os arquivos estão em `assets/img/brand/`: `logo-sally.svg` (horizontal, com o nome do laboratório), `logo-sally-square.svg` (quadrado), `logo-sally-short.svg` (símbolo e SaLLy, usado no menu), `logo-sally-icon.svg` (ícone para tamanhos pequenos), `favicon.svg` e `favicon.png`, e `logo-sally-share.png` (imagem que aparece ao compartilhar o link); as versões `-dark` são para fundos escuros. A página Contato mostra e oferece para download `SaLLy-logo-retangular.png` e `SaLLy-logo-quadrado.png`, com fundo branco (assim o logo continua legível quando o celular escurece o site). O pacote completo do logotipo (SVG e PNG em todas as versões) fica com a coordenação do SaLLy. Os arquivos antigos estão em `assets/brand-original/`.

**Parceiros.** Os logotipos das instituições parceiras ficam na página inicial e na página Contato (bloco `::: {.logos}`), com os arquivos em `assets/img/brand/`. Cada logotipo é um link para o site da instituição (`[![](logo.png){alt="Nome"}](https://site)`); edite as duas páginas, em português e em inglês. Hoje são as universidades com acordo de cooperação (UNS e UII, na Indonésia, e MSU-IIT, Caraga State University e Surigao del Norte State University, nas Filipinas) e a PPV Consultoria.

**Mudar o menu.** Edite `_quarto-pt.yml` e `_quarto-en.yml` (os dois!). O menu não tem submenus. Os ícones no alto de todas as páginas (e-mail, Google Scholar, LinkedIn, Instagram e GitHub) estão em `tools:`. O contato fica na página Contato (`about.qmd`), que também apresenta o SaLLy; os prêmios têm uma aba própria (`awards.qmd`); os materiais de cursos e palestras estão na página Formação. As antigas `contact.html` e `software.html` redirecionam para essas páginas. Links para outros sites e para PDFs abrem numa nova aba (script em `assets/lang-switch.html`).

**Nova área de pesquisa.** Crie `research/<area>.qmd` e `en/research/<area>.qmd` (copie `genetics.qmd`), acrescente a chave nos mapas `TH` de `_templates/people.ejs`, `director.ejs` e `publications.ejs`, a cor em `$themes` de `assets/styles.scss`, e a linha em `research/index.qmd` e na página inicial.

**Campos `check:`** em `data/people.yml` são notas para os editores e **não aparecem no site**. Apague cada um depois de conferir.

### Publicar

- **GitHub Pages (recomendado):** o arquivo `.github/workflows/publish.yml` gera e publica o site a cada `push` na branch `main`. No GitHub: *Settings > Pages > Source: GitHub Actions*. Para usar `sally.ufba.br`, peça à STI/UFBA um registro DNS CNAME apontando para o GitHub Pages e configure o domínio em *Settings > Pages*.
- **Servidor da UFBA:** gere o site como acima e copie o conteúdo de `_site/` para o servidor.

---

## English

### Build the site on your computer

1. Install [Quarto](https://quarto.org/docs/get-started/) (tested with version 1.11). R and Python are not needed.
2. In a terminal, in the site folder, run in this order:

```bash
quarto render --profile pt
quarto render --profile en --no-clean
```

The full site is in `_site/`. To view it: `python -m http.server -d _site 8000` and open <http://localhost:8000>.
To edit the Portuguese pages with live reload: `quarto preview --profile pt` (or `--profile en`).

### Common tasks

- **People:** edit `data/people.yml` (one record per person, both languages). Photos go in `assets/img/people/` (square, 360×360 px). `origin` (two-letter code of the country of origin, or a list such as `[CU, BR]`) shows a flag next to the name; flag files are in `assets/img/flags/` (from flag-icons, MIT licence): for a new country, copy its SVG from flag-icons' `flags/4x3/` folder. `themes` lists the research areas (forecasting, ml, deeplearning, genai, bigdata, spatiotemporal, genetics, sports) and `leads` the areas a person coordinates. Bios give only position, institution and research interests. People who finish their course become collaborators; the alumni section keeps the former members listed on the old site.
- **Menu:** there are no sub-menus. The icons at the top of every page (email, Google Scholar, LinkedIn, Instagram, GitHub) are under `tools:`. Contact details are on the Contact page (`about.qmd`), which also introduces SaLLy; awards have their own tab (`awards.qmd`), and course and talk materials are on the Training page; the old `contact.html` and `software.html` redirect there. Links to other sites and to PDFs open in a new tab (script in `assets/lang-switch.html`).
- **New research area:** copy `research/genetics.qmd` and `en/research/genetics.qmd`, add the key to the `TH` maps in `_templates/people.ejs`, `director.ejs` and `publications.ejs`, a colour in `$themes` in `assets/styles.scss`, and a row in `research/index.qmd` and on the home page.
- **News:** add an item at the top of `data/news.yml` with `date`, `type` (pub, award, talk, course, visit, team, event, project or role), `pt` and `en` (Markdown allowed). The News page has year and topic buttons; `news/index.html#2025` opens the list filtered to that year. The home page shows the 6 newest items. For a longer story with photos, also add `news/posts/YYYY-MM-DD-topic/index.qmd` **and** `en/news/posts/YYYY-MM-DD-topic/index.qmd` and put the path in `link`. Papers appear in the news only if they are in SaLLy's publication list.
- **Events:** add `events/name.qmd` **and** `en/events/name.qmd`.
- **Publications:** edit `data/publications.yml`, or convert a BibTeX export with `python tools/bib2yaml.py export.bib data/publications.yml > new.yml`. The list contains only the papers on SaLLy's Google Scholar profile (checked on 21 December 2026), with the year Scholar shows; papers found in Crossref keep their DOI, the others (marked `source: scholar`) link to a Scholar search. The Publications page has year and area buttons; a link such as `publications.html#2025` opens the list filtered to that year. Papers with no research area appear under "Other areas". **The site shows only papers in journals indexed in JCR (impact factor) or SCImago (Scopus), and always those in the Brazilian Journal of Biometrics.** The other records (proceedings, books, chapters and papers in journals that are not indexed) stay in the file with `show: false` and are not shown; delete that line to show a paper. The journals that need a check are listed in the Portuguese section above. The profile owner can export the whole Scholar profile as BibTeX, which is the easiest way to update the list and add DOIs.
- **Logo:** a brain whose left half is a neural network (*learning*) and whose right half is a stack of distributions in the viridis colours (*statistical*). The SaLLy letters are a custom drawing and the full name uses the Golos Text font, converted to outlines. Files in `assets/img/brand/`: `logo-sally.svg` (horizontal, with the lab name), `logo-sally-square.svg` (square), `logo-sally-short.svg` (symbol and SaLLy, used in the navbar), `logo-sally-icon.svg` (icon for small sizes), `favicon.svg` and `favicon.png`, and `logo-sally-share.png` (the image shown when the link is shared); the `-dark` versions are for dark backgrounds. The Contact page shows and offers for download `SaLLy-logo-retangular.png` and `SaLLy-logo-quadrado.png`, on a white background (so the logo stays readable when a phone darkens the site). The full logo package (SVG and PNG in every version) is kept by SaLLy's coordination. The old files are in `assets/brand-original/`.
- **Partners:** the partner logos are on the home and Contact pages (`::: {.logos}` block, files in `assets/img/brand/`), each one linked to the institution's website: the universities with a cooperation agreement (UNS and UII in Indonesia; MSU-IIT, Caraga State University and Surigao del Norte State University in the Philippines) and PPV Consultoria.
- **Menus:** edit both `_quarto-pt.yml` and `_quarto-en.yml`.
- **`check:` fields** in `data/people.yml` are notes for editors; they are not shown on the site.

### How the two languages work

Quarto builds the site twice with two *profiles*. `pt` renders the Portuguese pages into `_site/`; `en` renders `en/` into `_site/en/` without deleting the first build (`--no-clean`). `tools/lang-merge.ts` then merges the search index and sitemap of both builds. A small script (`assets/lang-switch.html`) makes the *English / Português* link open the same page in the other language, so keep file names identical in both languages.

### Fonts and privacy

The site uses IBM Plex Sans, stored in `assets/fonts/` (SIL Open Font License). It does not load fonts, trackers or analytics from other servers.
