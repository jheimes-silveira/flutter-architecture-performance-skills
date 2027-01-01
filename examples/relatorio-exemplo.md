# Exemplo de relatório

> Exemplo fictício, só para mostrar formato e nível de evidência.

## Veredito executivo

O app usa Riverpod e feature-first de forma consistente. O maior risco não é a escolha de stack, é a tela de conversas sem baseline e o router concentrando guards de todas as features.

## Achados priorizados

| Sev. | Achado | Evidência | Impacto | Correção mínima |
|---|---|---|---|---|
| P1 | Conversas sem baseline | Cenário crítico sem métrica registrada | Otimização vira opinião | Medir abrir, rolar, enviar e receber |
| P1 | Router monolítico | `lib/core/router/app_router.dart:1` | Review e guard difíceis de testar | Extrair rotas por feature |
| P2 | Lints só no padrão | `analysis_options.yaml:1` | Regressão de fronteira passa no CI | Regras estritas com baseline |
| P3 | Descrição genérica | `pubspec.yaml:2` | Projeto parece template | Descrever produto e dono |

## Plano em lotes

1. Medição e testes de permissão.
2. Router por feature.
3. Lints e consolidação HTTP.

## Não mexer agora

Não trocar Riverpod nem reescrever a tela de conversas antes da medição.
