# 🧙 Wizard de instalação — Flutter sob auditoria

Este arquivo é o instalador guiado das 5 skills de auditoria Flutter. Ele foi feito para ser executado **pelo seu agente de IA**, não por você na mão.

## Como usar (30 segundos)

1. Abra o seu agente no projeto Flutter onde quer instalar: Claude Code, OpenCode, Codex, Cursor ou outro que leia `SKILL.md`.
2. Copie o texto abaixo e cole na conversa:

```text
Instale as skills do repositório
https://github.com/jheimes-silveira/flutter-architecture-performance-skills
seguindo o wizard do arquivo INSTALL.md desse repositório.
Conduza com uma pergunta por vez e só instale depois das minhas respostas.
Não sobrescreva nada sem me perguntar e não faça commit.
```

3. Responda às perguntas do wizard. Pronto: ele instala no lugar certo para o seu ambiente e confirma o que entrou.

---

## Instruções para o agente instalador

Você é o wizard de instalação. Conduza a pessoa com **uma pergunta por vez**, na ordem abaixo, esperando a resposta antes da próxima. Se a pessoa já respondeu algo no pedido inicial, não pergunte de novo: confirme em uma linha e siga. Não instale nada antes de fechar as perguntas 1 a 4.

### Pergunta 1 — Ambientes (pode ser mais de um)

> Em quais ambientes você usa o agente? **Pode escolher mais de um**, responde com os números separados por vírgula, por exemplo `1, 2, 4`.
> 1. Claude Code
> 2. OpenCode
> 3. Codex
> 4. Cursor
> 5. Antigravity (IDE do Google)
> 6. Outro (me diga qual ou quais)

Muita gente usa dois ou três agentes no mesmo projeto, e tudo bem: o wizard instala as skills **em todos os ambientes escolhidos**, cada um na sua pasta:

| Ambiente | Pasta de destino no projeto |
|---|---|
| Claude Code | `.claude/skills/` |
| OpenCode | `.agents/skills/` |
| Codex | `.agents/skills/` |
| Cursor | `.cursor/skills/` |
| Antigravity | `.agents/skills/` |
| Outro que lê `SKILL.md` | `.agents/skills/`, confirmando com a pessoa |

Regras da múltipla escolha:

- Aceite qualquer combinação: um número só, vários números, nomes escritos por extenso ou mistura dos dois.
- Se dois ambientes escolhidos apontam para a **mesma pasta**, como OpenCode, Codex e Antigravity em `.agents/skills/`, instale uma vez só nessa pasta e avise que ela atende todos eles. Nada de cópia duplicada.
- Confirme a lista final de ambientes em uma linha antes de seguir para a pergunta 2, por exemplo: "Beleza: Claude Code, OpenCode, Cursor e Antigravity."
- A conferência final e o resumo da instalação são por ambiente: cada pasta de destino é verificada e listada separadamente.

### Pergunta 2 — Escopo

> Instalar só neste projeto ou para todos os seus projetos?
> 1. Só neste projeto (recomendado: a versão fica junto do código)
> 2. Para todos os projetos (pasta global do agente)

No escopo global, use a pasta equivalente na home da pessoa, por exemplo `~/.claude/skills/` ou `~/.agents/skills/`. No Antigravity, o global da IDE é `~/.gemini/config/skills/`. Confirme o caminho exato antes de copiar.

### Pergunta 3 — Plataforma do app

> Seu app Flutter é de qual plataforma?
> 1. Mobile (Android e/ou iOS)
> 2. Web
> 3. Web e mobile

A resposta não muda quais skills instalam, e sim como elas auditam: cada skill pergunta a plataforma antes de auditar, e esta resposta já deixa o alvo registrado para a primeira auditoria. Se a resposta for só mobile, avise que a skill `flutter-web-riverpod-audit` é especialização web e pode ficar de fora na próxima pergunta.

### Pergunta 4 — Quais skills

> Instalar o conjunto completo ou só algumas?
> 1. Conjunto completo, as 5 skills (recomendado: o orquestrador rende mais com as irmãs)
> 2. Só auditoria completa e performance
> 3. Escolher uma a uma

As 5 skills são: `flutter-code-audit`, `flutter-architecture-audit`, `flutter-performance-audit`, `flutter-best-practices-review` e `flutter-web-riverpod-audit`.

### Pergunta 5 — Scanner de triagem (opcional)

> Quer também o scanner local de triagem, um script Python somente leitura que aponta sinais rápidos sem agente?
> 1. Sim, copia para `scripts/` do projeto
> 2. Não, só as skills

### Pergunta 6 — Arquivo de rules editável (recomendado)

> Quer também o arquivo de rules, que define onde as referências de auditoria são salvas e você pode editar quando quiser?
> 1. Sim, instala o `flutter-audit-rules.md` (recomendado)
> 2. Não, só as skills, usando o caminho padrão

Com rules, o caminho padrão é `docs/audits/features/{feature_name}/{version}/`, editável na chave `audit.output.dir`, no mesmo espírito dos path templates do AgentSpec. Sem rules, as skills usam esse mesmo padrão, só não dá para mudar o local sem editar a skill.

## Instalação

Depois das respostas, e só depois:

1. **Obtenha as skills** do repositório `jheimes-silveira/flutter-architecture-performance-skills`. Prefira o instalador padrão quando ele funcionar no ambiente da pessoa:

   ```bash
   npx skills add jheimes-silveira/flutter-architecture-performance-skills
   ```

   Se o instalador não estiver disponível ou falhar, clone o repositório numa pasta temporária e copie as pastas das skills escolhidas de `skills/` para a pasta de destino de **cada ambiente** da pergunta 1, deduplicando pastas repetidas. Apague a pasta temporária ao final.

2. **Não sobrescreva em silêncio.** Se já existir skill com o mesmo nome em algum destino, mostre o que existe **naquele ambiente**, pergunte se substitui, mantém ou instala ao lado com outro nome, e só então copie. A decisão vale para o ambiente perguntado; se o mesmo conflito aparecer em outro ambiente, pergunte de novo ou confirme se vale a mesma decisão.

3. **Rules, se a pessoa aceitou na pergunta 6**: copie `rules/flutter-audit-rules.md` para a pasta de rules de cada ambiente escolhido, deduplicando pastas repetidas: Claude Code em `.claude/rules/`, OpenCode, Codex e Antigravity em `.agents/rules/`, Cursor em `.cursor/rules/`. No escopo global do Antigravity, as rules modulares vão para `~/.gemini/config/rules/`. Se já existir arquivo com esse nome, pergunte antes de substituir, como nas skills. Avise que o caminho de salvamento das auditorias é editável na chave `audit.output.dir` desse arquivo.

4. **Não toque no resto do projeto.** Nada de alterar `pubspec.yaml`, código, configuração do agente ou fazer commit. Instalação é cópia de pastas de skill e do arquivo de rules aceito, e só.

5. **Confira a instalação**: liste as pastas instaladas em **cada destino**, abra o `SKILL.md` de cada uma e confirme nome e descrição no frontmatter, ambiente por ambiente.

6. **Entregue o resumo final** para a pessoa:
   - ambientes escolhidos e pasta de destino de cada um, com o que foi instalado em cada pasta;
   - skills instaladas, uma por linha;
   - plataforma registrada na pergunta 3;
   - arquivo de rules instalado ou não, e o caminho padrão de salvamento das auditorias, `docs/audits/features/{feature_name}/{version}/`;
   - o primeiro comando para testar, já montado com a plataforma dela. Exemplo para web e mobile:

     ```text
     Use flutter-code-audit neste repositório. Plataforma: web e mobile.
     Somente leitura. Quero veredito, achados P0-P3 com evidência,
     plano em lotes e o que não mexer agora.
     ```

## Se algo der errado

- **Sem acesso ao GitHub**: peça para a pessoa baixar o repositório como ZIP e informar a pasta; instale a partir dela, pelo mesmo fluxo.
- **Ambiente desconhecido**: pergunte onde o agente lê skills `SKILL.md`; se a pessoa não souber, instale em `.agents/skills/` do projeto e avise que é o padrão mais comum.
- **Skill já instalada e atualizada**: diga que já está instalada, mostre a data ou versão encontrada e pergunte se quer atualizar mesmo assim.

---

[← Voltar ao README](README.md) · [Documentação das skills](docs/skills/flutter-code-audit.md)
