# 01 · Briefing do projeto

## Cliente
| Item | Informação |
|---|---|
| Nome | Torres Restaurante e Buffet (razão comercial no WhatsApp: *Torres Comercial*) |
| Segmento | Restaurante e buffet: almoço à vontade, rodízio de massas, eventos |
| Endereço | Av. Maria Servidei Demarchi, 1625, Demarchi, São Bernardo do Campo/SP, 09820-000 |
| WhatsApp (reservas) | (11) 92586-6627 → `https://wa.me/5511925866627` |
| Instagram | @torresrestaurante_buffet |
| Horário (WhatsApp Business) | Todos os dias, 08h às 17h |

## Objetivo do site
1. **Gerar reservas** pelo WhatsApp (principal canal de conversão).
2. Divulgar **Ceia de Natal 2026**, promoções e preços de forma clara.
3. Aparecer no Google para buscas como "restaurante Demarchi", "rodízio de massas São Bernardo".
4. Ser fácil de atualizar pela equipe (preços e promoções mudam com frequência).

## Público-alvo
- Famílias da região de São Bernardo do Campo (crianças são citadas em quase todas as ofertas).
- Grupos de amigos e empresas (happy hour, confraternização de fim de ano).
- Aniversariantes organizando festa (promoção de 20 convidados).
- Acesso majoritariamente **pelo celular** → projeto *mobile-first*.

## Ofertas mapeadas (fonte: catálogo do WhatsApp Business)
| Oferta | Detalhes |
|---|---|
| Ceia de Natal 2026 | 24/12, 20h–01h · buffet à vontade · música ao vivo · espaço kids com monitores · Papai Noel com brinde · bebidas à parte |
| Almoço à vontade (promo fim de ano) | Seg–sex: ~~R$ 59,90~~ R$ 44,90 · Sáb/dom/feriado: ~~R$ 89,90~~ R$ 69,90 · cortesia de 1 sobremesa |
| Rodízio de massas | Qui R$ 49,90 · Sex/sáb/feriados R$ 59,90 · 18h–22h · 8 pizzas salgadas, 3 doces, 9 massas, 3 risotos · 0–5 anos cortesia, 6–10 meia · bebidas à parte |
| Happy hour | Caipirinha em dobro, qui–sáb 18h–20h (vodca e saquê não inclusas) |
| Aniversariante | Com 20 convidados pagantes, rodízio do aniversariante é cortesia |

## ⚠️ Pendências para confirmar com o cliente
1. **Horário:** o WhatsApp diz 08h–17h todos os dias, mas o rodízio e o happy hour são à noite (qui–sáb). O site mostra os dois; confirmar o horário real do almoço e se o perfil do WhatsApp deve ser corrigido.
2. **Preço da Ceia de Natal:** não informado nos cartazes. O site diz "consulte valores pelo WhatsApp".
3. **Validade da promoção de fim de ano:** sem data de término.
4. **História da casa** (ano de abertura, fundadores) para a página Sobre: hoje o texto é genérico.
5. **Fotos reais** do salão e dos pratos: hoje o site usa os cartazes de divulgação.
6. **Domínio** desejado (sugestão: `torresrestaurante.com.br`) e **CNPJ/razão social** para a Política de Privacidade.
7. Espaço para eventos: capacidade máxima de pessoas e se faz buffet externo.

## Escopo entregue
| Página | Conteúdo |
|---|---|
| `index.html` (Home) | Hero, 3 ofertas principais, happy hour, aniversário, localização com mapa |
| `sobre.html` | Institucional, diferenciais, eventos e confraternizações |
| `cardapio.html` | Almoço à vontade, rodízio de massas, bebidas |
| `ceia-de-natal.html` | Contagem regressiva, atrações, menu completo da ceia |
| `promocoes.html` | 3 promoções + galeria dos cartazes |
| `contato.html` | Formulário de reserva → WhatsApp, horários, mapa |
| `politica-de-privacidade.html` | Texto base LGPD (revisar) |
| `404.html` | Página de erro amigável |

## Identidade visual (layout)
| Token | Valor | Uso |
|---|---|---|
| Vinho | `#7a1717` | Cor principal, botões, títulos |
| Vinho escuro | `#4d0d0d` | Fundos de destaque, títulos |
| Dourado | `#c9a24a` | Detalhes, selos, estrelas |
| Creme | `#fbf4e6` | Fundo geral |
| Verde natalino | `#1f4d2b` | Ceia de Natal, faixas de CTA |
| WhatsApp | `#1fa855` | Botões de reserva |
| Títulos | Playfair Display (serifada, elegante) | |
| Textos | Inter (legível no celular) | |

Cores extraídas dos próprios cartazes e do logo (T com gorro de Natal), para manter coerência com o Instagram e o WhatsApp.

## Decisões técnicas
- **HTML + CSS + JS puros**, sem framework nem build: hospedagem grátis, carregamento rápido, qualquer dev consegue manter.
- **Formulário sem servidor:** monta a mensagem e abre o WhatsApp do cliente com o texto pronto. Zero custo, zero banco de dados, e a equipe já atende por lá. (Alternativa por e-mail via Formspree em `04-DEPLOY.md`.)
- **SEO local:** dados estruturados `schema.org/Restaurant`, `sitemap.xml`, `robots.txt`, meta tags e Open Graph (prévia bonita ao compartilhar no WhatsApp).
- **Acessibilidade:** `lang="pt-BR"`, link "pular para o conteúdo", foco visível, `alt` em todas as imagens, alvos de toque ≥ 44px, respeita "reduzir movimento".
