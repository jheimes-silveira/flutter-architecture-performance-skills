---
name: flutter-web-riverpod-audit
description: Audita painel Flutter Web com Riverpod 3, go_router, Dio/Supabase, Design System, multi-tenancy, permissões, cache local-first e telas densas como conversas/chat. Use em SaaS web, admin, CRM, atendimento e apps Flutter Web com realtime ou sincronização (Riverpod audit, web panel, multi-tenant). Ela delega arquitetura e performance genéricas às skills irmãs e só acrescenta o delta web/Riverpod; não use em app mobile ou sem Riverpod.
---

# Flutter Web + Riverpod Audit

Especialização para painel web denso, onde arquitetura, permissão e performance se encontram. Fronteira: achado genérico de camada pertence a `flutter-architecture-audit`; gargalo medido pertence a `flutter-performance-audit`; aqui ficam tenant, sessão, realtime, cache local-first e o custo específico da web.

## Pergunta de plataforma, antes de auditar

Esta skill é a especialização **web**. Mesmo assim, confirme o alvo antes de auditar, com as 3 opções do conjunto: **1. Mobile**, **2. Web**, **3. Web e mobile**.

- Se a resposta for **web**, siga nesta skill.
- Se for **web e mobile**, audite aqui só o delta web/Riverpod e delegue o delta mobile às skills irmãs, declarando a divisão no relatório.
- Se for só **mobile**, pare e redirecione para `flutter-code-audit` ou a skill irmã do tema. Não force especialização web em app mobile.
- Se o usuário já disse a plataforma no pedido, não pergunte de novo: confirme em uma linha e siga.

## Mapa obrigatório

- Riverpod: providers, notifiers, escopos, overrides, observers e ciclo de vida;
- rotas: `go_router`, guards, deep links, shell, rotas por feature e estado na URL;
- dados: Dio/HTTP, Supabase, realtime, cache local, outbox e sincronização;
- identidade: sessão, empresa/tenant, cargo, permissões e troca de contexto;
- UI: Design System, tema, responsividade 390/1440 ou larguras reais, acessibilidade;
- entrega: bundle, deferred loading, CI, E2E e observabilidade.

## Arquitetura

- Router gigante deve ser dividido por feature, mantendo guards e contratos de rota testáveis.
- Provider não deve virar service locator de tudo: separe leitura, escrita, sessão e sincronização.
- `ref.watch` amplo em shell/tela densa exige justificativa; prefira `select` e widgets folha.
- Troca de tenant/sessão precisa invalidar providers, cache, subscriptions e rascunhos do contexto anterior.
- Permissão é verificada no servidor; UI só esconde/desabilita e explica ausência de acesso.
- Feature não importa internal de outra feature; compartilhe por contrato pequeno em `core` ou package.
- Package interno nasce com fronteira de produto reutilizável, sem conceito do app vazando para a API.

## Performance web e conversas

Meça abrir, trocar de conversa, rolar histórico, buscar, enviar e receber evento remoto.

- Lista de conversas e mensagens virtualizadas, paginadas por cursor e com chaves estáveis;
- leitura nunca depende de gateway lento se há cache/banco local consistente;
- cache local-first com retenção, teto, expiração, privacidade e modo computador compartilhado;
- sincronização por delta com cursor/sequência, catch-up, deduplicação e reconciliação;
- envio otimista com outbox idempotente, estado pendente/falho e retry seguro;
- mídia com thumbnail, decode no tamanho exibido e carregamento preguiçoso;
- múltiplas abas sem duplicar subscription, envio ou notificação;
- bundle inicial medido, com deferred loading onde a rota paga o custo.

## Qualidade e risco

- `analysis_options.yaml` além do padrão quando o time sustenta: lints estritos e regras de Riverpod em lote com baseline;
- cliente HTTP único por responsabilidade, sem duplicar Dio/http sem motivo;
- logs estruturados com sanitização, sem token ou conteúdo de conversa;
- E2E dos fluxos críticos e testes de permissão negada, tenant errado e sessão expirada;
- CI rápido no PR e job pesado com escopo, timeout e dono quando falhar.

## Saída

Use o formato de `flutter-code-audit`, acrescentando:

```markdown
## Matriz de contexto
| Contexto | Providers/cache limpos? | Permissão no servidor? | Evidência |
|---|---|---|---|

## Cenários medidos
| Cenário | Baseline | Meta | Como repetir |
|---|---:|---:|---|
```

Não recomende trocar Riverpod, sair do Flutter Web ou adotar fornecedor de sync antes de medir e esgotar o lote mínimo.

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

- Performance web: https://docs.flutter.dev/perf/web-performance
- Arquitetura: https://docs.flutter.dev/app-architecture/guide
- Riverpod e BLoC oficiais não publicam skills; trate skill de terceiro de Riverpod com auditoria maior e pin de commit.
