# 🌐 flutter-web-riverpod-audit — painel SaaS sem vazamento

[← Voltar ao README](../../README.md) · [Ver a skill](../../skills/flutter-web-riverpod-audit/SKILL.md)

> **Em uma frase:** é a especialista em painel Flutter Web com Riverpod 3: multi-tenancy, sessão, permissões, realtime, local-first e conversas densas, onde o erro caro é dado de um cliente aparecendo para outro.

> **Antes de auditar, ela pergunta o alvo:** 1. Mobile, 2. Web ou 3. Web e mobile, e adapta o checklist à plataforma escolhida. Se você já disse a plataforma no pedido, ela não pergunta de novo.


## O que ela faz

- Audita o delta web/Riverpod sobre a base: providers, ciclo de vida, `keepAlive`, descarte e estado que sobrevive à troca de tenant.
- Confere `go_router`: guards, deep links, rotas por feature e o que acontece no refresh do navegador.
- Examina Dio e Supabase: cliente HTTP com dono claro, sessão, permissão conferida no servidor e não só escondida na UI.
- Olha realtime e local-first: assinatura que não cancela, cache que não limpa, rascunho que vaza entre contas.
- Exige matriz de tenant/sessão provando a limpeza de providers, cache, subscriptions e rascunhos.

<details>
<summary><strong>👉 Clique: quando usar esta skill (e quando não usar)</strong></summary>

**Use quando:**

- seu produto é painel web multi-tenant em Flutter com Riverpod;
- troca de conta ou de empresa é um fluxo real e precisa de prova de isolamento;
- conversas em tempo real, cache local e sincronização fazem parte do produto;
- permissão por plano e por papel precisa ser auditada além do botão escondido.

**Não use quando:**

- o app é mobile e o tema é arquitetura geral → [flutter-architecture-audit](flutter-architecture-audit.md);
- o estado é BLoC/Cubit. Esta skill declara o viés no nome, sem fingir neutralidade;
- o gargalo é só frame e rebuild genérico → [flutter-performance-audit](flutter-performance-audit.md) mede, e esta aprofunda o contexto web.

</details>

<details>
<summary><strong>👉 Clique: a melhor forma de utilizar, passo a passo</strong></summary>

1. **Conte o modelo de tenancy**: conta é empresa? Usuário troca de empresa sem deslogar? Isso muda a auditoria inteira.
2. **Peça a matriz de tenant/sessão primeiro.** É o teste que separa painel profissional de painel com sorte.
3. **Audite o refresh e o deep link.** Web de verdade sobrevive a F5 no meio do fluxo.
4. **Confira permissão no servidor.** Esconder botão é UX; negar no backend é segurança.
5. **Meça conversas densas com baseline** antes de otimizar cache ou lista. Ver [flutter-performance-audit](flutter-performance-audit.md).

</details>

<details>
<summary><strong>👉 Clique: prompts prontos para copiar e colar</strong></summary>

```text
Use flutter-web-riverpod-audit neste painel. Conta é empresa
e o usuário troca de empresa sem deslogar. Quero a matriz de
tenant/sessão provando limpeza de providers, cache,
subscriptions e rascunhos. Somente leitura.
```

```text
Use flutter-web-riverpod-audit nas rotas e guards.
Teste mentalmente refresh e deep link em cada área logada
e aponte onde a sessão pode vazar ou quebrar.
```

```text
Nosso realtime de conversas às vezes duplica mensagem.
Use flutter-web-riverpod-audit para auditar assinatura,
cancelamento e reconciliação com o cache local-first.
```

</details>

<details>
<summary><strong>👉 Clique: o que você recebe de volta</strong></summary>

- Matriz de tenant/sessão com o que precisa ser provado e o que já está provado.
- Achados de provider, rota, sessão e realtime com severidade e evidência.
- Riscos de vazamento entre contas tratados como P0, sem eufemismo.
- Plano em lotes: contenção de isolamento primeiro, elegância depois.

O caso real anonimizado que originou esta especialização está em [docs/aplicacao-painel-flutter-web.md](../aplicacao-painel-flutter-web.md).

</details>

## Combina bem com

| Situação | Par ideal |
|---|---|
| Auditoria completa do painel | [flutter-code-audit](flutter-code-audit.md) orquestra e esta especializa |
| Conversas travando | [flutter-performance-audit](flutter-performance-audit.md) |
| Router monolítico | [flutter-architecture-audit](flutter-architecture-audit.md) |

[← Voltar ao README](../../README.md)
