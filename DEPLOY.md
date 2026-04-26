# Como publicar o site no GitHub Pages

Este projeto já vem pronto para publicação gratuita no GitHub Pages, com deploy automático a cada push.

URL final será: **`https://SEU-USUARIO.github.io/gos-ueap/`**

(Exemplo: se seu usuário GitHub for `prof-eric-rodrigues`, o site fica em `https://prof-eric-rodrigues.github.io/gos-ueap/`)

---

## Passo a passo (10 minutos)

### 1. Criar conta no GitHub (se ainda não tem)
- Acesse [github.com/signup](https://github.com/signup)
- Crie sua conta com o e-mail institucional `egos@ueap.edu.br` (recomendado para preservar a identidade do curso)

### 2. Criar o repositório
- Em [github.com/new](https://github.com/new):
  - **Repository name:** `gos-ueap`
  - **Visibility:** Public (obrigatório para Pages grátis)
  - **NÃO** marque "Add a README", "Add .gitignore" nem "Choose a license" — o projeto já tem esses arquivos.
  - Clique em **Create repository**

### 3. Subir o código

#### Opção A — pelo navegador (mais fácil)
1. No repositório recém-criado vazio, clique em **"uploading an existing file"** (link no meio da página).
2. **Arraste TODA a pasta `gos-ueap/`** descompactada (todos os arquivos `.html`, a pasta `assets/`, `.nojekyll`, `.github/`, `README.md`, `DEPLOY.md`, `build.py`).
3. Em "Commit changes" → **Commit directly to the main branch** → clique em **Commit changes**.

> ⚠️ **Importante:** O upload via navegador às vezes ignora arquivos/pastas que começam com ponto (`.nojekyll`, `.github`). Se isso acontecer, vá em **Add file → Create new file** e crie esses dois manualmente:
> - Nome: `.nojekyll` → Conteúdo: vazio (apenas dê commit)
> - Nome: `.github/workflows/deploy.yml` → Conteúdo: copie do arquivo deste projeto

#### Opção B — pela linha de comando (se você usa Git)
```bash
cd gos-ueap
git init
git add .
git commit -m "Site institucional GOS UEAP - versão inicial"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/gos-ueap.git
git push -u origin main
```

### 4. Habilitar o GitHub Pages
- No repositório, vá em **Settings → Pages** (menu lateral esquerdo)
- Em **"Build and deployment"**:
  - **Source:** selecione **"GitHub Actions"** (NÃO use "Deploy from a branch")
- Pronto. O workflow `.github/workflows/deploy.yml` cuida do resto.

### 5. Acompanhar o deploy
- Vá na aba **Actions** do repositório
- Você verá o workflow **"Deploy GOS UEAP no GitHub Pages"** rodando — leva ~1 minuto
- Quando terminar com ✅ verde, o site estará no ar em:
  
  **`https://SEU-USUARIO.github.io/gos-ueap/`**

---

## Como atualizar o site depois

Sempre que você editar algum arquivo `.html` (ou regerar com `python3 build.py`):

1. Faça commit das mudanças (no navegador GitHub: **Add file → Upload files** ou edite cada arquivo direto pelo botão de lápis ✏️)
2. Em até 1-2 minutos a nova versão aparece automaticamente no site

---

## Se quiser uma URL melhor depois

Hoje o endereço será `SEU-USUARIO.github.io/gos-ueap`. Você pode evoluir para:

### Opção 1 — Subdomínio institucional (recomendado a longo prazo)
Solicite à **DTI/CTIC da UEAP** a criação de um CNAME oficial:
- Subdomínio: `egos.ueap.edu.br`
- Aponta para: `SEU-USUARIO.github.io`
- Depois, no repositório, vá em **Settings → Pages → Custom domain** e digite `egos.ueap.edu.br`

Modelo de pedido para a DTI:
> Solicito a criação do subdomínio `egos.ueap.edu.br` apontando, via registro CNAME, para `SEU-USUARIO.github.io`. O subdomínio servirá como portal institucional do Curso de Pós-Graduação Lato Sensu em Gestão de Operações e Serviços, vinculado ao curso de Engenharia de Produção. Coordenação: Me. Eric Gabriel Oliveira Rodrigues — egos@ueap.edu.br.

### Opção 2 — Domínio próprio comprado
- Registre um domínio no [Registro.br](https://registro.br) (R$40/ano), por exemplo `gosueap.com.br`
- Configure CNAME apontando para `SEU-USUARIO.github.io`
- No GitHub: **Settings → Pages → Custom domain** → digite seu domínio

> ⚠️ **NÃO use o endereço `egos.ueap.com`**: o domínio `ueap.com` não pertence à UEAP (a universidade usa `ueap.edu.br`). Usar `ueap.com` configuraria uso indevido da marca institucional.

---

## Solução de problemas

**O site sobe mas o CSS/JS não carrega**
→ Verifique se o arquivo `.nojekyll` está no repositório. Sem ele, o GitHub Pages tenta processar como Jekyll e ignora algumas pastas.

**O workflow falha em "Deploy to GitHub Pages"**
→ Confira em **Settings → Pages** se a Source está em "GitHub Actions" (não em "Deploy from branch").

**404 ao acessar páginas internas**
→ Verifique se todos os links internos no HTML estão como `apresentacao.html` (relativos), não `/apresentacao.html` (absolutos). Já estão corretos no projeto.

**Quero remover do ar**
→ Settings → Pages → Source: "Deploy from a branch" → Branch: "None"

---

## Alternativas grátis (caso prefira mudar de hospedeiro depois)

| Hospedeiro | URL grátis | Vantagem |
|---|---|---|
| **Cloudflare Pages** | `gos-ueap.pages.dev` | CDN global rápida no Brasil, builds ilimitadas |
| **Netlify** | `gos-ueap.netlify.app` | Drag-and-drop direto pelo navegador |
| **Vercel** | `gos-ueap.vercel.app` | Deploy via GitHub, ótima DX |

Todos aceitam o projeto como está, sem alterações.
