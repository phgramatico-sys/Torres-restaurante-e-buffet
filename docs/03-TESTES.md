# 03 · Plano e relatório de testes

## Testes automatizados (`tests/test_site.py`)
Rodam as 8 páginas em **3 tamanhos de tela** (celular 375px, tablet 768px, desktop 1366px) com Chromium (Playwright).

```bash
pip install playwright
playwright install chromium
python3 tests/test_site.py          # só testes
python3 tests/test_site.py --shots  # + capturas em tests/screenshots/
```

| Grupo | O que verifica |
|---|---|
| HTML / SEO | `lang="pt-BR"`, `<title>`, meta description, viewport, exatamente 1 `<h1>` por página, ids únicos |
| Links | Todo link interno, imagem, CSS e JS existe; toda âncora (`#rodizio`, `#menu`…) existe na página de destino |
| Acessibilidade | Todas as imagens com `alt`; botões com altura ≥ 44px (toque no celular) |
| Responsividade | Nenhuma página tem rolagem horizontal em nenhum dos 3 tamanhos |
| JavaScript | Nenhum erro de JS em nenhuma página |
| Menu mobile | Começa fechado, abre no toque, atualiza `aria-expanded`, fecha com Esc |
| Ceia | Contagem regressiva é preenchida |
| Formulário | Bloqueia envio vazio e mostra erros · máscara de telefone `(11) 98765-4321` · rejeita e-mail inválido · `?assunto=ceia` pré-seleciona o assunto · gera link `wa.me/5511925866627` com nome e assunto · campo anti-spam (honeypot) bloqueia robôs |

**Resultado da última execução: 409/409 verificações passaram.**

Bugs encontrados e corrigidos durante os testes:
1. Página Sobre com rolagem horizontal no celular (logo com `max-width` fixo) → trocado por `width: min(100%, 380px)`.
2. Links do menu mobile alcançáveis pelo teclado com o menu fechado → adicionado `visibility: hidden` quando fechado.

## Checklist manual (fazer antes de publicar e a cada mudança grande)
- [ ] Abrir no **iPhone (Safari)** e num **Android (Chrome)** reais.
- [ ] Tocar em todos os botões "Reservar" e conferir que abre o WhatsApp certo com a mensagem.
- [ ] Enviar o formulário de verdade e conferir a mensagem que chega.
- [ ] Mapa carrega e o pino está no endereço correto.
- [ ] Conferir **todos os preços** contra o cardápio atual do restaurante.
- [ ] Compartilhar o link no WhatsApp e ver se aparece a prévia (imagem + título).
- [ ] **Lighthouse** (Chrome → F12 → Lighthouse → Mobile): meta ≥ 90 em Performance, Acessibilidade, Boas práticas e SEO.
- [ ] Validar HTML em https://validator.w3.org
- [ ] Testar com zoom de 200% no navegador (textos não podem cortar).
- [ ] Navegar só com teclado (Tab / Shift+Tab / Enter): foco sempre visível.
