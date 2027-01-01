---
name: flutter-architecture-audit
description: Audita arquitetura Flutter/Dart (Clean Architecture, MVVM, feature-first, Riverpod, BLoC/Cubit, Provider, GetX, go_router, DI, repositories, services, modularização e fronteiras entre camadas). Use ao revisar estrutura, decidir onde um código pertence, avaliar dívida arquitetural ou planejar refatoração sem reescrever o app (architecture audit, boundaries, layering). Não use para jank/rebuild/bundle, que são de flutter-performance-audit, nem para o delta Riverpod de providers, tenant e realtime.
---

# Flutter Architecture Audit

Audite a arquitetura que o projeto **já usa**. Não imponha Clean Architecture, Riverpod ou BLoC por preferência.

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

## Regras inegociáveis

1. Comece somente leitura. Só altere código se o usuário pedir correção.
2. Detecte antes de julgar: `pubspec.yaml`, `analysis_options.yaml`, estrutura de `lib/`, rotas, DI, estado, testes e CI.
3. Toda afirmação precisa de evidência `arquivo:linha`, comando executado ou ausência verificada. Sem evidência, marque `[CONFIRMAR]`.
4. Separe fato, inferência e recomendação.
5. Não recomende camada, package ou abstração sem um custo atual que ela pague.
6. Não copie segredos, tokens, dados pessoais ou trechos sensíveis para o relatório.

## Fluxo

### 1. Mapa do projeto

Registre:

- Flutter/Dart e plataformas alvo (mobile, web, desktop);
- gerência de estado e DI reais, não as desejadas;
- organização: feature-first, layer-first ou híbrida;
- features, packages internos e dependências entre eles;
- roteamento, autenticação, permissões e multi-tenancy;
- fontes de dados: API, banco local, realtime, cache e sincronização;
- testes, lints, CI e comandos oficiais do repositório.

### 2. Fronteiras

Verifique, com exemplos reais:

- View contém regra de negócio, acesso a rede/banco ou decisão de domínio?
- ViewModel/Cubit/Notifier conhece `BuildContext`, widget ou detalhe de HTTP?
- Repository é fonte única da verdade ou só repassa chamadas sem política de cache/erro?
- Service vaza DTO, status HTTP ou exceção de SDK para a UI?
- Domain existe porque há regra reutilizável/complexa, ou só adiciona indireção?
- Features importam internals de outras features em vez de uma API pública pequena?
- `core/` virou depósito de código sem dono?
- Router, shell ou bootstrap concentram rotas, guards, DI e regra de negócio num arquivo gigante?

### 3. Estado e dependências

- Estado é imutável e explícito, incluindo loading, vazio, erro e sucesso?
- Há uma única fonte da verdade por entidade?
- Providers/blocs têm escopo e ciclo de vida corretos, sem vazamento entre tenants/sessões?
- DI é testável sem service locator global escondido?
- Dependências apontam numa direção só, sem ciclos?

### 4. Escala e manutenção

- Arquivos e classes grandes demais para revisar com segurança;
- duplicação entre features que já divergiu;
- contratos de API sem versionamento, mapeamento ou tratamento de erro tipado;
- feature flags, flavors e ambientes misturados ao código de negócio;
- Design System com tokens/componentes reutilizados ou telas reinventando padrões;
- testes cobrem fronteiras e fluxos críticos, não só widgets isolados.

## Classificação

- **P0**: risco de segurança, perda/corrupção de dados, vazamento entre tenants ou bloqueio de release.
- **P1**: defeito provável, custo alto de mudança ou gargalo comprovado.
- **P2**: dívida que aumenta custo de manutenção.
- **P3**: melhoria opcional ou preferência estilística.

Não infle severidade para parecer rigoroso.

## Saída

```markdown
# Auditoria de arquitetura Flutter

## Veredito
[2-4 frases: padrão detectado, maior força, maior risco]

## Mapa detectado
- Estado/DI:
- Organização:
- Dados:
- Rotas/permissões:
- Testes/CI:

## Achados
### [P1] Título curto
- Evidência: `lib/...:linha`
- Impacto:
- Correção mínima:
- Alternativa maior, se houver:
- Como verificar:

## Plano em lotes
1. Lote seguro e reversível
2. Lote estrutural
3. Lote opcional

## Não mexer agora
[O que está bom ou não paga refatoração]
```

## Anti-padrões da auditoria

- Recomendar reescrita sem prova de que evolução incremental falhou.
- Criar use case para cada chamada simples de repository.
- Transformar toda feature em package antes de existir parede de compilação útil.
- Trocar a biblioteca de estado como primeira recomendação.
- Confundir quantidade de pastas com qualidade arquitetural.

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

- Guia de arquitetura: https://docs.flutter.dev/app-architecture/guide
- Recomendações: https://docs.flutter.dev/app-architecture/recommendations
- Skill oficial complementar: https://github.com/flutter/agent-plugins

A fonte oficial recomenda UI/Data com MVVM e camada de domínio condicional. Não imponha Clean Architecture completa além do que o custo atual do projeto paga.
