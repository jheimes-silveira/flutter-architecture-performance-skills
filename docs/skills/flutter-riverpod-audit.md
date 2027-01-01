# 🌊 flutter-riverpod-audit — Riverpod sem estado vazando

[← Voltar ao README](../../README.md) · [Ver a skill](../../skills/flutter-riverpod-audit/SKILL.md)

> **Em uma frase:** é a especialista em Riverpod para mobile, web ou os dois: grafo de providers, ciclo de vida, sessão e tenant, permissões, realtime, local-first e telas densas, onde o erro caro é estado velho sobrevivendo à troca de conta.

> **Antes de auditar, ela pergunta o alvo:** 1. Mobile, 2. Web ou 3. Web e mobile, e adapta o checklist à plataforma escolhida. Se você já disse a plataforma no pedido, ela não pergunta de novo.


## O que ela faz

- Detecta versão e estilo antes de julgar: Riverpod 2 ou 3, code generation ou manual, legado presente, `riverpod_lint` no CI.
- Audita o delta Riverpod sobre a base: inventário e grafo de providers, tipo certo para cada estado, `ref.watch`/`read`/`listen`/`select`, `keepAlive`, family e descarte.
- Confere `go_router`: guards, deep links, rotas por feature, refresh no navegador e retomada no mobile.
- Examina Dio e Supabase: cliente HTTP com dono claro, sessão, permissão conferida no servidor e não só escondida na UI.
- Olha realtime e local-first: assinatura que não cancela, cache que não limpa, rascunho que vaza entre contas.
- Exige matriz de tenant/sessão provando a limpeza de providers, cache, subscriptions e rascunhos.

<details>
<summary><strong>👉 Clique: quando usar esta skill (e quando não usar)</strong></summary>

**Use quando:**

- seu app ou painel usa Riverpod, no mobile, na web ou nos dois;
- providers viraram uma teia e ninguém sabe quem depende de quem;
- estado sobrevive à troca de conta, de empresa ou à navegação sem ninguém ter decidido isso;
- troca de conta ou de empresa é um fluxo real e precisa de prova de isolamento;
- conversas em tempo real, cache local e sincronização fazem parte do produto;
- permissão por plano e por papel precisa ser auditada além do botão escondido.

**Não use quando:**

- o tema é arquitetura geral sem foco em estado → [flutter-architecture-audit](flutter-architecture-audit.md);
- o estado é BLoC/Cubit. Esta skill declara o viés no nome, sem fingir neutralidade;
- o gargalo é só frame e rebuild genérico → [flutter-performance-audit](flutter-performance-audit.md) mede, e esta aprofunda o contexto Riverpod.

</details>

<details>
<summary><strong>👉 Clique: a melhor forma de utilizar, passo a passo</strong></summary>

1. **Conte a plataforma e o modelo de conta**: mobile, web ou os dois? Conta é empresa? Usuário troca de empresa sem deslogar? Isso muda a auditoria inteira.
2. **Peça o inventário de providers primeiro.** Grafo na mesa, achado depois.
3. **Peça a matriz de tenant/sessão.** É o teste que separa app profissional de app com sorte.
4. **Confira permissão no servidor.** Esconder botão é UX; negar no backend é segurança.
5. **Meça telas densas com baseline** antes de otimizar cache ou lista. Ver [flutter-performance-audit](flutter-performance-audit.md).

</details>

<details>
<summary><strong>👉 Clique: prompts prontos para copiar e colar</strong></summary>

```text
Use flutter-riverpod-audit neste app. Conta é empresa
e o usuário troca de empresa sem deslogar. Quero a matriz de
tenant/sessão provando limpeza de providers, cache,
subscriptions e rascunhos. Somente leitura.
```

```text
Use flutter-riverpod-audit nas rotas e guards.
Teste mentalmente refresh e deep link em cada área logada
e aponte onde a sessão pode vazar ou quebrar.
```

```text
Nosso realtime de conversas às vezes duplica mensagem.
Use flutter-riverpod-audit para auditar assinatura,
cancelamento e reconciliação com o cache local-first.
```

</details>

<details>
<summary><strong>👉 Clique: o que você recebe de volta</strong></summary>

- Inventário de providers com tipo, ciclo de vida, família e quem consome.
- Matriz de tenant/sessão com o que precisa ser provado e o que já está provado.
- Achados de provider, rota, sessão e realtime com severidade e evidência.
- Riscos de vazamento entre contas tratados como P0, sem eufemismo.
- Plano em lotes: contenção de isolamento primeiro, elegância depois.

O caso real anonimizado que originou esta especialização está em [docs/aplicacao-painel-flutter-web.md](../aplicacao-painel-flutter-web.md).

</details>

## Matriz detalhada por plataforma

A pergunta de plataforma vem antes de tudo: **1. Mobile (Android e/ou iOS)**, **2. Web** ou **3. Web e mobile**. A escolha fica registrada no relatório e define o checklist abaixo. Plataforma fora do escopo não entra no relatório, nem como sugestão.

| Tema | 📱 Mobile (Android/iOS) | 🌐 Web | 📱🌐 Web e mobile |
|---|---|---|---|
| Entrada e navegação | Deep link do sistema, voltar do Android, gesto do iOS, estado restaurado após o app ser morto | Refresh (F5) no meio do fluxo, deep link colado no navegador, botão voltar do navegador, estado na URL | Mesmo fluxo testado dos dois jeitos; divergência de navegação mora numa interface, não espalhada na feature |
| Ciclo de vida | Background/foreground, permissão negada e revogada, pouca memória, aparelho fraco representativo | Aba em segundo plano, sessão expirada, múltiplas abas abertas, cache do navegador | Sessão e cache limpos na troca de conta nas duas plataformas, provado, não presumido |
| Dados e offline | Offline real, sincronização ao voltar a rede, armazenamento seguro do aparelho | Cache do navegador, local-first com limite de armazenamento, realtime com reconexão | Regra de sincronização única, armazenamento por plataforma atrás de interface |
| Entrega | Tamanho do app, lojas, versões mínimas de Android/iOS, rollout gradual | Bundle e carregamento inicial, deferred loading, CDN e cache de assets | Release coordenada: o que sobe na web não quebra o mobile que ainda está na versão anterior da loja |
| Acessibilidade | TalkBack e VoiceOver, alvo de toque, fonte ampliada do sistema | Leitor de tela no navegador, navegação por teclado, foco visível, contraste | Semântica compartilhada, verificação separada por plataforma |

<details>
<summary><strong>👉 Clique: alinhamento com a skill, seção por seção</strong></summary>

Esta página espelha a skill `flutter-riverpod-audit` na mesma ordem em que ela trabalha:

1. **Pergunta de plataforma**: confirma o alvo nas 3 opções, mobile, web ou web e mobile, e registra a escolha no relatório.
2. **Versão e estilo**: Riverpod 2 ou 3, code generation ou manual, legado e lint, antes de qualquer julgamento.
3. **Inventário e grafo**: providers, tipos, ciclo de vida, family e dependências na mesa.
4. **`ref` e assíncrono**: watch/read/listen/select, `AsyncValue`, mutação, erro e retry.
5. **Sessão, rotas e dados**: tenant, permissão no servidor, `go_router`, realtime e local-first.
6. **Delta por plataforma**: mobile, web ou os dois, cada um com seu checklist e baseline.
7. **Saída**: inventário de providers, matriz de contexto e cenários medidos por plataforma.

Se o produto também tem app Android/iOS, a matriz de contexto ganha uma coluna por plataforma: a mesma conta trocando de empresa no mobile e na web precisa provar a mesma limpeza de sessão, cache e rascunho.

</details>

## Combina bem com

| Situação | Par ideal |
|---|---|
| Auditoria completa do app ou painel | [flutter-code-audit](flutter-code-audit.md) orquestra e esta especializa |
| Conversas travando | [flutter-performance-audit](flutter-performance-audit.md) |
| Router monolítico | [flutter-architecture-audit](flutter-architecture-audit.md) |

[← Voltar ao README](../../README.md)


## Onde a auditoria salva as referências

Somente leitura não salva nada. Pediu para salvar, tudo fica concentrado em `docs/audits/features/{feature_name}/{version}/` — relatório, evidências, baselines e acompanhamentos da mesma feature e versão, no mesmo espírito dos path templates do AgentSpec. O local é editável na chave `audit.output.dir` do arquivo de rules `flutter-audit-rules.md`; sem rules, vale esse padrão. Detalhe no [README](../../README.md#onde-ficam-as-referências-da-auditoria-).
