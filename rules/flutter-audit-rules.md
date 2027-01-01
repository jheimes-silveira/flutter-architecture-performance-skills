---
trigger: model_decision
description: Onde salvar as referências das auditorias Flutter e como resolver o caminho audit.output.dir
---

# Flutter Audit — rules

Arquivo de configuração das skills de auditoria Flutter. **Edite à vontade**:
as skills leem estes valores antes de salvar qualquer referência de auditoria,
no mesmo espírito dos path templates do AgentSpec. Mudou aqui, mudou o
comportamento, sem tocar no texto das skills.

## Paths de saída

- **audit.output.dir**: `/docs/audits/features/{feature_name}/{version}/`
- **audit.report.pattern**: `audit-{skill}-{YYYY-MM-DD}.md`
- **audit.evidence.dir**: `/docs/audits/features/{feature_name}/{version}/evidence/`
- **audit.baseline.pattern**: `baseline-{YYYY-MM-DD}.md`
- **audit.index_file**: `/docs/audits/features/{feature_name}/{version}/README.md`

## Variáveis

| Variável | Significado | Exemplo |
|---|---|---|
| `{feature_name}` | Feature auditada, kebab-case minúsculo sem acento. Auditoria do app inteiro usa o slug do projeto. | `conversas`, `checkout`, `meu-app` |
| `{version}` | Versão incremental da auditoria daquela feature | `v1`, `v2` |
| `{skill}` | Skill que gerou o relatório | `flutter-performance-audit` |
| `{YYYY-MM-DD}` | Data da auditoria | `2027-01-01` |

## Regras

- Toda referência de auditoria salva — relatório, evidências, baselines,
  capturas, traces e acompanhamentos — fica **concentrada** em
  `audit.output.dir`. Nada de relatório solto na raiz do repo nem em `docs/`
  sem feature e versão.
- Auditoria somente leitura **não salva nada** por padrão. Só grava quando a
  pessoa pedir para salvar o relatório ou as referências.
- Nova rodada da mesma feature reaproveita a versão vigente para
  acompanhamento e só abre `{version}` nova quando a pessoa pedir nova
  auditoria completa ou quando o escopo mudar de forma relevante. Em dúvida,
  pergunte.
- `{feature_name}` ambíguo se confirma com a pessoa antes de criar pasta.
  Nunca invente feature nem versão.
- Para mudar o local de salvamento, edite `audit.output.dir` (e os derivados)
  neste arquivo. Mantenha o prefixo `/` para caminho a partir da raiz do
  projeto. Exemplo, concentrando junto das specs:

  ```markdown
  - **audit.output.dir**: `/docs/specs/features/{feature_name}/{version}/audits/`
  ```

- Se este arquivo de rules não existir no projeto, vale o padrão
  `/docs/audits/features/{feature_name}/{version}/`.
