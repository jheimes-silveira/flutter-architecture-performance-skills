# Aplicação: painel Flutter Web denso

Caso de aplicação anonimizado, montado a partir da análise de um painel Flutter Web real com Riverpod 3, `go_router`, Dio, Supabase, Design System próprio, features em `data/domain/presentation`, package interno de sincronização local-first e tela de conversas em tempo real. Nomes, dados e detalhes sensíveis do projeto não entram neste documento público.

## O que já estava bom e deve ser preservado

- Organização feature-first com camadas por feature, em vez de pastas globais por tipo.
- Riverpod como estado/DI único, sem segundo container competindo.
- Design System próprio consumido pelo painel, com tema centralizado.
- Package interno de sincronização local-first com fronteira separada do app.
- Logger estruturado com sanitização e tratamento global de erro no bootstrap.
- Testes de widget/integração e CI para fluxo crítico de acesso.

## Melhorias priorizadas

### P1 — Router como gargalo de manutenção

Sinal: um único arquivo de rotas muito grande concentrando shell, guards e rotas de todas as features.

Correção mínima: extrair rotas por feature mantendo a API pública do router, com testes de guard, deep link e permissão negada a cada lote.

Aceite: nenhum comportamento de rota muda; arquivo central passa a compor rotas, não a conter todas elas.

### P1 — Conversas com baseline de performance

Sinal: tela de conversas é o cenário crítico e já houve relato de lentidão comparada a mensageiro web.

Correção mínima: medir abrir lista, abrir conversa, rolar histórico, enviar e receber evento remoto com massa conhecida; só então otimizar rebuild, paginação, cache ou sincronização.

Aceite: tabela antes/depois no mesmo cenário, sem declarar ganho por sensação.

### P1 — Contexto de tenant e sessão

Sinal: painel multi-empresa com permissões, cargos e times.

Correção mínima: matriz de troca de empresa, logout e sessão expirada provando limpeza de providers, cache, subscriptions e rascunhos; permissão sempre validada no servidor.

Aceite: teste automatizado de tenant errado e permissão negada.

### P2 — Lints e fronteiras mais estritos, em lote

Sinal: `analysis_options.yaml` só com o conjunto padrão.

Correção mínima: adotar regras estritas e de Riverpod com baseline do legado, corrigindo primeiro código novo e fronteiras de feature.

Aceite: CI bloqueia regressão nova sem exigir faxina total num PR só.

### P2 — Cliente HTTP com dono claro

Sinal: mais de um cliente HTTP nas dependências.

Correção mínima: documentar dono de cada cliente ou consolidar; timeout, retry, cancelamento e erro tipado num lugar só.

Aceite: nenhuma chamada nova fora do cliente oficial da feature.

### P2 — CI pesado com escopo e dono

Sinal: workflow de integração complexo e historicamente instável.

Correção mínima: separar smoke rápido de E2E pesado, com timeout, artefatos de falha e responsável por triagem.

Aceite: PR recebe sinal rápido confiável; falha pesada tem causa classificável.

### P3 — Higiene de apresentação do projeto

Sinal: descrição genérica no `pubspec.yaml` e resquícios de nomenclatura antiga.

Correção mínima: descrição, README e nomes internos alinhados ao produto atual, sem renomear package público por estética.

## Ordem sugerida

1. Baseline de conversas e matriz tenant/sessão.
2. Router por feature, em lotes reversíveis.
3. Lints com baseline e consolidação HTTP.
4. CI em camadas e higiene.

Nada aqui recomenda trocar Riverpod, sair do Flutter Web ou reescrever o painel. A evolução é incremental e medida.
