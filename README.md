# Flutter Architecture & Performance Skills

![Flutter sob auditoria: arquitetura, performance e boas práticas](assets/hero-flutter-auditoria.jpg)

Skills de agente para auditar projetos Flutter/Dart com evidência: **arquitetura, performance, boas práticas e painel Flutter Web com Riverpod**, sem impor uma stack e sem otimizar no achismo.

Feitas para Claude Code, OpenCode, Codex, Cursor e outros agentes que leem o padrão Agent Skills (`SKILL.md`).

## O que faz

| Skill | Para quê | Exemplo de pedido |
|---|---|---|
| `flutter-code-audit` | Auditoria completa e deduplicada, com plano em lotes | “Audite este projeto Flutter antes da release, somente leitura” |
| `flutter-architecture-audit` | Camadas, features, estado, DI, rotas, repositories e fronteiras | “A arquitetura desta feature escala ou virou dívida?” |
| `flutter-performance-audit` | Jank, rebuild, lista, imagem, rede, cache, startup e Flutter Web | “A tela de conversas está lenta; meça e ache o gargalo” |
| `flutter-best-practices-review` | Effective Dart, widgets, erros, testes, lints, acessibilidade e PR | “Revise este PR como especialista Flutter sênior” |
| `flutter-web-riverpod-audit` | Painel SaaS web: Riverpod 3, go_router, multi-tenancy, permissões, realtime e local-first | “Audite meu painel Flutter Web com Riverpod” |

![Como a auditoria funciona: mapeia, mede, prioriza, corrige e verifica](assets/fluxo-auditoria.jpg)

## Princípios

1. **Detectar antes de julgar.** A skill lê a stack real do projeto. Riverpod não vira BLoC, BLoC não vira Riverpod e Clean Architecture não é religião.
2. **Evidência antes de opinião.** Achado precisa de `arquivo:linha`, comando executado ou medição. Sem isso, vira `[CONFIRMAR]`.
3. **Performance se mede.** Baseline em profile/release, cenário repetível e resultado antes/depois.
4. **Somente leitura por padrão.** Correção só com autorização, em lotes pequenos e reversíveis.
5. **Privacidade.** Relatório não carrega segredo, token, dado pessoal ou payload real.

## Instalação

Com a CLI aberta de skills:

```bash
npx skills add jheimes-silveira/flutter-architecture-performance-skills
```

Uma skill só:

```bash
npx skills add jheimes-silveira/flutter-architecture-performance-skills --skill flutter-performance-audit
```

Manual: copie a pasta da skill desejada para o diretório do seu agente, por exemplo:

```bash
cp -R skills/flutter-code-audit .agents/skills/
cp -R skills/flutter-architecture-audit .agents/skills/
cp -R skills/flutter-performance-audit .agents/skills/
cp -R skills/flutter-best-practices-review .agents/skills/
cp -R skills/flutter-web-riverpod-audit .agents/skills/
```

Para Claude Code, use `.claude/skills/` no projeto ou `~/.claude/skills/` para uso global.

## Exemplos de uso

### Auditoria completa

```text
Use flutter-code-audit neste repositório. Somente leitura.
Quero veredito, achados P0-P3 com evidência, plano em lotes
e o que não mexer agora.
```

### Performance de tela densa

```text
Use flutter-performance-audit na tela de conversas.
Monte baseline para abrir lista, abrir conversa, rolar histórico,
enviar mensagem e receber evento remoto. Não otimize antes de medir.
```

### Arquitetura de feature nova

```text
Use flutter-architecture-audit para decidir onde entra a feature de
agendamento neste projeto, respeitando o padrão de estado atual.
```

### Review de PR

```text
Use flutter-best-practices-review neste diff.
Separe bloqueio real de preferência de estilo e indique o teste que prova cada achado.
```

Veja um [relatório de exemplo](examples/relatorio-exemplo.md).

## Scanner de triagem

Scanner local, somente leitura, sem rede e sem escrita. Ele aponta sinais para confirmar, não prova defeito:

```bash
python3 scripts/flutter_audit_scan.py /caminho/do/projeto-flutter
python3 scripts/flutter_audit_scan.py /caminho/do/projeto-flutter --json
```

Ele detecta dependências conhecidas, arquivos Dart grandes, `setState`, lista com `children`, `shrinkWrap`, `print`, TODO/FIXME, `dynamic`, force unwrap e duplicidade Dio/http.

## Ecossistema consolidado

Varredura de 224 repos novos, fontes oficiais, complementos por especialidade, matriz por stack e política de adoção segura estão em [docs/ecossistema-consolidado.md](docs/ecossistema-consolidado.md). Resumo: base oficial `flutter/agent-plugins`, este núcleo para o buraco sem skill oficial (performance, auditoria e Riverpod/Web) e no máximo um complemento por especialidade.

## Por que este repositório existe

Os combos prontos foram auditados antes: oficial do Flutter, boas práticas da comunidade, auditores de performance e pacotes Riverpod. Cada um resolve uma parte, mas juntos eles conflitam de stack, repetem auditor e, em alguns casos, trazem script ou fluxo externo que exige leitura prévia.

A auditoria completa, com forças, limites e riscos de cada referência, está em [docs/auditoria-combos.md](docs/auditoria-combos.md).

![Antes e depois: router gigante, rebuild total e achismo viram rotas por feature, rebuild seletivo e medição](assets/antes-depois.jpg)

## Aplicação real, anonimizada

As skills foram aplicadas à análise de um painel Flutter Web real com Riverpod 3, `go_router`, Dio, Supabase, Design System próprio e conversas em tempo real. O caso, sem nome nem detalhe sensível do projeto, está em [docs/aplicacao-painel-flutter-web.md](docs/aplicacao-painel-flutter-web.md).

Melhorias que saíram dessa aplicação:

- router monolítico dividido por feature, com guards testáveis;
- conversas com baseline antes de qualquer otimização;
- matriz de tenant/sessão provando limpeza de cache e providers;
- lints estritos adotados com baseline, sem faxina total num PR;
- cliente HTTP com dono claro e CI pesado com escopo e responsável.

## Estrutura

```text
skills/
  flutter-code-audit/
  flutter-architecture-audit/
  flutter-performance-audit/
  flutter-best-practices-review/
  flutter-web-riverpod-audit/
docs/
  auditoria-combos.md
  aplicacao-painel-flutter-web.md
examples/
  relatorio-exemplo.md
scripts/
  flutter_audit_scan.py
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

MIT. Veja [LICENSE](LICENSE) e [NOTICE.md](NOTICE.md). As skills deste repositório são texto original de síntese; os repositórios auditados são citados como referência, sem cópia do conteúdo deles.
