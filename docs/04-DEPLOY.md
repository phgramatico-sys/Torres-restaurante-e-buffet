# 04 · Deploy (publicação)

O site é estático: basta enviar a pasta para qualquer hospedagem. Três caminhos gratuitos, do mais fácil ao mais profissional.

> ⏰ A Ceia é dia 24/12. O **Opção A** coloca o site no ar em 5 minutos; dá para migrar para B ou C depois sem perder nada.

## Antes de publicar
1. Defina o endereço final e troque `https://www.torresrestaurante.com.br` pelo domínio real em **todos os `.html`**, `sitemap.xml` e `robots.txt` (no VS Code: *Ctrl+Shift+H*, localizar e substituir na pasta).
2. Rode os testes (`python3 tests/test_site.py`).
3. Apague a pasta `tests/screenshots/` (não precisa ir para o ar).

## Opção A · Netlify Drop (mais rápido, sem conta técnica)
1. Acesse https://app.netlify.com/drop
2. Arraste a pasta `torres-site` para a página.
3. Pronto: o site ganha um endereço tipo `torres-xyz.netlify.app`.
4. Crie uma conta grátis para não perder o site e renomeie em *Site settings → Change site name* (ex.: `torresrestaurante.netlify.app`).
5. A página `404.html` é usada automaticamente.

## Opção B · GitHub Pages (bom para portfólio)
```bash
cd torres-site
git init && git add . && git commit -m "Site Torres Restaurante e Buffet"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/torres-site.git
git push -u origin main
```
No GitHub: *Settings → Pages → Source: Deploy from a branch → main / (root)*. Endereço: `https://SEU-USUARIO.github.io/torres-site/`.

## Opção C · Vercel ou Netlify ligado ao GitHub (deploy automático)
Importe o repositório em https://vercel.com/new ou Netlify → *Add new site → Import from Git*. Sem comando de build; diretório de saída `.`. A cada `git push`, o site atualiza sozinho.

## Domínio próprio (.com.br)
1. Registre em https://registro.br (≈ R$ 40/ano, precisa de CPF ou CNPJ).
2. Na Netlify/Vercel: *Domain settings → Add domain* e siga as instruções de DNS (no Registro.br: *DNS → Editar zona*).
3. HTTPS (cadeado) é ativado automaticamente e de graça.

## Depois de publicar
- **Google Search Console** (https://search.google.com/search-console): adicionar o domínio e enviar `sitemap.xml`.
- **Perfil da Empresa no Google** (Google Maps): colocar o link do site e conferir os horários.
- **Instagram:** link do site na bio.
- **WhatsApp Business:** *Ferramentas comerciais → Perfil → Site*.
- Opcional: Google Analytics 4 ou Plausible para medir visitas e cliques em "Reservar".

## Opcional · formulário por e-mail (Formspree)
Se o restaurante quiser receber também por e-mail:
1. Crie um formulário grátis em https://formspree.io (até 50 envios/mês).
2. Em `contato.html`, no `<form>`, adicione `action="https://formspree.io/f/SEU_ID" method="POST"`.
3. Em `js/main.js`, antes de `window.open(url…)`, envie com `fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } })`.
4. Atualize a Política de Privacidade dizendo que os dados passam pelo Formspree.
