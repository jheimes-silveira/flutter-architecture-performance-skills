# 🔍 flutter-code-audit — a auditoria completa

[← Voltar ao README](../../README.md) · [Ver a skill](../../skills/flutter-code-audit/SKILL.md)

> **Em uma frase:** é o maestro. Ela chama as outras skills, deduplica os achados e entrega um plano único, priorizado e em lotes.

> **Antes de auditar, ela pergunta o alvo:** 1. Mobile, 2. Web ou 3. Web e mobile, e adapta o checklist à plataforma escolhida. Se você já disse a plataforma no pedido, ela não pergunta de novo.


![5 skills, 1 missão](../../assets/cinco-skills.jpg)

## O que ela faz

- Mapeia a stack real do projeto antes de julgar qualquer coisa.
- Orquestra arquitetura, performance, boas práticas e, quando couber, Flutter Web + Riverpod.
- Deduplica: cada achado tem **um dono**, nada de três skills gritando o mesmo problema.
- Entrega veredito executivo, maior força, maior risco, achados P0-P3 com evidência `arquivo:linha` e plano em lotes pequenos e reversíveis.
- Diz explicitamente o que **não mexer agora**. Às vezes a melhor refatoração é nenhuma.

<details>
<summary><strong>👉 Clique: quando usar esta skill (e quando não usar)</strong></summary>

**Use quando:**

- herdou um projeto Flutter e precisa do retrato honesto dele;
- vai lançar release e quer saber onde mora o risco;
- o app "ficou lento e bagunçado" e ninguém sabe por onde começar;
- quer um plano de melhoria em lotes, sem reescrever tudo.

**Não use quando:**

- a dúvida é pontual, tipo "esse PR está bom?" → use [flutter-best-practices-review](flutter-best-practices-review.md);
- o problema é só uma tela travando → use [flutter-performance-audit](flutter-performance-audit.md);
- quer gerar código novo. Auditoria é leitura; correção vem depois, com a sua autorização.

</details>

<details>
<summary><strong>👉 Clique: a melhor forma de utilizar, passo a passo</strong></summary>

1. **Instale o conjunto completo.** O orquestrador rende mais com as skills irmãs instaladas. Se faltar alguma, ele avisa a limitação em vez de fingir cobertura total.
2. **Peça somente leitura na primeira rodada.** Você quer o mapa antes de qualquer mexida.
3. **Delimite o escopo se o projeto for gigante.** "Audita só a feature de pagamentos" rende mais que "audita tudo" num monorepo enorme.
4. **Leia o veredito e o lote 1.** Contenção primeiro: segurança, perda de dados e crash. Refatoração bonita é depois.
5. **Autorize um lote por vez.** Cada lote fecha com teste e, quando for performance, medição antes/depois.

</details>

<details>
<summary><strong>👉 Clique: prompts prontos para copiar e colar</strong></summary>

Auditoria completa antes da release:

```text
Use flutter-code-audit neste repositório. Somente leitura.
Quero veredito, achados P0-P3 com evidência, plano em lotes
e o que não mexer agora.
```

Auditoria focada numa área:

```text
Use flutter-code-audit só na feature de conversas.
O sintoma é lentidão ao abrir a lista. Somente leitura,
com baseline de performance antes de qualquer sugestão.
```

Projeto herdado:

```text
Acabei de herdar este projeto Flutter. Use flutter-code-audit
para mapear stack, riscos e dívida, sem propor reescrita.
```

</details>

<details>
<summary><strong>👉 Clique: o que você recebe de volta</strong></summary>

- **Veredito** em poucas linhas: estado geral, maior força e maior risco.
- **Achados P0-P3** com evidência verificável. Sem prova, vira `[CONFIRMAR]`, não conclusão.
- **Plano em lotes** na ordem certa, cada lote pequeno, reversível e com critério de verificação.
- **Lista do que não mexer agora**, para proteger o que está funcionando.

Veja o formato em [examples/relatorio-exemplo.md](../../examples/relatorio-exemplo.md).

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

Esta página espelha a skill `flutter-code-audit` na mesma ordem em que ela trabalha:

1. **Pergunta de plataforma**: mobile, web ou web e mobile, antes de qualquer análise.
2. **Escopo e segurança**: alvo confirmado, somente leitura por padrão, segredo nunca copiado para o relatório.
3. **Sequência**: inventário da stack, especialistas acionados, deduplicação com um dono por achado.
4. **Severidade**: P0 é segurança e perda de dados; P3 é melhoria opcional, sem inflar drama.
5. **Saída**: veredito executivo, achados priorizados, plano em lotes do lote 0 de contenção ao lote 3 de opcionais, o que não mexer agora, perguntas `[CONFIRMAR]` e gate de conclusão.

Se esta página e a skill divergirem um dia, a skill manda: ela é a fonte que o agente executa.

</details>

## Combina bem com

| Situação | Par ideal |
|---|---|
| Painel Flutter Web com Riverpod | [flutter-web-riverpod-audit](flutter-web-riverpod-audit.md) entra como especialista |
| Tela específica travando | [flutter-performance-audit](flutter-performance-audit.md) aprofunda o gargalo |
| Dúvida estrutural de uma feature | [flutter-architecture-audit](flutter-architecture-audit.md) detalha as fronteiras |

[← Voltar ao README](../../README.md)


## Onde a auditoria salva as referências

Somente leitura não salva nada. Pediu para salvar, tudo fica concentrado em `docs/audits/features/{feature_name}/{version}/` — relatório, evidências, baselines e acompanhamentos da mesma feature e versão, no mesmo espírito dos path templates do AgentSpec. O local é editável na chave `audit.output.dir` do arquivo de rules `flutter-audit-rules.md`; sem rules, vale esse padrão. Detalhe no [README](../../README.md#onde-ficam-as-referências-da-auditoria-).
