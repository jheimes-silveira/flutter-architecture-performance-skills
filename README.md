# Flutter sob auditoria 🔍

![Flutter sob auditoria: arquitetura, performance e boas práticas para Android, iOS, web e web + mobile](assets/hero-flutter-auditoria.jpg)

> **Seu agente de IA sabe escrever Flutter. Mas ele sabe auditar?**

Sabe aquela sensação de que o app "ficou lento do nada", a feature nova não tem onde morar e o PR virou discussão de gosto? Pois é. Este repositório existe para acabar com o achismo.

Aqui tem **5 skills de agente** que transformam auditoria Flutter em processo: detectar a stack real, medir antes de otimizar, apontar evidência `arquivo:linha` e entregar plano em lotes pequenos e reversíveis. Sem impor stack, sem reescrever seu app e sem prometer ganho que ninguém mediu.

Funciona no Claude Code, OpenCode, Codex, Cursor e em qualquer agente que leia o padrão Agent Skills (`SKILL.md`).

**Em 30 segundos:** instala, pede a auditoria e recebe veredito, achados priorizados e o que **não** mexer agora. Simples assim.

> [!IMPORTANT]
> **Você não instala nada na mão.** Copia o texto abaixo, cola no chat da sua IA, Claude Code, OpenCode, Codex, Cursor ou outro agente, responde a 5 perguntinhas e sai com tudo instalado e funcionando no seu projeto. É isso. O resto desta página é para quem quer entender o que acabou de instalar. 😉

![Copia, cola, pronto: cole no chat da sua IA e o wizard instala tudo no Claude Code, OpenCode, Codex ou Cursor](assets/copia-cola-pronto.jpg)

## 🧙 Copia, cola no chat da sua IA, pronto

**Este é o instalador.** Um texto só. Você copia, cola na conversa do seu agente dentro do projeto Flutter, e o wizard faz o resto:

```text
Instale as skills do repositório
https://github.com/jheimes-silveira/flutter-architecture-performance-skills
seguindo o wizard do arquivo INSTALL.md desse repositório.
Conduza com uma pergunta por vez e só instale depois das minhas respostas.
Não sobrescreva nada sem me perguntar e não faça commit.
```

O que acontece depois que você cola, com **toda pergunta abrindo as opções numeradas** para você responder só com o número, na interface de opções do seu agente quando ele tem uma:

1. **Ele pergunta os seus ambientes**, Claude Code, OpenCode, Codex, Cursor, Antigravity ou outro, **pode escolher mais de um**, e instala em todos, cada um na pasta certa dele.
2. **Ele pergunta o escopo**, só neste projeto ou para todos os seus projetos.
3. **Ele pergunta a plataforma**, mobile Android/iOS, web ou web e mobile, para a auditoria já nascer mirando o alvo certo.
4. **Ele pergunta quais skills**, o conjunto completo das 5, só auditoria e performance, ou uma a uma, e se você quer o scanner de triagem junto.
5. **Ele instala e confere**: copia as skills para o lugar certo, sem sobrescrever nada sem perguntar, sem tocar no seu código, sem commit, e te entrega o resumo com o primeiro comando de auditoria já montado para a sua plataforma.

Sem caçar pasta, sem decorar caminho, sem instalador misterioso. O roteiro completo que o seu agente segue está em [INSTALL.md](INSTALL.md), aberto para você ler antes de colar, se quiser. Prefere instalar na mão mesmo assim? O passo a passo manual continua logo abaixo.

---


## Comece em 3 passos 🚀

![Comece em 3 passos: instala, escolhe a plataforma mobile, web ou web + mobile, recebe o plano](assets/comece-3-passos.jpg)

**1. Instala**

```bash
npx skills add jheimes-silveira/flutter-architecture-performance-skills
```

Quer só uma? Sem problema:

```bash
npx skills add jheimes-silveira/flutter-architecture-performance-skills --skill flutter-performance-audit
```

**2. Pede a auditoria** (copia e cola, vai por mim)

Antes de auditar, a skill pergunta o alvo, com 3 opções: **1. Mobile**, **2. Web** ou **3. Web e mobile**. É essa resposta que define o checklist: mobile olha startup, permissões, offline e loja; web olha bundle, refresh, deep link e responsividade; web e mobile audita o compartilhado uma vez e o delta de cada plataforma separado. Já disse a plataforma no pedido? Ela não pergunta de novo.

```text
Use flutter-code-audit neste repositório. Somente leitura.
Quero veredito, achados P0-P3 com evidência, plano em lotes
e o que não mexer agora.
```

**3. Recebe o plano**

Veredito executivo, maior força, maior risco, achados com evidência e lotes na ordem certa: contenção primeiro, refatoração bonita depois. Veja um [relatório de exemplo](examples/relatorio-exemplo.md) para saber exatamente o que esperar.

Prefere manual? Copia a pasta da skill para `.agents/skills/` do projeto, ou `.claude/skills/` no Claude Code. Pronto, sem instalador misterioso.

---

## 5 skills, 1 missão 🎯

![5 skills, 1 missão: auditoria, arquitetura, performance, boas práticas e Riverpod, para Android, iOS e web](assets/cinco-skills.jpg)

| Skill | Ela resolve | Você pede assim |
|---|---|---|
| 🔍 [`flutter-code-audit`](docs/skills/flutter-code-audit.md) | Auditoria completa e deduplicada, com plano em lotes | “Audita esse projeto antes da release, somente leitura” |
| 🏗️ [`flutter-architecture-audit`](docs/skills/flutter-architecture-audit.md) | Camadas, features, estado, DI, rotas e fronteiras | “Essa feature escala ou virou dívida?” |
| ⚡ [`flutter-performance-audit`](docs/skills/flutter-performance-audit.md) | Jank, rebuild, lista, imagem, rede, cache e Flutter Web | “A tela de conversas trava; mede e acha o gargalo” |
| ✅ [`flutter-best-practices-review`](docs/skills/flutter-best-practices-review.md) | Effective Dart, widgets, erros, testes, lints e PR | “Revisa esse PR como especialista sênior” |
| 🌊 [`flutter-riverpod-audit`](docs/skills/flutter-riverpod-audit.md) | Riverpod em mobile e web: providers, ciclo de vida, sessão/tenant, realtime e local-first | “Audita o Riverpod desse app” |

Cada achado tem **um dono**. Nada de três skills apontando o mesmo problema com nomes diferentes e você no meio do fogo cruzado.

Clica numa skill da tabela para abrir a documentação dela, ou expande aqui mesmo para ver o que cada uma faz e a melhor forma de usar: 👇

<details>
<summary><strong>🔍 flutter-code-audit — a auditoria completa</strong></summary>

É o maestro: chama as outras skills, deduplica os achados e entrega veredito, maior força, maior risco, achados P0-P3 com evidência e plano em lotes, incluindo o que **não** mexer agora.

**Melhor forma de usar:** instale o conjunto completo, peça somente leitura na primeira rodada e autorize um lote por vez, contenção primeiro.

📖 [Documentação completa da flutter-code-audit](docs/skills/flutter-code-audit.md)

</details>

<details>
<summary><strong>🏗️ flutter-architecture-audit — a estrutura aguenta crescer?</strong></summary>

Detecta o padrão que o projeto realmente usa, Riverpod, BLoC, Cubit, Provider, GetX ou legado, e audita camadas, features, estado, DI, rotas e fronteiras sem impor a arquitetura da moda.

**Melhor forma de usar:** comece por uma feature representativa, conte o sintoma em vez da solução e valide a evolução em piloto antes de replicar.

📖 [Documentação completa da flutter-architecture-audit](docs/skills/flutter-architecture-audit.md)

</details>

<details>
<summary><strong>⚡ flutter-performance-audit — medir antes de otimizar</strong></summary>

Caça jank, rebuild excessivo, lista sem virtualização, imagem pesada, rede e cache, sempre com baseline e medição em profile/release. Sem número, sem promessa de ganho.

**Melhor forma de usar:** descreva o cenário crítico com precisão, registre o baseline, ataque um gargalo por vez e meça de novo no mesmo cenário.

📖 [Documentação completa da flutter-performance-audit](docs/skills/flutter-performance-audit.md)

</details>

<details>
<summary><strong>✅ flutter-best-practices-review — revisão de especialista sênior</strong></summary>

Revisa código e PR com Effective Dart, widgets, estado imutável, erros tipados, testes, lints, acessibilidade e segurança básica, com comentário acionável e severidade honesta.

**Melhor forma de usar:** aponte o PR ou os arquivos exatos, diga o que a mudança deveria fazer e peça bloqueante, importante e sugestão separados.

📖 [Documentação completa da flutter-best-practices-review](docs/skills/flutter-best-practices-review.md)

</details>

<details>
<summary><strong>🌐 flutter-riverpod-audit — painel SaaS sem vazamento</strong></summary>

A especialista em Riverpod, para mobile, web ou os dois: grafo de providers, ciclo de vida, sessão e tenant, realtime, local-first e telas densas, onde o erro caro é estado velho sobrevivendo à troca de conta.

**Melhor forma de usar:** conte o modelo de tenancy, peça a matriz de tenant/sessão primeiro e confira permissão no servidor, não só botão escondido.

📖 [Documentação completa da flutter-riverpod-audit](docs/skills/flutter-riverpod-audit.md)

</details>

---

## Como a auditoria funciona, sem enrolação

![Como a auditoria funciona: plataforma Android, iOS ou web, mapeia, mede, prioriza, corrige e verifica](assets/fluxo-auditoria.jpg)

0. **Pergunta a plataforma**: mobile, web ou web e mobile. Sem isso, checklist errado para o alvo errado.
1. **Mapeia** a stack real: estado, DI, rotas, dados, testes e CI. Riverpod não vira BLoC, BLoC não vira Riverpod e Clean Architecture não é religião.
2. **Mede** o cenário crítico em profile/release. Debug não prova jank nem ausência dele.
3. **Prioriza** por impacto: P0 é segurança e perda de dados, P3 é melhoria opcional. Sem drama, sem inflar severidade.
4. **Corrige** só com a sua autorização, em lotes pequenos e reversíveis.
5. **Verifica** com teste e medição antes/depois. Se não provou, não declarou vitória.

> **A regra de ouro daqui:** evidência antes de opinião. Achado sem `arquivo:linha`, comando ou medição vira `[CONFIRMAR]`, não conclusão.

---

## Mobile, web ou os dois? A auditoria se adapta 📱🌐

Flutter roda em Android, iOS e web, mas o risco de cada plataforma é diferente. Por isso a primeira pergunta de toda skill é o alvo, com 3 opções, e o checklist muda com a resposta:

| | 📱 Mobile (Android/iOS) | 🌐 Web | 📱🌐 Web e mobile |
|---|---|---|---|
| Navegação | Deep link do sistema, voltar do Android, gesto do iOS | Refresh no meio do fluxo, voltar do navegador, estado na URL | Mesmo fluxo provado dos dois jeitos |
| Vida real | Permissão negada, offline, aparelho fraco, app morto em background | Aba em segundo plano, sessão expirada, várias abas | Troca de conta limpa sessão e cache nas duas plataformas |
| Entrega | Tamanho do app, lojas, rollout gradual | Bundle, carregamento inicial, cache de assets | Web nova não quebra o mobile ainda na versão anterior da loja |
| Performance | Startup e frame em aparelho representativo | Primeira tela útil e bundle no navegador | Baseline separado por plataforma, nunca um número só |

Cada página de documentação detalha essa matriz para a sua skill: [auditoria completa](docs/skills/flutter-code-audit.md), [arquitetura](docs/skills/flutter-architecture-audit.md), [performance](docs/skills/flutter-performance-audit.md), [boas práticas](docs/skills/flutter-best-practices-review.md) e [Riverpod](docs/skills/flutter-riverpod-audit.md).

---

## Antes e depois, do jeito que a gente gosta

![Antes e depois: router gigante, rebuild total e achismo viram rotas por feature, rebuild seletivo e medição](assets/antes-depois.jpg)

Isso não é promessa de marketing, é o que saiu da aplicação real destas skills num painel Flutter Web denso, com Riverpod 3, `go_router`, Dio, Supabase, Design System próprio e conversas em tempo real:

- router monolítico dividido por feature, com guards testáveis;
- conversas com baseline **antes** de qualquer otimização;
- matriz de tenant/sessão provando limpeza de cache, providers e rascunhos;
- lints estritos adotados com baseline, sem faxina total num PR só;
- cliente HTTP com dono claro e CI pesado com escopo e responsável.

O caso completo, anonimizado e sem detalhe sensível do projeto, está em [docs/aplicacao-painel-flutter-web.md](docs/aplicacao-painel-flutter-web.md).

---

## Ecossistema sem bagunça 🧩

![Ecossistema sem bagunça: base oficial, núcleo de auditoria e um complemento, sem pacotão](assets/ecossistema-camadas.jpg)

A gente varreu **224 repositórios** de skills além dos combos já conhecidos, passou pente fino em licença, manutenção, scripts e sobreposição, e fechou um mapa simples:

1. **Base oficial**: `flutter/agent-plugins` cuida de arquitetura, testes e análise estática.
2. **Núcleo de auditoria**: este repo cobre o buraco que a oficial não cobre, performance, auditoria/review e Riverpod.
3. **Um complemento por especialidade**: BLoC, segurança, acessibilidade ou performance medida, só o que o seu projeto pede.

E o que fica de fora? Repo sem licença, pacotão genérico multi-stack e instalador que baixa código sem você ler. O mapa completo, com matriz por stack e política de adoção segura, está em [docs/ecossistema-consolidado.md](docs/ecossistema-consolidado.md). A auditoria dos combos originais está em [docs/auditoria-combos.md](docs/auditoria-combos.md).

---

## Scanner de triagem, seu radar rápido 📡

Quer um primeiro olhar em segundos, sem agente? Tem scanner local, somente leitura, sem rede e sem escrita:

```bash
python3 scripts/flutter_audit_scan.py /caminho/do/projeto-flutter
python3 scripts/flutter_audit_scan.py /caminho/do/projeto-flutter --json
```

Ele aponta arquivo Dart gigante, `setState` espalhado, lista sem virtualização, `shrinkWrap`, `print`, TODO, `dynamic`, force unwrap e duplicidade Dio/http. Sinal não é defeito: é convite para confirmar com contexto. E ele mascara literais no relatório, para segredo nenhum vazar no caminho.

---

## Para quem é, e para quem não é

**É para você se** mantém app Flutter que cresceu, herdou codebase alheia, sofre com tela lenta, vai lançar release, revisa PR de time ou quer o agente trabalhando com método em vez de palpite.

**Não é para você se** procura gerador de telas, template de Clean Architecture para colar em tudo ou promessa de "10x mais rápido" sem medição. Aqui a gente mede primeiro. Chato? Um pouco. Funciona? Muito.

---

## Perguntas que todo mundo faz

**Ele altera meu código?**
Não por padrão. Auditoria é somente leitura. Correção só com a sua autorização, em lotes revisáveis.

**Serve para mobile, web ou os dois?**
Os três. Antes de auditar, a skill pergunta o alvo com 3 opções, mobile, web ou web e mobile, e adapta o checklist e a medição a cada plataforma. Inclusive a especialização `flutter-riverpod-audit`, que atende mobile, web ou os dois e confirma o alvo do mesmo jeito.

**Preciso usar Riverpod?**
Não. A skill de arquitetura detecta o padrão real, BLoC, Cubit, Provider, GetX ou legado, e audita o que existe. Só a especialização `flutter-riverpod-audit` é Riverpod, e ela diz isso no nome.

**Substitui a skill oficial do Flutter?**
Não, complementa. A oficial é a base; este núcleo cobre performance, auditoria e Riverpod, que ela não cobre.

**Posso confiar no relatório?**
Cada achado carrega evidência verificável e severidade honesta. O que não deu para provar vem marcado `[CONFIRMAR]`. Você decide com prova, não com fé.

---

## Quem fez isso aqui 👋

Sou **Jheime Silveira**, especialista mobile Flutter com mais de 8 anos de Flutter em apps financeiros e corporativos de alta escala, arquitetura mobile, Design Systems, SDUI, observabilidade e CI/CD.

Este repo nasceu de uma pergunta simples: por que a gente aceita auditoria de IA no achismo, se no código a gente exige evidência? A resposta virou estas 5 skills, a varredura do ecossistema e o método que eu uso nos meus projetos.

Se isso te poupou uma tarde de caça ao gargalo, deixa uma ⭐ e me conta o que a auditoria achou no seu projeto. Feedback e issue são bem-vindos, com evidência, claro. 😉

---

## Onde ficam as referências da auditoria 📁

Auditoria somente leitura não salva nada. Mas quando você pede para salvar o relatório, nada de arquivo solto perdido na raiz do repo: tudo fica **concentrado** em um lugar só, por feature e versão, no mesmo espírito dos path templates do [AgentSpec](https://github.com/jheimes-silveira/agent-spec):

```text
docs/audits/features/{feature_name}/{version}/
  README.md                                  # índice da auditoria
  audit-{skill}-{YYYY-MM-DD}.md              # relatório
  baseline-{YYYY-MM-DD}.md                   # medições, quando houver
  evidence/                                  # capturas, traces e anexos
```

Exemplo real: a auditoria de performance da feature de conversas mora em `docs/audits/features/conversas/v1/`, e a rodada seguinte de acompanhamento continua na mesma versão. Versão nova, `v2`, só quando você pede uma auditoria completa nova ou o escopo muda de verdade.

E o local é **seu**: ele é configurável no arquivo de rules [`rules/flutter-audit-rules.md`](rules/flutter-audit-rules.md), na chave `audit.output.dir`. Quer concentrar junto das specs, em `docs/specs/features/{feature_name}/{version}/audits/`? Edita a rule e pronto, as skills seguem o novo caminho sem tocar no texto delas. O wizard de instalação já copia esse arquivo de rules para o seu projeto, editável do seu jeito.

## Estrutura do repo

```text
skills/
  flutter-code-audit/            # orquestra a auditoria completa
  flutter-architecture-audit/    # camadas, fronteiras e dívida
  flutter-performance-audit/     # medição antes de otimização
  flutter-best-practices-review/ # Effective Dart, testes e PR
  flutter-riverpod-audit/      # Riverpod mobile e web, sessão e realtime
INSTALL.md                     # wizard de instalação guiado pelo agente
rules/
  flutter-audit-rules.md         # caminho de salvamento editável (audit.output.dir)
docs/
  skills/                        # documentação interativa de cada skill
  ecossistema-consolidado.md     # o mapa completo de referência
  auditoria-combos.md            # forças, limites e riscos dos combos
  aplicacao-painel-flutter-web.md
examples/
  relatorio-exemplo.md
  evals.md                       # casos de disparo das skills
scripts/
  flutter_audit_scan.py          # scanner somente leitura
  validate_skills.py
tests/
assets/
```

## Validação

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

## Licença e atribuição

MIT, usa sem medo. Veja [LICENSE](LICENSE) e [NOTICE.md](NOTICE.md). As skills são texto original de síntese; os repositórios auditados são citados como referência, sem cópia do conteúdo deles.
