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

### Pergunta 1 — Ambiente

> Em qual ambiente você usa o agente?
> 1. Claude Code
> 2. OpenCode
> 3. Codex
> 4. Cursor
> 5. Outro (me diga qual)

Destino das skills conforme a resposta:

| Ambiente | Pasta de destino no projeto |
|---|---|
| Claude Code | `.claude/skills/` |
| OpenCode | `.agents/skills/` |
| Codex | `.agents/skills/` |
| Cursor | `.cursor/skills/` |
| Outro que lê `SKILL.md` | `.agents/skills/`, confirmando com a pessoa |

### Pergunta 2 — Escopo

> Instalar só neste projeto ou para todos os seus projetos?
> 1. Só neste projeto (recomendado: a versão fica junto do código)
> 2. Para todos os projetos (pasta global do agente)

No escopo global, use a pasta equivalente na home da pessoa, por exemplo `~/.claude/skills/` ou `~/.agents/skills/`, e confirme o caminho exato antes de copiar.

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

## Instalação

Depois das respostas, e só depois:

1. **Obtenha as skills** do repositório `jheimes-silveira/flutter-architecture-performance-skills`. Prefira o instalador padrão quando ele funcionar no ambiente da pessoa:

   ```bash
   npx skills add jheimes-silveira/flutter-architecture-performance-skills
   ```

   Se o instalador não estiver disponível ou falhar, clone o repositório numa pasta temporária e copie as pastas das skills escolhidas de `skills/` para a pasta de destino da pergunta 1. Apague a pasta temporária ao final.

2. **Não sobrescreva em silêncio.** Se já existir skill com o mesmo nome no destino, mostre o que existe, pergunte se substitui, mantém ou instala ao lado com outro nome, e só então copie.

3. **Não toque no resto do projeto.** Nada de alterar `pubspec.yaml`, código, configuração do agente ou fazer commit. Instalação é cópia de pastas de skill, e só.

4. **Confira a instalação**: liste as pastas instaladas no destino, abra o `SKILL.md` de cada uma e confirme nome e descrição no frontmatter.

5. **Entregue o resumo final** para a pessoa:
   - ambiente e pasta de destino;
   - skills instaladas, uma por linha;
   - plataforma registrada na pergunta 3;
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
