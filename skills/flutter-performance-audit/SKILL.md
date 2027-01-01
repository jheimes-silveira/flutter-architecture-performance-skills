---
name: flutter-performance-audit
description: Audita performance Flutter/Dart com medição (jank, rebuilds, listas, imagens, isolates, startup, bundle web, memória, rede, cache local-first e sincronização). Use para app lento, tela travando, lista pesada, chat em tempo real, Flutter Web lento ou antes de otimizar sem baseline (performance audit, jank, profiling, rebuild). Não use para decidir camadas ou convenção de código.
---

# Flutter Performance Audit

Performance sem medição é opinião. Primeiro prove onde o tempo vai, depois otimize o gargalo dominante.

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

## Regras inegociáveis

1. Comece somente leitura e com baseline. Sem baseline, o primeiro entregável é o plano de medição.
2. Meça em profile/release, no dispositivo/navegador alvo. Debug não prova jank nem ausência dele.
3. Separe gargalo medido, suspeita por leitura de código e micro-otimização teórica.
4. Uma mudança por lote, com medição antes/depois nas mesmas condições.
5. Não prometa percentual de ganho sem número medido.
6. Não exponha dados reais, tokens ou payloads sensíveis em traces e relatórios.

## Baseline mínimo

Escolha as métricas do problema:

- startup: tempo até primeira tela útil e até interativo;
- frame: p50/p95/p99, frames acima do orçamento e piores frames;
- interação: toque até resposta visual e até dado final;
- lista/chat: tempo para abrir, rolar, paginar e receber item novo;
- rede: requisições por tela, bytes, cache hit, retries e chamadas duplicadas;
- memória: pico, crescimento após navegar e voltar, imagens decodificadas;
- web: tamanho inicial, tempo de download/parse, CanvasKit/WASM e custo de semântica;
- sincronização: tempo do evento remoto até aparecer na UI e catch-up após reconectar.

Registre aparelho/navegador, build, massa de dados, rede e passos de reprodução.

## Onde procurar

### Rebuild e layout

- `ref.watch`/`BlocBuilder` ouvindo objeto inteiro para usar um campo: prefira `select`, estado menor ou widget folha;
- `setState` em ancestral grande ou a cada tick de animação/stream;
- trabalho pesado dentro de `build()`: ordenação, filtro, parse, formatação repetida;
- `IntrinsicWidth/Height`, `shrinkWrap` aninhado e layouts que medem a lista inteira;
- ausência de `const` onde a subárvore é estável;
- `RepaintBoundary` só onde há repaint caro comprovado, não como ritual.

### Listas, grids e chat

- listas longas com `children:` em vez de builder/virtualização;
- item sem chave estável quando a identidade importa;
- paginação por offset instável em dados que mudam; prefira cursor quando o backend suporta;
- carregar histórico inteiro para mostrar a última página;
- mídia sem thumbnail, tamanho de decode maior que o exibido e sem cache;
- scroll que dispara fetch, rebuild e animação ao mesmo tempo.

### Async, CPU e memória

- JSON grande, criptografia, compressão ou processamento no isolate principal: avalie `compute`/isolate com custo de cópia;
- controllers, subscriptions, timers e listeners sem dispose/cancel;
- cache sem teto, expiração ou invalidação por usuário/tenant;
- imagens e arquivos retidos além da tela;
- retries sem backoff, jitter, cancelamento ou idempotência.

### Rede e dados

- tela fazendo N+1, polling onde há realtime, ou realtime onde polling simples basta;
- leitura chamando gateway lento quando deveria ler cache/banco local;
- envio sem estado otimista, outbox e reconciliação quando a UX exige resposta imediata;
- payload maior que a tela precisa, sem compressão, ETag ou delta;
- sincronização sem cursor/sequência, catch-up e deduplicação de eventos.

### Flutter Web

- bundle inicial e deferred loading por rota/feature;
- imagens/fontes sem tamanho responsivo;
- semântica sempre ligada sem medir custo em telas densas;
- cache do navegador/IndexedDB com retenção, privacidade e modo computador compartilhado;
- comparar com a referência real do usuário, por exemplo WhatsApp Web, usando a mesma massa de dados.

## Saída

```markdown
# Auditoria de performance Flutter

## Veredito
[Gargalo dominante e confiança da medição]

## Baseline
| Cenário | Métrica | Antes | Condição |
|---|---:|---:|---|

## Achados
### [P1] Título
- Evidência: medição e/ou `arquivo:linha`
- Causa provável:
- Correção mínima:
- Risco/efeito colateral:
- Como medir depois:

## Plano em lotes
1. Medição e contenção
2. Gargalo dominante
3. Gargalos secundários

## Resultado
| Cenário | Antes | Depois | Diferença |
|---|---:|---:|---:|
```

## Anti-padrões

- Otimizar `const` em tela cujo gargalo é rede.
- Trocar arquitetura inteira para resolver uma lista mal virtualizada.
- Usar isolate para trabalho pequeno e pagar cópia de dados.
- Declarar vitória por sensação, sem repetir o cenário medido.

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

- Boas práticas: https://docs.flutter.dev/perf/best-practices
- Performance de UI: https://docs.flutter.dev/perf/ui-performance
- Performance web: https://docs.flutter.dev/perf/web-performance

Meça em profile/release no alvo real. Número de debug não entra como evidência.
