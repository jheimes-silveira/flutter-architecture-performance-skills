---
name: flutter-best-practices-review
description: Revisa boas práticas Flutter/Dart (Effective Dart, widgets, estado imutável, erros tipados, testes, lints, acessibilidade, Design System, segurança básica e qualidade de PR). Use ao escrever, revisar ou refatorar código Flutter, preparar PR, revisar diff ou definir padrões do time (code review, best practices, Effective Dart). Não use para auditoria completa de codebase, que é de flutter-code-audit.
---

# Flutter Best Practices Review

Boa prática é a que reduz defeito e custo de mudança neste projeto, não a que vence discussão de estilo.

## Pergunta de plataforma, antes de auditar

Antes de qualquer análise, pergunte ao usuário qual é o alvo da auditoria, com estas 3 opções:

1. **Mobile** (Android e/ou iOS)
2. **Web** (Flutter Web)
3. **Web e mobile** (mesmo código nas duas plataformas)

Regras da pergunta:

- Se o usuário já disse a plataforma no pedido, não pergunte de novo: confirme em uma linha e siga.
- Se o repositório só tem uma plataforma (por exemplo, sem pasta `web/` ou sem `android/`/`ios/`), aponte o que detectou e confirme a opção em vez de assumir em silêncio.
- Registre a escolha no relatório. Achado de plataforma fora do escopo escolhido não entra, nem como sugestão.
- **Mobile**: audite startup, permissões, ciclo de vida, offline, platform channels, tamanho do app, lojas e performance em aparelho real ou representativo.
- **Web**: audite bundle e carregamento inicial, refresh e deep link, estado na URL, responsividade, acessibilidade no navegador e cache do navegador.
- **Web e mobile**: audite o código compartilhado uma vez e o delta de cada plataforma separado; aponte onde a divergência deveria morar (conditional import, interface de plataforma) e onde ela vazou para a feature. Baseline de performance é um por plataforma, nunca um número só para as duas.

## Antes de revisar

1. Leia `pubspec.yaml`, `analysis_options.yaml`, README, regras do repositório e testes existentes.
2. Rode ou peça os comandos oficiais: formatação, `flutter analyze` e testes relevantes.
3. Respeite a convenção local quando ela for consistente, mesmo se outra seria sua preferência.
4. Comece somente leitura em review; corrija só o escopo autorizado.

## Checklist

### Dart e modelagem

- nomes revelam intenção, sem abreviação obscura;
- tipos fortes em vez de `dynamic`, `Map` solto e casts repetidos;
- imutabilidade onde estado é compartilhado;
- `sealed`/uniões para estados fechados, com tratamento exaustivo;
- erros de domínio tipados, sem vazar exceção de SDK/HTTP para a UI;
- null safety sem `!` preguiçoso em caminho que pode falhar;
- código gerado identificado e fora de edição manual.

### Widgets e UI

- widget pequeno com uma responsabilidade e nome do domínio;
- `build()` declarativo, sem efeito colateral, fetch ou navegação escondida;
- callbacks e dados entram por parâmetro; estado sobe só até onde precisa;
- componentes do Design System e tokens antes de cor, raio e espaçamento soltos;
- estados loading, vazio, erro, sucesso e sem permissão desenhados;
- acessibilidade: semântica, foco, contraste, alvo de toque e texto escalável;
- layout responsivo testado nas larguras reais do produto.

### Estado e efeitos

- uma fonte da verdade por entidade;
- efeito colateral fora de `build()`, com dono e cancelamento;
- loading/erro não apagam dado bom sem necessidade;
- ações repetidas são idempotentes ou bloqueadas enquanto pendentes;
- sessão, tenant e logout limpam estado e cache que não podem vazar.

### Dados e segurança básica

- DTO separado do modelo usado pela UI quando os contratos divergem;
- validação na borda, sem confiar só no cliente para permissão;
- segredo fora do código, log e relatório; log com sanitização de PII;
- token com armazenamento e expiração adequados à plataforma;
- retry só onde é seguro, com backoff e limite.

### Testes e lints

- teste do comportamento e da fronteira, não da implementação interna;
- caso de erro, vazio, permissão negada e regressão do bug corrigido;
- golden só onde aparência é contrato e a manutenção compensa;
- lints estritos adotados em lote, com baseline para legado em vez de desligar tudo;
- CI roda analyze e testes rápidos em todo PR; E2E caro tem escopo e dono.

## Saída de review

Ordene por severidade e seja específico:

```markdown
## Veredito
[Aprovar / aprovar com ajustes / pedir mudanças, e por quê]

## Achados
### [P1] Título
- Evidência: `arquivo:linha`
- Problema:
- Correção sugerida:
- Teste que prova:

## Pontos bons
[Decisões que devem ser preservadas]

## Fora de escopo
[Dívida percebida que não deve bloquear este PR]
```

Não transforme preferência pessoal em bloqueio. Se a regra não está no projeto, proponha adotá-la separadamente.

## Onde salvar as referências da auditoria

Auditoria somente leitura não salva nada por padrão. Quando a pessoa pedir para salvar o relatório ou as referências, concentre **tudo** — relatório, evidências, baselines, capturas, traces e acompanhamentos — em um único lugar, no mesmo espírito dos path templates do AgentSpec:

```text
docs/audits/features/{feature_name}/{version}/
  README.md                                  # índice da auditoria
  audit-{skill}-{YYYY-MM-DD}.md              # relatório
  baseline-{YYYY-MM-DD}.md                   # medições, quando houver
  evidence/                                  # capturas, traces e anexos
```

- `{feature_name}` é a feature auditada em kebab-case minúsculo sem acento; auditoria do app inteiro usa o slug do projeto. `{version}` é `v` + número incremental (`v1`, `v2`).
- O local é **editável em rules**: se o projeto tiver `flutter-audit-rules.md` com a chave `audit.output.dir`, resolva o caminho a partir dela, substituindo as variáveis. Sem rules, vale o padrão acima. Nunca espalhe referência de auditoria na raiz do repo nem em `docs/` sem feature e versão.
- Nova rodada da mesma feature reaproveita a versão vigente para acompanhamento; versão nova só com pedido de nova auditoria completa ou mudança relevante de escopo. Feature ou versão ambígua se confirma com a pessoa antes de criar pasta, nunca se inventa.

## Referências oficiais

- Effective Dart: https://dart.dev/effective-dart
- Análise estática oficial: skill `dart-run-static-analysis` em https://github.com/flutter/agent-plugins

Regra sem lint ou sem custo demonstrável é preferência, não achado.
