# Torres Restaurante e Buffet · Site institucional

Site estático (HTML, CSS e JS puros), responsivo e com reservas pelo WhatsApp.

## Ver localmente
Abra `index.html` no navegador, ou, no VS Code, use a extensão Live Server.
Alternativa: `python3 -m http.server 8000` e acesse http://localhost:8000

## Documentação
| Arquivo | Conteúdo |
|---|---|
| [docs/01-BRIEFING.md](docs/01-BRIEFING.md) | Cliente, objetivos, público, ofertas, identidade visual, **pendências** |
| [docs/02-LAYOUT.md](docs/02-LAYOUT.md) | Estrutura das páginas e componentes |
| [docs/03-TESTES.md](docs/03-TESTES.md) | Testes automatizados + checklist manual |
| [docs/04-DEPLOY.md](docs/04-DEPLOY.md) | Publicação (Netlify, GitHub Pages, Vercel) e domínio |
| [docs/05-TREINAMENTO.md](docs/05-TREINAMENTO.md) | Como a equipe atualiza preços, promoções e imagens |

## Testes
```bash
pip install playwright && playwright install chromium
python3 tests/test_site.py --shots
```
