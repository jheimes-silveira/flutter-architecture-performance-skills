# ✅ flutter-best-practices-review — revisão de especialista sênior

[← Voltar ao README](../../README.md) · [Ver a skill](../../skills/flutter-best-practices-review/SKILL.md)

> **Em uma frase:** ela revisa código e PR como um especialista sênior revisaria: Effective Dart, widgets, estado imutável, erros tipados, testes, lints, acessibilidade e segurança básica, com comentário acionável em vez de sermão.

> **Antes de auditar, ela pergunta o alvo:** 1. Mobile, 2. Web ou 3. Web e mobile, e adapta o checklist à plataforma escolhida. Se você já disse a plataforma no pedido, ela não pergunta de novo.


## O que ela faz

- Aplica Effective Dart e as convenções do próprio projeto, nessa ordem: o padrão do time manda.
- Aponta widget gigante, estado mutável vazando, erro engolido, `dynamic` desnecessário e force unwrap arriscado.
- Confere testes que faltam onde o risco mora, não cobertura por vaidade.
- Sugere lints estritos com baseline do legado, para o time adotar sem faxina total num PR só.
- Inclui acessibilidade, uso correto do Design System e segurança básica no mesmo passe.

<details>
<summary><strong>👉 Clique: quando usar esta skill (e quando não usar)</strong></summary>

**Use quando:**

- quer uma segunda opinião sênior num PR antes de aprovar;
- o time discute estilo sem critério e precisa de referência objetiva;
- vai apertar os lints e quer um plano que não trave o legado;
- código gerado por IA entrou no projeto e precisa de revisão de verdade.

**Não use quando:**

- o problema é arquitetura de feature inteira → [flutter-architecture-audit](flutter-architecture-audit.md);
- o sintoma é lentidão → [flutter-performance-audit](flutter-performance-audit.md);
- quer comentário postado automaticamente no PR. Ação externa só com a sua autorização explícita, nunca por padrão.

</details>

<details>
<summary><strong>👉 Clique: a melhor forma de utilizar, passo a passo</strong></summary>

1. **Aponte o alvo exato**: o PR, o diff ou os arquivos. Revisão focada rende comentário útil; revisão genérica rende ruído.
2. **Diga o que o PR deveria fazer.** Revisar sem intenção declarada vira caça a estilo.
3. **Peça severidade honesta**: bloqueante, importante e sugestão, separados. Nem tudo é P0.
4. **Aplique o que faz sentido e registre o resto** como dívida consciente, não como esquecimento.
5. **Transforme achado repetido em lint ou regra do time.** Revisão boa se aposenta sozinha.

</details>

<details>
<summary><strong>👉 Clique: prompts prontos para copiar e colar</strong></summary>

```text
Use flutter-best-practices-review neste PR. O objetivo dele
é adicionar paginação na lista de pedidos. Separe achados
bloqueantes, importantes e sugestões, com evidência.
Não poste nada externamente.
```

```text
Use flutter-best-practices-review nestes arquivos novos
gerados com ajuda de IA. Foque em erro tratado, estado
imutável, testes que faltam e acessibilidade.
```

```text
Queremos apertar os lints sem travar o legado. Use
flutter-best-practices-review para propor o conjunto de
lints e a estratégia de baseline.
```

</details>

<details>
<summary><strong>👉 Clique: o que você recebe de volta</strong></summary>

- Comentários acionáveis, cada um com o porquê e a correção sugerida.
- Severidade separada para você decidir rápido o que bloqueia o merge.
- Elogio ao que está bem feito, porque revisão só de defeito ensina o time a esconder código.
- Sugestões de lint e teste que evitam a repetição do achado.

</details>

## Combina bem com

| Situação | Par ideal |
|---|---|
| PR mexe em fronteira de feature | [flutter-architecture-audit](flutter-architecture-audit.md) |
| PR promete ganho de performance | [flutter-performance-audit](flutter-performance-audit.md) cobra a medição |
| Revisão vira auditoria do projeto | [flutter-code-audit](flutter-code-audit.md) |

[← Voltar ao README](../../README.md)
