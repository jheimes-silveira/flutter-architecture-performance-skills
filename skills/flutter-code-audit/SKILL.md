---
name: flutter-code-audit
description: Orquestra auditoria completa de código Flutter/Dart unindo arquitetura, performance, boas práticas, testes, segurança básica e CI, com relatório deduplicado, severidades, plano em lotes e verificação. Use para auditar projeto, branch ou codebase inteiro antes de release/refatoração (full audit, code audit). Não use para review rápido de diff pequeno, que é de flutter-best-practices-review.
---

# Flutter Code Audit

Esta skill orquestra as demais. Ela não substitui evidência nem medição.

## Pergunta de plataforma, antes de auditar

Antes de qualquer análise, pergunte ao usuário qual é o alvo da auditoria, com estas 3 opções:

1. **Mobile** (Android e/ou iOS)
2. **Web** (Flutter Web)
3. **Web e mobile** (mesmo código nas duas plataformas)

Regras da pergunta:

- Se o usuário já disse a plataforma no pedido, não pergunte de novo: confirme em uma linha e siga.
- Se o repositório só tem uma plataforma (por exemplo, sem pasta `web/` ou sem `android/`/`ios/`), aponte o que detectou e confirme a opção em vez de assumir em silêncio.
- Registre a escolha no relatório. Achado de plataforma fora do escopo escolhido não entra, nem como sugestão.
- **Mobile**: audite startup, permissões, ciclo de vida, offline, platform channels, tamanho do app, lojas e performance em aparelho real ou representativo.
- **Web**: audite bundle e carregamento inicial, refresh e deep link, estado na URL, responsividade, acessibilidade no navegador e cache do navegador.
- **Web e mobile**: audite o código compartilhado uma vez e o delta de cada plataforma separado; aponte onde a divergência deveria morar (conditional import, interface de plataforma) e onde ela vazou para a feature. Baseline de performance é um por plataforma, nunca um número só para as duas.

## Escopo e segurança

1. Confirme alvo: projeto inteiro, feature, branch, PR ou diff.
2. Comece somente leitura. Correção só com autorização e em lotes revisáveis.
3. Nunca copie segredo, token, dado pessoal ou payload real para o relatório. Se encontrar segredo, reporte local e tipo, sem o valor, e recomende rotação.
4. Não execute script de terceiro sem ler o que ele faz. Prefira comandos oficiais do projeto.
5. Registre commit/versão auditada e o que ficou fora do escopo.

## Sequência

1. **Inventário**: stack, plataformas, estado/DI, features, packages, rotas, dados, testes e CI.
2. **Baseline**: `flutter analyze`, testes relevantes e métricas de performance do cenário crítico.
3. **Arquitetura**: aplique `flutter-architecture-audit`.
4. **Performance**: aplique `flutter-performance-audit`, separando medido de suspeita.
5. **Boas práticas**: aplique `flutter-best-practices-review`.
6. **Risco transversal**: permissões, multi-tenancy, sessão, logs, dependências e release.

Se alguma skill irmã não estiver instalada no agente, não trave: aplique o checklist mínimo dela a partir desta skill, declare a limitação no relatório e recomende instalar o conjunto completo. Um achado tem um dono; quando duas skills discordarem, vence a documentação oficial, depois este núcleo, depois complemento de terceiro.
7. **Deduplicação**: um achado por causa raiz, mesmo se aparecer em três checklists.
8. **Plano**: lotes pequenos, reversíveis, com aceite, teste, métrica e rollback.

## Severidade

- **P0**: segurança, privacidade, perda de dados ou release inviável.
- **P1**: defeito/gargalo provável com impacto alto.
- **P2**: dívida relevante de manutenção ou qualidade.
- **P3**: melhoria opcional.

Cada achado precisa de evidência, impacto, correção mínima e forma de verificar. Achado sem evidência vira pergunta `[CONFIRMAR]`, não conclusão.

## Saída

```markdown
# Auditoria Flutter — [alvo e versão]

## Veredito executivo
[Estado geral, maior força, maior risco, recomendação]

## Escopo e baseline
- Auditado:
- Fora do escopo:
- Comandos e resultados:
- Métricas:

## Achados priorizados
| Sev. | Achado | Evidência | Impacto | Correção mínima |
|---|---|---|---|---|

## Plano em lotes
### Lote 0 — contenção
### Lote 1 — correção de maior impacto
### Lote 2 — estrutura e qualidade
### Lote 3 — opcionais

## Não mexer agora
## Perguntas [CONFIRMAR]
```

## Gate de conclusão

Não declare auditoria completa se:

- o alvo ou a versão não foram identificados;
- analyze/testes não rodaram e isso não foi declarado;
- performance foi julgada sem baseline nem ressalva;
- achados não têm evidência verificável;
- o plano mistura contenção urgente com refatoração opcional.

## Onde salvar as referências da auditoria

Auditoria somente leitura não salva nada por padrão. Quando a pessoa pedir para salvar o relatório ou as referências, concentre **tudo** — relatório, evidências, baselines, capturas, traces e acompanhamentos — em um único lugar, no mesmo espírito dos path templates do AgentSpec:

```text
docs/audits/features/{feature_name}/{version}/
  README.md                                  # índice da auditoria
  audit-{skill}-{YYYY-MM-DD}.md              # relatório
  baseline-{YYYY-MM-DD}.md                   # medições, quando houver
  evidence/                                  # capturas, traces e anexos
```

- `{feature_name}` é a feature auditada em kebab-case minúsculo sem acento; auditoria do app inteiro usa o slug do projeto. `{version}` é `v` + número incremental (`v1`, `v2`).
- O local é **editável em rules**: se o projeto tiver `flutter-audit-rules.md` com a chave `audit.output.dir`, resolva o caminho a partir dela, substituindo as variáveis. Sem rules, vale o padrão acima. Nunca espalhe referência de auditoria na raiz do repo nem em `docs/` sem feature e versão.
- Nova rodada da mesma feature reaproveita a versão vigente para acompanhamento; versão nova só com pedido de nova auditoria completa ou mudança relevante de escopo. Feature ou versão ambígua se confirma com a pessoa antes de criar pasta, nunca se inventa.

## Referências oficiais

- Ecossistema e política de adoção: `docs/ecossistema-consolidado.md` deste repo.
- Base oficial: https://github.com/flutter/agent-plugins
- Formato de skill: https://agentskills.io/specification
