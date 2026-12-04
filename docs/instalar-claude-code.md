# Instalar o Claude Code, do zero

Este guia é para quem nunca usou um terminal. Leva cerca de 10 minutos. No fim tens o Claude Code a funcionar e podes [instalar a skill](instalar-skill.md).

> Comandos confirmados na [documentação oficial da Anthropic](https://code.claude.com/docs/en/setup) em 2026-12-04. Se algum deixar de funcionar, a página oficial tem a versão atual.

## O que é o Claude Code

É o Claude a trabalhar no teu computador. Abres uma pasta, escreves uma pergunta e ele responde. Também pode ler os ficheiros dessa pasta. Corre no terminal (a janela de texto onde se escrevem comandos) e também dentro do VS Code.

Uma **skill** é uma pasta com instruções que o Claude Code carrega quando a pergunta é sobre esse tema. A CiberLei PT-UE é uma dessas pastas.

## Antes de começar

| Precisas de | Detalhe |
|---|---|
| Uma conta Claude com acesso ao Claude Code | Planos Pro, Max, Ultra, Team ou Enterprise, ou uma conta da Claude Console (API com créditos). O plano gratuito do claude.ai **não** inclui o Claude Code. |
| Um sistema suportado | Windows 10 (versão 1809) ou mais recente, macOS 13 ou mais recente, Ubuntu 20.04+ ou Debian 10+ |
| 4 GB de RAM e Internet | O Claude corre nos servidores da Anthropic; o computador só precisa de estar ligado à rede |

## Passo 1 · Abrir o terminal

- **Windows:** carrega na tecla Windows, escreve `PowerShell` e carrega em Enter.
- **macOS:** carrega em Cmd + Espaço, escreve `Terminal` e carrega em Enter.
- **Linux:** carrega em Ctrl + Alt + T.

Aparece uma janela com uma linha à espera de texto. É aí que colas os comandos deste guia: copia a linha inteira, cola com o botão direito do rato (Windows) ou Cmd + V (macOS) e carrega em Enter.

## Passo 2 · Instalar

Escolhe **um** comando, conforme o teu sistema.

**Windows (PowerShell)**
```powershell
irm https://claude.ai/install.ps1 | iex
```

**macOS, Linux ou WSL**
```bash
curl -fsSL https://claude.ai/install.sh | bash
```

<details>
<summary>Outras formas de instalar (CMD, WinGet, Homebrew)</summary>

<br>

| Onde | Comando | Atualiza sozinho? |
|---|---|---|
| Windows, linha de comandos (CMD) | `curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd` | Sim |
| Windows, WinGet | `winget install Anthropic.ClaudeCode` | Não: `winget upgrade Anthropic.ClaudeCode` |
| macOS, Homebrew | `brew install --cask claude-code` | Não: `brew upgrade claude-code` |

O instalador oficial (passo 2) atualiza-se sozinho em segundo plano. Por isso é o recomendado.

</details>

Espera que termine. No Windows não precisas de abrir o PowerShell como administrador.

## Passo 3 · Confirmar que ficou instalado

**Fecha o terminal e abre outro** (o novo terminal já vê o programa instalado). Depois escreve:

```text
claude --version
```

Se aparecer um número de versão, por exemplo `2.1.336 (Claude Code)`, está instalado. Se aparecer um erro, vai a [Problemas comuns](#problemas-comuns).

## Passo 4 · Entrar na tua conta

1. Cria uma pasta para os teus estudos e entra nela:

   **Windows (PowerShell)**
   ```powershell
   mkdir $HOME\Documents\ciber-lab
   cd $HOME\Documents\ciber-lab
   ```

   **macOS e Linux**
   ```bash
   mkdir -p ~/ciber-lab && cd ~/ciber-lab
   ```

2. Escreve `claude` e carrega em Enter.
3. Na primeira vez, o Claude Code abre o navegador para iniciares sessão. Entra com a tua conta Claude e volta ao terminal.
4. Para sair do Claude Code, escreve `/exit`. Para mudar de conta mais tarde, escreve `/login` dentro de uma sessão.

O Claude Code pode pedir confirmação antes de ler ou alterar ficheiros da pasta. Lê o pedido antes de aceitar.

## Problemas comuns

<details>
<summary><b>Windows: «O termo 'claude' não é reconhecido…»</b> (ou «'claude' não é reconhecido como um comando interno ou externo»)</summary>

<br>

O programa foi instalado em `%USERPROFILE%\.local\bin`, mas o Windows ainda não procura nessa pasta.

1. Confirma que o ficheiro existe (deve aparecer `True`):
   ```powershell
   Test-Path "$env:USERPROFILE\.local\bin\claude.exe"
   ```
2. Junta essa pasta ao PATH do teu utilizador:
   ```powershell
   $currentPath = [Environment]::GetEnvironmentVariable('PATH', 'User')
   [Environment]::SetEnvironmentVariable('PATH', "$currentPath;$env:USERPROFILE\.local\bin", 'User')
   ```
3. **Fecha todos os terminais** e abre um novo. Se usas o terminal do VS Code, fecha e volta a abrir o VS Code.
4. Testa outra vez com `claude --version`.

</details>

<details>
<summary><b>macOS ou Linux: «command not found: claude»</b></summary>

<br>

O programa está em `~/.local/bin`, que ainda não está no PATH. Junta esta linha ao ficheiro de arranque do teu terminal e abre um terminal novo:

```bash
# macOS (zsh, o terminal por omissão)
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
# Linux (bash)
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
```

</details>

<details>
<summary><b>Outro erro qualquer</b></summary>

<br>

Corre `claude doctor`. Mostra um diagnóstico da instalação sem abrir uma sessão. A página oficial de [resolução de problemas](https://code.claude.com/docs/en/troubleshoot-install) explica cada caso.

</details>

<details>
<summary><b>Preciso do Git para Windows?</b></summary>

<br>

Não é obrigatório. A Anthropic recomenda-o no Windows porque dá ao Claude Code o terminal Bash. Sem ele, o Claude Code usa o PowerShell. Para usar esta skill não precisas dele.

</details>

---

**Próximo passo:** [instalar a skill CiberLei PT-UE](instalar-skill.md).
