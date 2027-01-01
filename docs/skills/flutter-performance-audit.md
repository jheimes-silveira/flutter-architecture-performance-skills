# ⚡ flutter-performance-audit — medir antes de otimizar

[← Voltar ao README](../../README.md) · [Ver a skill](../../skills/flutter-performance-audit/SKILL.md)

> **Em uma frase:** ela caça o gargalo com baseline e medição em profile/release. Sem número, sem promessa de ganho. Achismo aqui é defeito.

> **Antes de auditar, ela pergunta o alvo:** 1. Mobile, 2. Web ou 3. Web e mobile, e adapta o checklist à plataforma escolhida. Se você já disse a plataforma no pedido, ela não pergunta de novo.


![Antes e depois: otimizar no achismo vira medir antes e depois](../../assets/antes-depois.jpg)

## O que ela faz

- Exige **baseline** do cenário crítico antes de sugerir qualquer otimização.
- Investiga rebuild excessivo, listas e chats densos sem virtualização, imagens pesadas e `shrinkWrap` em lugar errado.
- Olha rede, cache e local-first: requisição duplicada, payload gigante, sincronização que bloqueia a UI.
- Cobre isolates para trabalho pesado e os cuidados específicos de Flutter Web.
- Fecha cada correção com medição antes/depois. Se não provou, não declarou vitória.

<details>
<summary><strong>👉 Clique: quando usar esta skill (e quando não usar)</strong></summary>

**Use quando:**

- uma tela trava, o scroll engasga ou a lista de conversas demora a abrir;
- o app ficou lento "do nada" depois de uma release;
- quer otimizar com prova para mostrar ao time, não com sensação;
- vai mexer em cache, paginação ou realtime e quer o antes registrado.

**Não use quando:**

- a dúvida é estrutural, de camadas e fronteiras → [flutter-architecture-audit](flutter-architecture-audit.md);
- ainda não existe sintoma nem cenário crítico. Performance sem cenário vira caça a micro-otimização inútil;
- a medição seria em debug. Debug não prova jank nem ausência dele, e a skill vai te lembrar disso.

</details>

<details>
<summary><strong>👉 Clique: a melhor forma de utilizar, passo a passo</strong></summary>

1. **Descreva o cenário crítico com precisão**: qual tela, qual ação, quantos itens, qual aparelho ou navegador.
2. **Registre o baseline primeiro.** Tempo de abertura, frames perdidos, rebuilds. É o "antes" que dá valor ao "depois".
3. **Ataque um gargalo por vez.** Três otimizações juntas e ninguém sabe qual funcionou, ou qual quebrou.
4. **Meça de novo no mesmo cenário**, em profile/release, e compare com o baseline.
5. **Guarde o relatório.** Na próxima regressão, você já sabe onde olhar.

</details>

<details>
<summary><strong>👉 Clique: prompts prontos para copiar e colar</strong></summary>

```text
Use flutter-performance-audit na tela de conversas.
Sintoma: demora para abrir com muitas conversas e o scroll
engasga. Quero baseline primeiro, gargalo com evidência
e plano de correção em lotes, somente leitura.
```

```text
O app ficou lento depois da última release. Use
flutter-performance-audit para comparar o cenário crítico
de abertura e listar hipóteses ordenadas por evidência.
```

```text
Quero validar se vale virtualizar esta lista. Use
flutter-performance-audit, meça o estado atual e só
recomende a mudança se o número justificar.
```

</details>

<details>
<summary><strong>👉 Clique: o que você recebe de volta</strong></summary>

- Baseline do cenário crítico, com método de medição declarado.
- Gargalos ordenados por impacto, cada um com evidência.
- Correções em lotes, da mais barata e segura para a mais invasiva.
- Critério de verificação antes/depois para cada lote. Ganho sem medição não entra no relatório como fato.

</details>

## Combina bem com

| Situação | Par ideal |
|---|---|
| Gargalo nasceu de acoplamento | [flutter-architecture-audit](flutter-architecture-audit.md) |
| Conversas densas em painel web | [flutter-web-riverpod-audit](flutter-web-riverpod-audit.md) |
| Auditoria completa pré-release | [flutter-code-audit](flutter-code-audit.md) |

[← Voltar ao README](../../README.md)
