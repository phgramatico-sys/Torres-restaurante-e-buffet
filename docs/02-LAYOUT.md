# 02 · Layout e arquitetura de informação

## Mapa do site
```
Início
├── Sobre
├── Cardápio ── #almoco · #rodizio · #bebidas
├── Ceia de Natal ── #menu
├── Promoções
├── Contato (formulário de reserva)
└── Política de Privacidade (rodapé)
```

## Estrutura comum a todas as páginas
1. **Faixa do topo** (verde): aviso da Ceia de Natal com link.
2. **Cabeçalho fixo:** logo + menu + botão verde "Reservar" (WhatsApp). No celular vira menu hambúrguer.
3. **Conteúdo** da página.
4. **Faixa de chamada** "Reserve sua mesa" (exceto Contato e Privacidade).
5. **Rodapé:** navegação, horários, contato, endereço.
6. **Botão flutuante do WhatsApp** no canto inferior direito.

## Home (wireframe)
```
┌──────────────────────────────────────────────┐
│ HERO (vinho)  Título + texto + selos         │
│               [Ver a Ceia] [Cardápio]  [cartaz]│
├──────────────────────────────────────────────┤
│ O QUE SERVIMOS                               │
│ [Almoço à vontade] [Rodízio] [Ceia de Natal] │
├──────────────────────────────────────────────┤
│ [cartaz happy hour] │ Caipirinha em dobro    │
│                     │ Aniversariante         │
├──────────────────────────────────────────────┤
│ Endereço / horários / contato │ [Mapa]       │
├──────────────────────────────────────────────┤
│ CTA verde: Reserve sua mesa                  │
└──────────────────────────────────────────────┘
```
No celular, cada linha vira uma coluna única, na ordem acima.

## Pontos de quebra (responsividade)
| Largura | Comportamento |
|---|---|
| > 1024px | Grades de 3–4 colunas, menu completo |
| 921–1024px | Grades de 4 viram 2 colunas |
| ≤ 920px | Menu hambúrguer; blocos lado a lado empilham |
| ≤ 640px | Tudo em 1 coluna; botões ocupam a largura toda; formulário em 1 coluna |

## Componentes (`css/style.css`)
| Classe | Uso |
|---|---|
| `.btn--primary` / `--gold` / `--whats` / `--outline` | Botões |
| `.card` (+ `--vinho`, `--verde`) | Cartões de oferta |
| `.tag` | Etiquetas ("Quinta a sábado", "24/12/2026") |
| `.menu-block` | Listas do cardápio |
| `.split` | Imagem + texto lado a lado |
| `.notice` | Avisos (bebidas à parte, validade) |
| `.reveal` | Animação suave ao rolar (desligada se o usuário pedir menos movimento) |

## Formulário de contato
Campos: nome*, telefone*, e-mail, assunto*, data, nº de pessoas, mensagem, aceite LGPD*.
Ao enviar: valida → monta a mensagem formatada → abre `wa.me/5511925866627` com o texto pronto.
Links como `contato.html?assunto=ceia` já abrem o formulário com o assunto escolhido.
