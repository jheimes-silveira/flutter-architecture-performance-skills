# Changelog

## Não lançado

- Wizard de instalação: toda pergunta abre as opções numeradas em formato de múltiplas escolhas, usando a interface de opções do agente quando existe, incluindo perguntas extras de conflito e ambiente desconhecido; escolher skills uma a uma virou lista de múltipla seleção.

- Skill `flutter-web-riverpod-audit` renomeada para `flutter-riverpod-audit`, genérica para mobile, web ou os dois, e reestruturada: detecção de versão e estilo, inventário e grafo de providers, árvore de decisão de tipos, `ref`, ciclo de vida e family, assíncrono e retry, sessão/tenant, rotas, realtime/local-first, delta por plataforma, testes/lint e anti-padrões. Quem instalou com o nome antigo deve reinstalar ou renomear a pasta.

- Wizard de instalação com opção Antigravity (IDE do Google): skills em `.agents/skills/` no projeto e `~/.gemini/config/skills/` no global, rules em `.agents/rules/`.

- Referências de auditoria salvas concentradas em `docs/audits/features/{feature_name}/{version}/`, com caminho editável na chave `audit.output.dir` de `rules/flutter-audit-rules.md`, no mesmo espírito dos path templates do AgentSpec; wizard pergunta se instala as rules.

- Ecossistema consolidado de referência em `docs/ecossistema-consolidado.md`, após varredura de 224 repos novos e pente fino nas skills.
- Fronteiras explícitas entre as 5 skills, com gatilho negativo nas descrições e regra de dono do achado.
- Referências oficiais de arquitetura, performance e Effective Dart dentro das skills.
- Scanner mascara literais no detalhe, ignora código gerado e não confunde `!=` com force unwrap.
- Evals de disparo em `examples/evals.md`, `SECURITY.md` e `CONTRIBUTING.md`.

## 0.1.0 — 2027-01-01

- 5 skills de auditoria Flutter, auditoria dos combos, aplicação anonimizada, README com imagens e scanner somente leitura testado.
