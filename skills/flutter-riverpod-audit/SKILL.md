---
name: flutter-riverpod-audit
description: Audita apps Flutter com Riverpod em mobile, web ou os dois, providers, Notifier e AsyncNotifier, code generation, ciclo de vida, family, sessão e tenant, go_router, Dio/Supabase, realtime, cache local-first e telas densas. Use em app mobile, painel web, SaaS, CRM, atendimento e qualquer Flutter com Riverpod (Riverpod audit, state management review, provider graph). Ela delega arquitetura e performance genéricas às skills irmãs e só acrescenta o delta Riverpod; não use sem Riverpod nem para trocar de gerenciador de estado sem evidência.
---

# Flutter Riverpod Audit

Especialista em Riverpod para **mobile, web ou os dois**. Fronteira: achado genérico de camada pertence a `flutter-architecture-audit`; gargalo medido pertence a `flutter-performance-audit`; aqui ficam o grafo de providers, o ciclo de vida do estado, sessão/tenant, realtime, cache local-first e o delta de cada plataforma.

## Pergunta de plataforma, antes de auditar

Antes de auditar, pergunte o alvo, com 3 opções: **1. Mobile (Android e/ou iOS)**, **2. Web**, **3. Web e mobile**.

- Se o usuário já disse a plataforma no pedido, não pergunte de novo: confirme em uma linha e siga.
- Se o repo só tem uma plataforma, aponte o detectado e confirme em vez de assumir.
- Registre a escolha no relatório. Achado de plataforma fora do escopo não entra.
- **Web e mobile**: audite o compartilhado uma vez e o delta de cada plataforma separado, com baseline de performance por plataforma.

## 1. Detecte a versão e o estilo antes de julgar

Nunca audite Riverpod no abstrato. Primeiro levante, com evidência `arquivo:linha`:

- versão do `flutter_riverpod` no `pubspec.yaml` e no lockfile: 2.x e 3.x têm regras diferentes;
- code generation (`riverpod_annotation` + `riverpod_generator` + `build_runner`) ou providers manuais, e se os dois estilos convivem;
- legado presente: `StateProvider`, `StateNotifierProvider`, `ChangeNotifierProvider` e import de `legacy.dart`;
- `riverpod_lint` e `custom_lint` no `analysis_options.yaml`, e se rodam no CI;
- `ProviderScope` único na raiz, overrides, observers e escopos aninhados;
- roteador (`go_router` ou outro), cliente de dados (Dio, http, Supabase) e cache local.

Regra de ouro: audite o estilo que o projeto usa. Codegen é a recomendação atual, mas projeto manual consistente não é achado por si só; migração só entra no plano com ganho nomeado e lote próprio.

## 2. Inventário e grafo de providers

Monte o mapa antes de qualquer achado:

| Provider | Tipo | keepAlive/autoDispose | Família | Depende de | Quem consome |
|---|---|---|---|---|---|

- Provider é `final` top-level, organizado por feature ou domínio, não por tipo de provider.
- Grafo sem ciclo e sem profundidade desnecessária: provider que só repassa outro provider precisa de justificativa.
- Provider não é service locator de tudo: separe leitura, escrita, sessão e sincronização.
- Feature não importa internal de outra feature; compartilhe por contrato pequeno em `core` ou package.
- Package interno nasce com fronteira de produto reutilizável, sem conceito do app vazando para a API.

## 3. Tipo certo para cada estado

Audite pela árvore de decisão, do mais simples para o mais capaz:

- valor computado ou injeção (repository, cliente, config): `Provider` funcional;
- leitura assíncrona sem mutação: `FutureProvider` ou `StreamProvider`;
- estado síncrono com métodos: `Notifier`;
- estado assíncrono com mutação: `AsyncNotifier`, com `AsyncValue.guard` nas mutações;
- realtime de verdade: `StreamProvider` ou `StreamNotifier`, com descarte da subscription;
- legado (`StateProvider` e amigos) em código novo é achado; em código antigo, entra como débito com lote de migração, não como emergência.

Estado é imutável, com igualdade de valor. Mutação que edita lista ou objeto no lugar e reatribui a mesma referência é achado, porque a notificação por `==` não dispara.

## 4. Uso de `ref`: watch, read, listen, select

- `ref.watch` só em `build`, de widget ou de provider. `watch` dentro de callback, listener ou método de Notifier é achado.
- `ref.read` em handler de evento, tipicamente `ref.read(provider.notifier).metodo()`. `read` em `build` perde atualização e é achado.
- `ref.listen` para efeito colateral: navegação, snackbar, log. Efeito colateral dentro de `build` é achado.
- `ref.watch` amplo em shell ou tela densa exige justificativa; prefira `select` no widget folha que usa só um campo.
- Depois de `await` em Notifier, confira `ref.mounted` antes de tocar em `state`.
- Filho assina o provider direto; passar estado de provider por construtor em cadeia é prop drilling e achado de desenho.

## 5. Ciclo de vida: autoDispose, keepAlive e family

- Com codegen, o padrão é autoDispose; sem codegen, o padrão é manter vivo. Saiba qual padrão vale antes de apontar vazamento ou descarte precoce.
- `keepAlive: true` só para o que precisa sobreviver à navegação: sessão, router, serviços, polling. Cada `keepAlive` carrega o motivo; sem motivo, é candidato a virar autoDispose.
- Cache com prazo usa `ref.keepAlive()` com fechamento programado, não `keepAlive` eterno disfarçado.
- Family: argumento precisa de igualdade de valor. Primitivo, enum, record ou classe com `==`/`hashCode`. `List`, `Map` ou objeto por identidade criam provider novo a cada build e vazam instâncias.
- Family sem autoDispose acumula instância por argumento; em lista longa ou busca, isso é achado de memória.
- `ref.onDispose` limpa timer, subscription e controller; dentro dele, nada de efeito colateral nem de modificar outro provider.
- Provider de fundo iniciado no boot precisa de listener ativo, não só de `read`: sem listener, ele pausa e não reconstrói quando a dependência invalida.

## 6. Assíncrono, erro e retry

- `AsyncValue` tratado nos três casos, sem boolean de loading paralelo que pode dessincronizar.
- Mutação otimista com rollback em erro e estado anterior preservado na falha; nada de piscar `AsyncLoading` em refresh de dado que já está na tela.
- Retry automático consciente: saiba se o projeto usa o padrão da versão ou desliga, e se o usuário fica preso em loading durante backoff.
- Erro que cruza fronteira de provider chega embrulhado; a UI mostra mensagem tratada, não exceção crua.
- `ref.invalidate` para marcar como velho, `ref.refresh` quando precisa do valor novo na hora. Invalidar em cascata sem necessidade é achado de performance.

## 7. Sessão, tenant e permissões

Vale para mobile e web, muda só a superfície:

- troca de sessão, empresa/tenant ou conta invalida providers, cache, subscriptions e rascunhos do contexto anterior, com prova na matriz de contexto;
- permissão é verificada no servidor; UI só esconde, desabilita e explica ausência de acesso;
- token e dado sensível fora de log, de estado persistido sem proteção e de provider global desnecessário;
- logout limpa estado em memória e em disco, inclusive cache local-first e outbox pendente, com decisão explícita sobre o que acontece com envio não confirmado.

## 8. Navegação e rotas

- Router gigante dividido por feature, mantendo guards e contratos de rota testáveis.
- Provider do router criado uma vez, sem `ref.watch` no `build` dele reconstruindo a navegação a cada mudança de estado; redirect lê sessão sem virar rebuild em cascata.
- Deep link e refresh restauram rota e estado; na web, estado compartilhável mora na URL; no mobile, link externo e notificação caem na tela certa com sessão válida ou login no caminho.

## 9. Dados, realtime e local-first

- Cliente HTTP único por responsabilidade, sem duplicar Dio/http sem motivo.
- Lista densa, conversas e feed: virtualizada, paginada por cursor, chaves estáveis, mídia com thumbnail e decode no tamanho exibido.
- Leitura não depende de gateway lento se há cache ou banco local consistente.
- Cache local-first com retenção, teto, expiração, privacidade e modo computador ou aparelho compartilhado.
- Sincronização por delta com cursor ou sequência, catch-up, deduplicação e reconciliação.
- Envio otimista com outbox idempotente, estado pendente/falho e retry seguro.
- Realtime sem duplicar subscription: múltiplas abas na web, app em segundo plano e retomada no mobile.

## 10. Delta por plataforma

**Mobile (Android e/ou iOS)**

- startup sem provider pesado no caminho crítico; inicialização eager só do que a primeira tela precisa;
- ciclo de vida do app: pausa, retomada, segundo plano e morte do processo não duplicam subscription nem perdem outbox;
- offline de verdade: leitura do cache, fila de envio e reconciliação ao voltar a rede;
- permissões do sistema pedidas no contexto, com estado negado tratado;
- tamanho do app e aparelho representativo no baseline.

**Web**

- bundle inicial medido, com deferred loading onde a rota paga o custo;
- refresh e deep link sem perder sessão nem estado;
- responsividade nas larguras reais do produto e acessibilidade no navegador;
- múltiplas abas sem duplicar subscription, envio ou notificação;
- cache do navegador e service worker com invalidação pensada, sem servir versão velha em silêncio.

## 11. Testes, lint e observabilidade

- `ProviderContainer` ou `ProviderScope` novo por teste, sem estado vazando entre testes.
- Mock de dependência, repository e serviço, em vez de mock de Notifier; se mockar Notifier, subclasse do original, nunca `implements`.
- Overrides de provider cobrindo loading, erro, vazio, permissão negada, tenant errado e sessão expirada.
- `riverpod_lint` ligado e rodando no CI, com baseline quando o legado é grande, em lote, sem travar o time.
- Observer ou log estruturado de provider com sanitização, sem token nem conteúdo de conversa.
- E2E dos fluxos críticos e CI rápido no PR, job pesado com escopo, timeout e dono quando falhar.

## Anti-padrões que são achado direto

| Anti-padrão | Por que dói |
|---|---|
| `ref.watch` em callback ou método | assinatura nasce na hora errada e sobrevive ao toque |
| `ref.read` em `build` | tela não atualiza quando o estado muda |
| family com argumento sem igualdade | provider novo a cada build, vazamento silencioso |
| `keepAlive` em tudo | estado velho sobrevive à troca de sessão e de tenant |
| Notifier gigante com leitura, escrita e sync | ninguém sabe quem pode mudar o quê |
| estado mutável reatribuído | notificação por `==` não dispara, UI congela |
| loading manual paralelo ao `AsyncValue` | dois donos da verdade, dessincroniza no primeiro erro |
| efeito colateral em `build` | navegação e snackbar duplicados a cada rebuild |

## Saída

Use o formato de `flutter-code-audit`, acrescentando:

```markdown
## Inventário de providers
| Provider | Tipo | keepAlive/autoDispose | Família | Depende de | Quem consome |
|---|---|---|---|---|---|

## Matriz de contexto
| Contexto | Providers/cache limpos? | Permissão no servidor? | Evidência |
|---|---|---|---|

## Cenários medidos
| Cenário | Plataforma | Baseline | Meta | Como repetir |
|---|---|---:|---:|---|
```

Não recomende trocar Riverpod, migrar tudo para codegen de uma vez ou adotar fornecedor de sync antes de medir e esgotar o lote mínimo.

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

- Riverpod: https://riverpod.dev
- Arquitetura Flutter: https://docs.flutter.dev/app-architecture/guide
- Performance web: https://docs.flutter.dev/perf/web-performance
- Riverpod e BLoC oficiais não publicam skills; trate skill de terceiro de Riverpod com auditoria maior e pin de commit.
