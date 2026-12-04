# Instalar a skill CiberLei PT-UE

Antes de começar, precisas do Claude Code instalado e com sessão iniciada. Se ainda não o tens, segue [Instalar o Claude Code, do zero](instalar-claude-code.md).

São cinco passos e leva cerca de 5 minutos.

## Passo 1 · Descarregar o ZIP

1. Abre a página [Releases](https://github.com/rec0des/ciberlei-pt-ue/releases/latest) deste repositório.
2. Em **Assets**, clica em **`ciberlei-pt-ue.zip`**.
3. O ficheiro fica na pasta **Transferências** (`Downloads`). **Não o extraias ainda.**

Lá dentro há uma única pasta, `ciberlei-pt-ue/`, com o `SKILL.md` (as instruções), a pasta `references/` e a licença.

## Passo 2 · Escolher onde instalar

| Onde | Pasta | Quando usar |
|---|---|---|
| **Só num projeto** (recomendado para começar) | `.claude/skills` dentro da pasta do projeto | A skill só existe quando abres o Claude Code nessa pasta. Foi esta a instalação usada nos testes automáticos. |
| **Em todos os projetos** | `.claude/skills` na tua pasta pessoal | A skill fica disponível em qualquer pasta deste computador. Segue o mesmo formato, mas não foi testada à parte. |

## Passo 3 · Extrair o ZIP para essa pasta

Abre o terminal **dentro da pasta do projeto** (por exemplo, a pasta `ciber-lab` do guia anterior) e cola o comando do teu sistema.

**Windows (PowerShell)**
```powershell
cd $HOME\Documents\ciber-lab
# só este projeto
Expand-Archive $HOME\Downloads\ciberlei-pt-ue.zip -DestinationPath .claude\skills
# ou, em vez disso, todos os projetos
Expand-Archive $HOME\Downloads\ciberlei-pt-ue.zip -DestinationPath $HOME\.claude\skills
```

**macOS e Linux**
```bash
cd ~/ciber-lab
# só este projeto
mkdir -p .claude/skills && unzip ~/Downloads/ciberlei-pt-ue.zip -d .claude/skills
# ou, em vez disso, todos os projetos
mkdir -p ~/.claude/skills && unzip ~/Downloads/ciberlei-pt-ue.zip -d ~/.claude/skills
```

> **Atenção à pasta duplicada.** Se extraíres com o rato para dentro de uma pasta `ciberlei-pt-ue` que já criaste, ficas com `ciberlei-pt-ue/ciberlei-pt-ue/SKILL.md` e a skill não aparece. O `SKILL.md` tem de ficar logo dentro de `.claude/skills/ciberlei-pt-ue/`.

## Passo 4 · Confirmar

**Windows (PowerShell)**, na pasta do projeto (deve aparecer `True`):
```powershell
Test-Path .claude\skills\ciberlei-pt-ue\SKILL.md
```

**macOS e Linux** (deve listar `LICENSE`, `SKILL.md` e `references`):
```bash
ls .claude/skills/ciberlei-pt-ue
```

Na instalação para todos os projetos, troca `.claude` por `$HOME\.claude` (Windows) ou `~/.claude` (macOS e Linux).

## Passo 5 · Abrir uma sessão nova e perguntar

Na pasta do projeto, escreve `claude` e faz uma pergunta em linguagem normal, por exemplo:

> Posso fazer um scan de portas ao site da minha escola para o trabalho de redes?

A skill ativa-se sozinha quando a pergunta é sobre o que a lei permite. Também a podes chamar pelo nome, com `/ciberlei-pt-ue`. Se o Claude Code já estava aberto antes da instalação, fecha-o (`/exit`) e abre uma sessão nova.

<p align="center">
  <img src="img/instalacao-claude-code.png" width="88%" alt="Terminal: extração do ZIP para .claude/skills, lista dos ficheiros instalados e uma pergunta ao Claude Code que ativa a skill.">
  <br><sub>Instalação a partir do ZIP e primeira pergunta. Execução real; a resposta foi encurtada.</sub>
</p>

Ideias de perguntas e o que esperar das respostas: [Como usar](como-usar.md).

## Atualizar ou remover

- **Atualizar:** apaga a pasta `ciberlei-pt-ue` antiga dentro de `.claude/skills` e extrai o ZIP da release nova (passos 1 a 4).
- **Remover:** apaga a pasta `.claude/skills/ciberlei-pt-ue`. Não fica mais nada instalado.

---

## Outras formas de usar a skill

<details>
<summary><b>Claude na web ou na app (carregar o ZIP)</b></summary>

<br>

1. Confirma que a tua conta permite skills personalizadas e que a execução de código está ativa.
2. Nas definições do Claude, abre a área de **Skills** e escolhe carregar uma skill.
3. Escolhe o ficheiro `ciberlei-pt-ue.zip`, sem o extrair.
4. Ativa a skill e testa numa conversa nova, por exemplo: «Posso fazer um scan à rede da escola?».

Os nomes dos menus mudam com o tempo. O guia oficial é [Como criar habilidades personalizadas](https://support.claude.com/pt/articles/12512198-como-criar-habilidades-personalizadas). O ZIP cumpre o formato pedido: a pasta da skill na raiz, `name` igual ao nome da pasta e descrição com menos de 200 caracteres.

> **Nota:** nesta versão, o carregamento no claude.ai não foi testado de ponta a ponta. Os testes automáticos correram no Claude Code, com a skill instalada a partir deste mesmo ZIP.

</details>

<details>
<summary><b>Boletim diário automático no Claude Cowork</b></summary>

<br>

> **Atenção: o boletim precisa de um navegador.** O Diário da República só mostra conteúdo depois de correr JavaScript, e o EUR-Lex devolve páginas vazias a pedidos automáticos. Numa sessão que só tem pesquisa web e leitura de páginas, nenhuma edição oficial abre e o boletim sai sempre **PARCIAL**. Foi o que aconteceu no teste de 2026-12-04: 0 de 7 dias verificados, sem inventar nada. O boletim piloto em [`exemplos/`](../exemplos/boletim-piloto-2026-12-03.md) foi feito com o Claude in Chrome.

O Cowork corre tarefas agendadas, cada uma numa sessão própria. Segundo a [documentação da Anthropic](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork), existem nos planos pagos e correm remotamente, mesmo com o computador desligado. Se escolheres uma pasta local, só correm com o computador ligado e o Claude Desktop aberto. Uma tarefa que corre sem acesso a um navegador produz boletins PARCIAIS (ver o aviso acima).

1. Instala a skill na tua conta (secção anterior, «Claude na web ou na app»).
2. Em **Scheduled**, cria uma tarefa com **Set up manually**.
3. Nome: `Boletim CiberLei PT-UE`. Frequência: diária, às 18:00 (Europe/Lisbon), se a interface deixar escolher a hora.
4. Confirma que a tarefa tem acesso a um navegador (por exemplo, o Claude in Chrome ligado), além da pesquisa web.
5. Cola este prompt:

```text
Usa a skill ciberlei-pt-ue em modo boletim.

1. Regista a data e a hora em Europe/Lisbon.
2. Procura o «Ponto de controlo» do último boletim desta tarefa. Se existir,
   começa em cada fonte no último dia integralmente verificado menos 2 dias
   civis e trata primeiro as lacunas pendentes. Se não existir, cobre os
   últimos 7 dias civis, incluindo hoje, avisa que pode haver repetições e
   junta o resumo do quadro jurídico de referência.
3. Abre, dia a dia, as edições e os suplementos do Diário da República
   (1.ª e 2.ª séries) e a vista diária do JOUE (séries L e C). Usa o CNCS
   só como complemento.
4. Abre os atos candidatos e lê entrada em vigor, produção de efeitos,
   disposições finais e transitórias, alterações e retificações.
5. Entrega o boletim no formato da skill, com o estado (COMPLETO ou PARCIAL),
   a tabela de cobertura, as ligações oficiais e o novo ponto de controlo.
6. Não envies mensagens nem publiques nada.
```

O que significam COMPLETO e PARCIAL: [Como usar · Modo boletim](como-usar.md#modo-boletim-o-que-mudou-na-lei).

</details>
