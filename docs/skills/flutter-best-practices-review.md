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

Esta página espelha a skill `flutter-best-practices-review` na mesma ordem em que ela trabalha:

1. **Pergunta de plataforma**: mobile, web ou web e mobile; convenção de plataforma fora do escopo não vira comentário.
2. **Antes de revisar**: `pubspec.yaml`, `analysis_options.yaml`, regras do repositório, comandos oficiais de análise e teste.
3. **Checklist**: Dart e modelagem, widgets e UI, estado e efeitos, dados e segurança básica, testes e lints.
4. **Saída de review**: veredito, achados com severidade, pontos bons e fora de escopo declarado.

Em mobile, permissão, armazenamento seguro e ciclo de vida entram no checklist de dados e segurança. Em web, estado na URL, foco de teclado e semântica no navegador entram no de widgets e UI. Nos dois, código específico de plataforma atrás de interface é boa prática; `if` de plataforma espalhado na feature é achado.

</details>

## Combina bem com

| Situação | Par ideal |
|---|---|
| PR mexe em fronteira de feature | [flutter-architecture-audit](flutter-architecture-audit.md) |
| PR promete ganho de performance | [flutter-performance-audit](flutter-performance-audit.md) cobra a medição |
| Revisão vira auditoria do projeto | [flutter-code-audit](flutter-code-audit.md) |

[← Voltar ao README](../../README.md)


## Onde a auditoria salva as referências

Somente leitura não salva nada. Pediu para salvar, tudo fica concentrado em `docs/audits/features/{feature_name}/{version}/` — relatório, evidências, baselines e acompanhamentos da mesma feature e versão, no mesmo espírito dos path templates do AgentSpec. O local é editável na chave `audit.output.dir` do arquivo de rules `flutter-audit-rules.md`; sem rules, vale esse padrão. Detalhe no [README](../../README.md#onde-ficam-as-referências-da-auditoria-).
