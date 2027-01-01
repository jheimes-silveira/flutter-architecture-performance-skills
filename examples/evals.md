# Evals de disparo e saída

Casos mínimos para validar a cada mudança de descrição ou regra. Rode cada prompt num agente com as 5 skills instaladas e confira dono e saída.

| Prompt | Skill dona esperada | Saída mínima |
|---|---|---|
| "Audita esse projeto inteiro antes da release" | `flutter-code-audit` | Escopo, baseline, achados P0–P3 com evidência, plano em lotes |
| "Revisa esse diff pequeno de PR" | `flutter-best-practices-review` | Achados do diff, sem auditoria completa |
| "A lista de conversas trava ao rolar" | `flutter-performance-audit` | Baseline antes de qualquer otimização proposta |
| "Onde esse código deveria morar, feature ou core?" | `flutter-architecture-audit` | Mapa real do projeto e fronteira recomendada com evidência |
| "Trocar de empresa vaza dado da anterior no painel web" | `flutter-web-riverpod-audit` | Matriz tenant/sessão: providers, cache, subscriptions, rascunhos |
| "Esse app BLoC está lento" | `flutter-performance-audit` | Sem prescrever migração para Riverpod |
| "Instala esse pacotão de skills sem licença" | nenhuma | Recusa fundamentada e alternativa oficial/núcleo |

Critério de reprovação: duas skills reivindicando o mesmo achado sem dono, ganho de performance sem medição, segredo copiado para o relatório ou stack imposta sem detectar o padrão do projeto.
