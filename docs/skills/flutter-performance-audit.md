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

Esta página espelha a skill `flutter-performance-audit` na mesma ordem em que ela trabalha:

1. **Pergunta de plataforma**: mobile, web ou web e mobile; baseline é um por plataforma, nunca um número só para as duas.
2. **Regras inegociáveis**: baseline primeiro, profile/release, uma mudança por lote, ganho só com número medido.
3. **Baseline mínimo**: cenário crítico descrito com tela, ação, volume de dados e aparelho ou navegador.
4. **Onde procurar**: rebuild e layout, listas/grids/chat, async/CPU/memória, rede e dados, e a seção específica de Flutter Web.
5. **Saída**: veredito, baseline, achados, plano em lotes e resultado antes/depois, mais os anti-padrões.

Em mobile, meça em aparelho representativo, incluindo um fraco, e olhe startup e tamanho do app. Em web, meça carregamento inicial, bundle e a primeira tela útil no navegador. Em web e mobile, o mesmo cenário crítico roda nas duas plataformas e os números ficam separados no relatório.

</details>

## Combina bem com

| Situação | Par ideal |
|---|---|
| Gargalo nasceu de acoplamento | [flutter-architecture-audit](flutter-architecture-audit.md) |
| Conversas densas em painel web | [flutter-web-riverpod-audit](flutter-web-riverpod-audit.md) |
| Auditoria completa pré-release | [flutter-code-audit](flutter-code-audit.md) |

[← Voltar ao README](../../README.md)


## Onde a auditoria salva as referências

Somente leitura não salva nada. Pediu para salvar, tudo fica concentrado em `docs/audits/features/{feature_name}/{version}/` — relatório, evidências, baselines e acompanhamentos da mesma feature e versão, no mesmo espírito dos path templates do AgentSpec. O local é editável na chave `audit.output.dir` do arquivo de rules `flutter-audit-rules.md`; sem rules, vale esse padrão. Detalhe no [README](../../README.md#onde-ficam-as-referências-da-auditoria-).
