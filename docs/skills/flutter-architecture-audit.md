# 🏗️ flutter-architecture-audit — a estrutura aguenta crescer?

[← Voltar ao README](../../README.md) · [Ver a skill](../../skills/flutter-architecture-audit/SKILL.md)

> **Em uma frase:** ela detecta o padrão que o projeto realmente usa e audita camadas, features, estado, injeção de dependência, rotas e fronteiras, sem impor a arquitetura da moda.

> **Antes de auditar, ela pergunta o alvo:** 1. Mobile, 2. Web ou 3. Web e mobile, e adapta o checklist à plataforma escolhida. Se você já disse a plataforma no pedido, ela não pergunta de novo.


## O que ela faz

- Identifica a stack real: Riverpod, BLoC, Cubit, Provider, GetX ou legado misturado. Audita o que existe, não o que o tutorial mandou.
- Examina fronteiras entre features, direção das dependências e vazamento de regra de negócio para a UI.
- Aponta arquivos monolíticos, router gigante, acoplamento escondido e dívida que bloqueia a próxima feature.
- Classifica severidade P0-P3 com evidência `arquivo:linha`, sem inflar drama.
- Propõe evolução em lotes: primeiro conter, depois reorganizar. Clean Architecture não é religião aqui.

<details>
<summary><strong>👉 Clique: quando usar esta skill (e quando não usar)</strong></summary>

**Use quando:**

- feature nova não tem onde morar e cada PR vira discussão de gosto;
- quer saber se vale adotar Clean Architecture, e onde, em vez de em tudo;
- o router, o estado global ou um arquivo específico viraram o gargalo do time;
- vai decidir migração de gerência de estado e quer evidência, não torcida.

**Não use quando:**

- o sintoma é lentidão ou jank → [flutter-performance-audit](flutter-performance-audit.md);
- a revisão é de um PR específico → [flutter-best-practices-review](flutter-best-practices-review.md);
- o painel é Flutter Web com Riverpod e o problema é tenant, sessão ou realtime → [flutter-web-riverpod-audit](flutter-web-riverpod-audit.md).

</details>

<details>
<summary><strong>👉 Clique: a melhor forma de utilizar, passo a passo</strong></summary>

1. **Comece por uma feature representativa**, não pelo repo inteiro. A feature que mais muda conta a verdade do projeto.
2. **Conte o sintoma, não a solução.** "Toda feature nova mexe em 9 arquivos" rende mais que "quero Clean Architecture".
3. **Peça o mapa de fronteiras**: quem depende de quem, onde a regra de negócio mora e onde ela vazou.
4. **Separe dívida que bloqueia de dívida que só incomoda.** Só a primeira entra no lote inicial.
5. **Valide a evolução em piloto.** Uma feature reorganizada e medida vale mais que plano de reescrita.

</details>

<details>
<summary><strong>👉 Clique: prompts prontos para copiar e colar</strong></summary>

```text
Use flutter-architecture-audit na feature de pagamentos.
Detecte o padrão real de estado e camadas, aponte vazamentos
de regra para a UI e diga o que bloqueia a próxima feature.
Somente leitura, achados com evidência.
```

```text
Nosso router virou um arquivo gigante. Use
flutter-architecture-audit para propor a divisão por feature,
mantendo guards e deep links testáveis, em lotes reversíveis.
```

```text
Vale adotar Clean Architecture neste app? Use
flutter-architecture-audit e responda onde sim, onde não,
e por quê, com evidência do código atual.
```

</details>

<details>
<summary><strong>👉 Clique: o que você recebe de volta</strong></summary>

- Mapa do padrão real detectado e onde ele é consistente ou não.
- Achados de fronteira e acoplamento com severidade e evidência.
- O que está saudável e deve ser preservado, dito explicitamente.
- Plano de evolução em lotes, com piloto antes de replicar.

</details>

## Combina bem com

| Situação | Par ideal |
|---|---|
| Retrato completo do projeto | [flutter-code-audit](flutter-code-audit.md) orquestra |
| Estrutura ok, tela lenta | [flutter-performance-audit](flutter-performance-audit.md) |
| Painel web multi-tenant | [flutter-web-riverpod-audit](flutter-web-riverpod-audit.md) |

[← Voltar ao README](../../README.md)
