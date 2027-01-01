# Ecossistema consolidado de skills Flutter/Dart

Retrato verificado em 2027-01-01, a partir de 18 buscas no GitHub (224 repos únicos novos fora da lista inicial), das fontes oficiais e do pente fino nas skills deste repo. Estrelas e datas são o retrato daquele dia, não prova de qualidade. Reauditoria recomendada a cada 90 dias ou quando um repo adotado mudar de licença, mantenedor ou scripts.

## Veredito em uma frase

Instale pouco e com dono por tema: **base oficial Flutter/Dart + núcleo de auditoria deste repo + no máximo um complemento por especialidade**. Pacotão genérico, repo sem licença e script sem pin não entram como dependência.

## Por que este núcleo existe

A varredura confirmou a lacuna oficial: não há skill oficial de **performance**, de **auditoria/review** nem de **Riverpod/Flutter Web**. Riverpod e BLoC oficiais também não publicam skills. É esse buraco, e só ele, que as 5 skills deste repo preenchem, citando a documentação oficial como fonte normativa.

## Camada 1 — base oficial (instalar)

| Fonte | O que traz | Regra |
|---|---|---|
| [flutter/agent-plugins](https://github.com/flutter/agent-plugins) ★ 3.296, BSD | 25 skills: 10 Flutter + 15 Dart, incluindo `flutter-apply-architecture-best-practices`, testes, roteamento declarativo, análise estática | É a base. Arquitetura, testes e análise estática têm dono oficial |
| [dart-lang/skills](https://github.com/dart-lang/skills) ★ 584, BSD-3 | As mesmas 15 skills Dart do item acima | **Não instalar junto** com `flutter/agent-plugins`: duplicação pura. Só faz sentido em projeto Dart sem Flutter |
| [agentskills.io](https://agentskills.io/specification) | Especificação do formato `SKILL.md`: frontmatter, descrição com gatilho, progressive disclosure, corpo < 500 linhas | Padrão de qualidade que este repo segue |

Documentação normativa que toda skill deve citar em vez de reinventar:

- Arquitetura: https://docs.flutter.dev/app-architecture/guide e https://docs.flutter.dev/app-architecture/recommendations — UI/Data, MVVM, repository como fonte da verdade, camada de domínio só condicional. Skill que impõe Clean Architecture completa sem essa ressalva é mais rígida que a fonte oficial.
- Performance: https://docs.flutter.dev/perf/best-practices , https://docs.flutter.dev/perf/ui-performance e https://docs.flutter.dev/perf/web-performance — medir em profile/release, nunca em debug.
- Effective Dart: https://dart.dev/effective-dart — Style, Documentation, Usage, Design, com lint correspondente.

## Camada 2 — núcleo de auditoria (este repo)

| Skill | Dona de | Não usar para |
|---|---|---|
| `flutter-code-audit` | Orquestrar auditoria completa, deduplicar, priorizar P0–P3, plano em lotes | Review rápido de diff pequeno |
| `flutter-architecture-audit` | Fronteiras, camadas, estado/DI, modularização, dívida arquitetural | Jank, rebuild, bundle |
| `flutter-performance-audit` | Baseline, jank, rebuild, listas, memória, rede, bundle web | Decisão de camadas ou convenção de código |
| `flutter-best-practices-review` | Effective Dart, widgets, erros, testes, lints, qualidade de PR | Auditoria completa de codebase |
| `flutter-riverpod-audit` | Delta Riverpod em mobile e web: grafo de providers, ciclo de vida, tenant, sessão, realtime, cache local-first, telas densas | Arquitetura/performance genéricas, que ela delega às irmãs |

Regra de composição: um achado tem um dono. Quando duas skills discordam, vence nesta ordem: documentação oficial, núcleo deste repo, complemento de terceiro.

## Camada 3 — complementos opcionais (um por especialidade)

Só instale o que o projeto pede, depois de ler o `SKILL.md` e os scripts, fixando commit auditado.

| Especialidade | Complemento | Por quê | Cuidado |
|---|---|---|---|
| BLoC, segurança estática, processo | [VeryGoodOpenSource/vgv-ai-flutter-plugin](https://github.com/VeryGoodOpenSource/vgv-ai-flutter-plugin) ★ 190, MIT | Referência de processo: evals, testes, `SECURITY.md`; cobre BLoC com autoridade | Viés BLoC; sem performance dedicada |
| Boas práticas e review | [evanca/flutter-ai-rules](https://github.com/evanca/flutter-ai-rules) ★ 688, MIT | `flutter-best-practices`, `code-review`, `effective-dart` | Fluxo de postar comentário com token só com opt-in explícito |
| Performance com evidência | [imvamoss/flox](https://github.com/imvamoss/flox) ★ 5, MIT; [no-hup/unjank](https://github.com/no-hup/unjank) ★ 2, MIT | Medição de frame/CPU e tracking de jank, em vez de só checklist | Novos, adoção mínima; auditar o código da CLI antes de rodar |
| Riverpod sem codegen | [Ethiel97/flutter-clean-riverpod-skills](https://github.com/Ethiel97/flutter-clean-riverpod-skills) ★ 10, MIT | Riverpod 3 sem codegen + erros com Result | Adoção baixa |
| Riverpod com codegen | [sgaabdu4/building-flutter-apps](https://github.com/sgaabdu4/building-flutter-apps) ★ 27, MIT | Clean Arch + Riverpod 3 codegen + Freezed, com evals | Prescreve codegen/Freezed; só se for o padrão do projeto |
| Segurança mobile | [Harishwarrior/flutter-claude-skills](https://github.com/Harishwarrior/flutter-claude-skills) ★ 75, MIT | Checker OWASP mobile + testes | Manutenção espaçada |
| Acessibilidade | [conalyz/conalyz_cli](https://github.com/conalyz/conalyz_cli) ★ 16, MIT | Acessibilidade WCAG executável, buraco real do ecossistema | Ferramenta nova |
| Código morto | [SimformSolutionsPvtLtd/flutter-ai-skills](https://github.com/SimformSolutionsPvtLtd/flutter-ai-skills) ★ 8, MIT | `flutter-unused-audit` e `flutter-upgrade` de consultoria Flutter | Só 2 skills |
| Migração de SDK | [RandalSchwartz/dart-sdk-skills](https://github.com/RandalSchwartz/dart-sdk-skills) ★ 43, MIT | Changelog de SDK Dart/Flutter e minSdk | Nicho migração |
| Dart/CLI | [kevmoo/dash_skills](https://github.com/kevmoo/dash_skills) ★ 150, Apache-2.0 | Boas práticas e profiling Dart | Não cobre jank de UI |
| Cobertura ampla pt-BR | [viniprati/Flutter-AI-Skills](https://github.com/viniprati/Flutter-AI-Skills) ★ 12, MIT | 33 skills nos temas deste repo, em português | Largura maior que a prova; usar como leitura, não como base |

Referências de leitura, sem instalar: `abdelrahman-abied/flutter-pro-skills` (checkers fortes, repo novo com scripts grandes), `candraprasetya/fluxterprise-skills` (auditores longos, sobreposição), `zakariaf/Flutter-Skills` (stack Riverpod imposta), `gabuldev/flutter-skills` e `MADTeacher/mad-agents-skills` (convenções de time específico).

## Camada 4 — evitar como base

- **Sem licença declarada** (ler como referência, nunca copiar texto): `RobertAlvv/flutter-skills`, `kamranbekirovyz/skills`, `tayormi/flutter-map`, `cleydson/flutter-claude-code`, `junsuk5/survival-flutter-skills`, `Quegenx/agent-skills`, `vp-k/flutter-craft`, `Piinks/flutter-skills`.
- **Pacotão genérico multi-stack**: `HoangNguyen0403/agent-skills-standard` ★ 605, `Mindrally/skills` ★ 340 e `ariaramin/flutter-skills` — Flutter é uma fatia, qualidade desigual e stack prescrita.
- **Instalador próprio sem auditoria**: qualquer repo com `install.sh` ou instalador que baixa código. Ler, pinar commit e só então decidir.
- **Duplicação oficial**: `dart-lang/skills` junto de `flutter/agent-plugins`.
- **Ação externa por padrão**: skill que posta review, chama rede ou pede token sem opt-in explícito e escopo mínimo.

## Matriz de decisão por stack

| Stack do projeto | Instalar | Opcional | Não instalar junto |
|---|---|---|---|
| Flutter Web + Riverpod (painel/SaaS) | Oficial + núcleo completo | Ethiel97 (sem codegen) ou sgaabdu4 (com codegen), flox/unjank | zakariaf e outro pacotão Riverpod ao mesmo tempo |
| Mobile + Riverpod | Oficial + núcleo sem a skill web | Ethiel97/sgaabdu4, conalyz | VGV inteiro se não houver BLoC |
| Mobile + BLoC/Cubit | Oficial + arquitetura, performance, boas práticas | VGV (`bloc`, `static-security`, `testing`) | Skills que prescrevem Riverpod |
| Provider/GetX/legado | Oficial + arquitetura e boas práticas | evanca | Qualquer skill que imponha migração de estado sem detectar o padrão real |
| Package/monorepo | Oficial + boas práticas | dash_skills, RandalSchwartz para SDK | Skill de app com opinião de telas/rotas |
| Dart puro/CLI | `dart-lang/skills` | dash_skills | `flutter/agent-plugins` inteiro |

## Política de adoção segura

Eliminatório, sem exceção: sem licença; script que baixa e executa código remoto; pedido de token/credencial sem opt-in; escrita fora do projeto; instrução para ignorar regras do usuário.

Antes de adotar qualquer complemento:

1. Ler o `SKILL.md` inteiro e todo script executável (rede, subprocesso, leitura de ambiente, escrita).
2. Fixar commit ou tag auditada. Nunca instalar por branch móvel.
3. Testar em projeto descartável e conferir o que a skill dispara.
4. Um dono por tema: se a oficial já cobre, a de terceiro não entra.
5. Ação externa (postar, rede, token) só com autorização explícita para aquela ação.
6. Reauditar a cada 90 dias: licença, mantenedor, scripts e último push. Mudou sem explicação, sai do ecossistema.

## Validação deste repo

- Frontmatter e estrutura: `python3 scripts/validate_skills.py`.
- Scanner somente leitura com testes: `python3 -m unittest discover -s tests -v`.
- Casos de disparo e saída esperada: `examples/evals.md`.
- Instalação limpa deve ser verificada a cada release antes de documentar comando novo.

## Ciclo de vida

- Versão das skills no `CHANGELOG.md`; mudança de gatilho ou de regra é mudança maior.
- Nova skill só entra com buraco provado na varredura, dono claro e eval de disparo.
- Skill que a oficial passar a cobrir é aposentada e vira referência no documento, não concorrente.
