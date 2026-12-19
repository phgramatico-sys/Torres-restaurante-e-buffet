# 05 · Treinamento: como atualizar o site

Guia para a equipe do Torres (não precisa saber programar) e para o dev que der manutenção.

## Ferramentas
- **VS Code** (grátis): https://code.visualstudio.com, para editar os arquivos.
- Extensão **Live Server** no VS Code: clique com o botão direito em `index.html` → *Open with Live Server* para ver as mudanças antes de publicar.

## Mapa dos arquivos
```
torres-site/
├── index.html              ← Página inicial
├── sobre.html              ← Quem somos
├── cardapio.html           ← Preços do almoço e do rodízio
├── ceia-de-natal.html      ← Ceia (menu, data, horário)
├── promocoes.html          ← Promoções e galeria de cartazes
├── contato.html            ← Formulário, horários e mapa
├── politica-de-privacidade.html
├── 404.html
├── css/style.css           ← Cores, fontes e visual
├── js/main.js              ← Menu, formulário, contagem regressiva
├── img/                    ← Logo e cartazes
└── docs/                   ← Esta documentação
```

## Tarefas do dia a dia

### 1. Mudar um preço
1. Abra o arquivo (ex.: `cardapio.html`) e use **Ctrl+F** para procurar o preço antigo, ex.: `44,90`.
2. Troque pelo novo. Procure também em `index.html` e `promocoes.html`: o mesmo preço aparece em mais de uma página.
3. Nos trechos de preço há comentários `<!-- EDITAR PREÇOS AQUI -->` para ajudar a achar.

### 2. Encerrar uma promoção
Em `promocoes.html`, apague o bloco `<article class="card …"> … </article>` da promoção. Na Home (`index.html`), troque a etiqueta `Promoção de fim de ano` e os preços riscados (`price-old`).

### 3. Trocar um cartaz / imagem
1. Salve a imagem nova em `img/` com nome **sem espaços nem acentos** (ex.: `flyer-pascoa.jpg`).
2. Reduza antes: largura máx. 1200px e < 300 KB (use https://squoosh.app).
3. No HTML, troque o `src="img/…"` e escreva um `alt` descrevendo a imagem.

### 4. Mudar horário
Procure `08h às 17h` (ou o horário antigo) em **todos** os arquivos (*Ctrl+Shift+F* no VS Code). Aparece no rodapé de todas as páginas, na Home e em Contato. No `index.html`, ajuste também o bloco `openingHoursSpecification` (é o que o Google lê).

### 5. Depois da Ceia (a partir de 25/12)
- Remova a faixa verde do topo: apague a linha `<div class="topbar">…</div>` de todas as páginas (*Ctrl+Shift+F* por `class="topbar"`).
- No menu, troque `Ceia de Natal` por outra página ou apague o item (procure `ceia-de-natal.html` em todos os arquivos).
- Na Home, substitua o cartaz do topo (`flyer-ceia-natal.jpg`) e o card verde da Ceia.
- Guarde `ceia-de-natal.html` para reaproveitar em 2027 (é só mudar datas e menu).

### 6. Trocar o número do WhatsApp
Procure `5511925866627` e `92586-6627` em todos os arquivos, inclusive `js/main.js` (variável `WHATSAPP`).

### 7. Mudar cores
Em `css/style.css`, no topo, estão as variáveis (`--vinho`, `--dourado`…). Trocando ali, muda o site todo.

## Publicar a alteração
- **Netlify Drop:** no painel do site → *Deploys* → arraste a pasta de novo.
- **GitHub + Netlify/Vercel:** `git add . && git commit -m "Atualiza preços" && git push`. Atualiza sozinho em ~1 min.
- Depois, abra o site no celular e confira. Se não mudou, atualize com força (puxe a tela para baixo ou *Ctrl+F5*).

## Regras de ouro
1. **Sempre teste localmente** (Live Server) antes de publicar.
2. **Faça cópia** da pasta antes de mudanças grandes (ou use Git).
3. **Não apague** `<meta>`, `<link>` e `<script>` do topo e do fim das páginas.
4. Preço errado no site gera reclamação: confira cada número com o gerente.
5. Mantenha site, Instagram, Google Maps e WhatsApp com **as mesmas informações**.

## Roteiro da sessão de treinamento (≈ 1h)
| Tempo | Atividade |
|---|---|
| 10 min | Tour pelo site no celular e no computador |
| 10 min | Instalar VS Code + Live Server, abrir a pasta |
| 15 min | Prática: mudar um preço e ver no Live Server |
| 10 min | Prática: trocar um cartaz |
| 10 min | Publicar a mudança (Netlify ou git push) |
| 5 min | Dúvidas + entregar este guia |

## Para o desenvolvedor
- Header e rodapé estão repetidos em cada página (site estático, sem build). Se o site crescer, vale migrar para um gerador estático (Eleventy, Astro) com *partials*.
- Testes: `python3 tests/test_site.py`. Rode antes de cada deploy.
- Próximos passos sugeridos: fotos reais (WebP), Google Analytics com evento de clique em "Reservar", página de eventos com galeria do salão, cardápio completo do rodízio (sabores), versão em PDF do cardápio.
