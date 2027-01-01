# Flutter sob auditoria 🔍

![Flutter sob auditoria: arquitetura, performance e boas práticas](assets/hero-flutter-auditoria.jpg)

> **Seu agente de IA sabe escrever Flutter. Mas ele sabe auditar?**

Sabe aquela sensação de que o app "ficou lento do nada", a feature nova não tem onde morar e o PR virou discussão de gosto? Pois é. Este repositório existe para acabar com o achismo.

Aqui tem **5 skills de agente** que transformam auditoria Flutter em processo: detectar a stack real, medir antes de otimizar, apontar evidência `arquivo:linha` e entregar plano em lotes pequenos e reversíveis. Sem impor stack, sem reescrever seu app e sem prometer ganho que ninguém mediu.

Funciona no Claude Code, OpenCode, Codex, Cursor e em qualquer agente que leia o padrão Agent Skills (`SKILL.md`).

**Em 30 segundos:** instala, pede a auditoria e recebe veredito, achados priorizados e o que **não** mexer agora. Simples assim.

---

## Comece em 3 passos 🚀

![Comece em 3 passos: instala, pede a auditoria, recebe o plano](assets/comece-3-passos.jpg)

**1. Instala**

```bash
npx skills add jheimes-silveira/flutter-architecture-performance-skills
```

Quer só uma? Sem problema:

```bash
npx skills add jheimes-silveira/flutter-architecture-performance-skills --skill flutter-performance-audit
```

**2. Pede a auditoria** (copia e cola, vai por mim)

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

![5 skills, 1 missão: auditoria, arquitetura, performance, boas práticas e web com Riverpod](assets/cinco-skills.jpg)

| Skill | Ela resolve | Você pede assim |
|---|---|---|
| 🔍 `flutter-code-audit` | Auditoria completa e deduplicada, com plano em lotes | “Audita esse projeto antes da release, somente leitura” |
| 🏗️ `flutter-architecture-audit` | Camadas, features, estado, DI, rotas e fronteiras | “Essa feature escala ou virou dívida?” |
| ⚡ `flutter-performance-audit` | Jank, rebuild, lista, imagem, rede, cache e Flutter Web | “A tela de conversas trava; mede e acha o gargalo” |
| ✅ `flutter-best-practices-review` | Effective Dart, widgets, erros, testes, lints e PR | “Revisa esse PR como especialista sênior” |
| 🌐 `flutter-web-riverpod-audit` | Painel SaaS web: Riverpod 3, go_router, multi-tenancy, realtime e local-first | “Audita meu painel Flutter Web com Riverpod” |

Cada achado tem **um dono**. Nada de três skills apontando o mesmo problema com nomes diferentes e você no meio do fogo cruzado.

---

## Como a auditoria funciona, sem enrolação

![Como a auditoria funciona: mapeia, mede, prioriza, corrige e verifica](assets/fluxo-auditoria.jpg)

1. **Mapeia** a stack real: estado, DI, rotas, dados, testes e CI. Riverpod não vira BLoC, BLoC não vira Riverpod e Clean Architecture não é religião.
2. **Mede** o cenário crítico em profile/release. Debug não prova jank nem ausência dele.
3. **Prioriza** por impacto: P0 é segurança e perda de dados, P3 é melhoria opcional. Sem drama, sem inflar severidade.
4. **Corrige** só com a sua autorização, em lotes pequenos e reversíveis.
5. **Verifica** com teste e medição antes/depois. Se não provou, não declarou vitória.

> **A regra de ouro daqui:** evidência antes de opinião. Achado sem `arquivo:linha`, comando ou medição vira `[CONFIRMAR]`, não conclusão.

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
2. **Núcleo de auditoria**: este repo cobre o buraco que a oficial não cobre, performance, auditoria/review e Riverpod/Web.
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

**Preciso usar Riverpod?**
Não. A skill de arquitetura detecta o padrão real, BLoC, Cubit, Provider, GetX ou legado, e audita o que existe. Só a especialização web é Riverpod, e ela diz isso no nome.

**Substitui a skill oficial do Flutter?**
Não, complementa. A oficial é a base; este núcleo cobre performance, auditoria e Riverpod/Web, que ela não cobre.

**Posso confiar no relatório?**
Cada achado carrega evidência verificável e severidade honesta. O que não deu para provar vem marcado `[CONFIRMAR]`. Você decide com prova, não com fé.

---

## Quem fez isso aqui 👋

Sou **Jheime Silveira**, especialista mobile Flutter com mais de 8 anos de Flutter em apps financeiros e corporativos de alta escala, arquitetura mobile, Design Systems, SDUI, observabilidade e CI/CD.

Este repo nasceu de uma pergunta simples: por que a gente aceita auditoria de IA no achismo, se no código a gente exige evidência? A resposta virou estas 5 skills, a varredura do ecossistema e o método que eu uso nos meus projetos.

Se isso te poupou uma tarde de caça ao gargalo, deixa uma ⭐ e me conta o que a auditoria achou no seu projeto. Feedback e issue são bem-vindos, com evidência, claro. 😉

---

## Estrutura do repo

```text
skills/
  flutter-code-audit/            # orquestra a auditoria completa
  flutter-architecture-audit/    # camadas, fronteiras e dívida
  flutter-performance-audit/     # medição antes de otimização
  flutter-best-practices-review/ # Effective Dart, testes e PR
  flutter-web-riverpod-audit/    # painel web, tenant e realtime
docs/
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
