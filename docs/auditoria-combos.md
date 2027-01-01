# Auditoria dos combos recomendados

Auditoria somente leitura feita em 01/01/2027 sobre os repositórios citados como referência. Estrelas e datas são o retrato daquele dia, não garantia de qualidade.

## Veredito

Nenhum combo pronto atendia sozinho, sem conflito, a necessidade de **arquitetura + auditoria + performance + boas práticas** para um painel Flutter Web com Riverpod, Design System e telas densas. Por isso este repositório traz skills originais, menores e combináveis, em vez de copiar um pacotão inteiro.

## Referências auditadas

| Referência | Retrato em 01/01/2027 | Força | Limite/risco | Uso aqui |
|---|---|---|---|---|
| [flutter/agent-plugins](https://github.com/flutter/agent-plugins) | ★ 3.296, BSD-3-Clause, atualizado em 21/12/2026 | Fonte oficial; `flutter-apply-architecture-best-practices` curta e clara | Genérica, MVVM sem especialização Riverpod/Web; sem auditoria de performance | Base conceitual de camadas e separação de responsabilidades |
| [evanca/flutter-ai-rules](https://github.com/evanca/flutter-ai-rules) | ★ 688, MIT, atualizado em 26/12/2026 | `flutter-best-practices`, arquitetura feature-first e code review maduros | Descrição puxa para cubits/blocs; code review inclui fluxo de postar comentário com token, útil só com opt-in | Referência de boas práticas e review, sem importar o fluxo de postagem |
| [abdelrahman-abied/flutter-pro-skills](https://github.com/abdelrahman-abied/flutter-pro-skills) | ★ 1, MIT, atualizado em 29/12/2026 | Detecta padrão do projeto; arquitetura, performance e review com checkers | Repo novo, adoção mínima, scripts grandes e instalador próprio; exige pin e leitura antes de executar | Inspiração para detectar padrão antes de julgar e para scanner somente leitura |
| [candraprasetya/fluxterprise-skills](https://github.com/candraprasetya/fluxterprise-skills) | ★ 3, MIT, atualizado em 14/12/2026 | Auditores separados de arquitetura, runtime, widget, estado, testabilidade, CI/CD e Design System | Skills muito longas, sobreposição entre auditores e adoção baixa | Referência de separação de auditores, com versão enxuta aqui |
| [zakariaf/Flutter-Skills](https://github.com/zakariaf/Flutter-Skills) | ★ 88, MIT, atualizado em 23/09/2026 | 40 skills coerentes; arquitetura e performance com Riverpod 3 | Stack canônica Riverpod/go_router/Drift conflita com projeto BLoC/GetX | Alta aderência a painel Riverpod; virou especialização separada, não regra geral |
| [VeryGoodOpenSource/vgv-ai-flutter-plugin](https://github.com/VeryGoodOpenSource/vgv-ai-flutter-plugin) | ★ 190, MIT, atualizado em 18/12/2026 | `layered-architecture`, BLoC, testes, segurança estática e agente revisor | Viés BLoC e sem skill dedicada de performance | Referência de camadas e review para projetos BLoC |
| [kevmoo/dash_skills](https://github.com/kevmoo/dash_skills) | ★ 150, Apache-2.0, atualizado em 01/12/2026 | Boas práticas Dart e `profile-dart-code` | Foco Dart/CLI, não cobre jank de UI Flutter Web | Complemento de profiling Dart |
| [AdityaYadav777/flutter-guardian](https://github.com/AdityaYadav777/flutter-guardian) | ★ 9, MIT, criado em 19/12/2026 | Auditoria única de segurança, memória, performance e arquitetura | Novo demais para base; comandos próprios | Ideia de comandos de auditoria, sem depender dele |

## Segurança da auditoria

- Nos `SKILL.md` e scripts amostrados não foi encontrado exfiltração de segredo nem download executável escondido.
- `evanca/flutter-ai-rules` traz hook para proteger token em code review, mas o fluxo de postar comentário continua sendo ação externa e só deve rodar com autorização explícita.
- `flutter-pro-skills` declara checkers somente leitura, mas o checker de performance é um script grande e chama subprocesso para detecção; trate como código de terceiro: leia, fixe commit e rode em ambiente controlado.
- `zakariaf/Flutter-Skills` traz script grep de arquitetura somente leitura, mas ele impõe escolhas de stack; rode só se essas escolhas forem as do projeto.
- Repositório sem licença clara ficou fora das recomendações, mesmo com nomes de skills atraentes.

## Melhorias aplicadas neste repositório

1. **Detectar antes de julgar**: a skill lê a stack real e não troca Riverpod por BLoC, nem o contrário, como primeira recomendação.
2. **Separar auditorias**: arquitetura, performance, boas práticas e especialização Web/Riverpod têm donos distintos; o orquestrador deduplica.
3. **Medição antes de otimização**: performance exige baseline, cenário repetível e resultado antes/depois.
4. **Evidência obrigatória**: achado sem `arquivo:linha` ou medição vira `[CONFIRMAR]`.
5. **Somente leitura por padrão**: correção, postagem de review e script de terceiro exigem autorização.
6. **Contexto enxuto**: skills curtas, sem auditor de 600 linhas competindo com outro igual.
7. **Scanner próprio e testado**: triagem local, sem rede e sem escrita, só para apontar sinais a confirmar.
8. **Privacidade**: relatório não carrega segredo, token, dado pessoal ou detalhe sensível de projeto privado.
