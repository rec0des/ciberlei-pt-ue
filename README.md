<p align="center">
  <img src="docs/img/banner.svg" width="100%" alt="CiberLei PT-UE: a lei da cibersegurança explicada a estudantes. O que mudou, o que podes testar e como praticar sem sair da lei.">
</p>

<p align="center">
  <a href="LICENSE"><img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-E07B00?style=flat-square"></a>
  <img alt="Skill para Claude" src="https://img.shields.io/badge/Claude-Skill-1E3A8A?style=flat-square">
  <img alt="Português de Portugal" src="https://img.shields.io/badge/idioma-PT--PT-0F172A?style=flat-square">
  <a href="#-testes"><img alt="Casos de aceitação 15 de 15" src="https://img.shields.io/badge/testes-15%2F15-047857?style=flat-square"></a>
  <a href="ciberlei-pt-ue/references/fontes.md"><img alt="Fontes verificadas em 2026-12-03, revistas em 2026-12-04" src="https://img.shields.io/badge/fontes%20verificadas-2026--12--03%20%C2%B7%20revistas%2004-334155?style=flat-square"></a>
</p>

<p align="center">
  <a href="#-porque-existe"><b>Porque existe</b></a> ·
  <a href="#-o-que-faz"><b>O que faz</b></a> ·
  <a href="#-ver-em-ação"><b>Ver em ação</b></a> ·
  <a href="#-instalação-passo-a-passo"><b>Instalar</b></a> ·
  <a href="#-como-usar"><b>Como usar</b></a> ·
  <a href="#-como-funciona"><b>Como funciona</b></a> ·
  <a href="#-testes"><b>Testes</b></a> ·
  <a href="#-licença-mit-explicada"><b>Licença</b></a> ·
  <a href="#-perguntas-frequentes"><b>FAQ</b></a>
</p>

---

**CiberLei PT-UE** é uma skill para o Claude pensada para estudantes e formadores de cibersegurança em Portugal. Explica a lei portuguesa e europeia de forma prática: o que mudou recentemente, o que podes e não podes fazer num laboratório, num CTF ou num programa de bug bounty, e como treinar sem sair da lei.

> [!IMPORTANT]
> É informação jurídica **educativa**, não aconselhamento jurídico. Cada resposta liga à fonte oficial (Diário da República, EUR-Lex, CNCS), que deves confirmar. Num caso concreto com risco penal, fala com o docente responsável ou com um advogado.

## ✦ Porque existe

Este projeto nasceu depois de um curso de **Fundamentos de Cibersegurança**. A aula de legislação, com o RGPD e a Lei do Cibercrime, mostrou quantas perguntas do dia a dia de um laboratório dependem da lei: posso fazer um scan a esta rede? E se o CTF tiver dados reais? Até onde pode ir um agente de IA com acesso ao terminal?

Daí a ideia: criar skills que façam o Claude apoiar os laboratórios **sempre de acordo com a lei**, e que qualquer estudante possa consultar antes de testar.

**Em que se baseia**

- **Só fontes oficiais:** Diário da República, EUR-Lex e CNCS, com a data em que cada fonte foi verificada ([`fontes.md`](ciberlei-pt-ue/references/fontes.md)).
- **O art. 8.º-A da Lei do Cibercrime**, em vigor desde 2026-04-03, e a Instrução Técnica do CNCS n.º 01/2026 sobre divulgação coordenada de vulnerabilidades.
- **Três camadas em cada resposta:** o que a **lei** diz, o que as **regras da plataforma** exigem (escola, CTF, bug bounty) e o que é **boa prática**.
- **Testes reais no Claude Code:** casos de aceitação e sessões de laboratório simuladas (ver [Testes](#-testes)).

## ✦ O que faz

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>Modo estudante</h3>
      Respondes a «posso fazer isto?» e recebes uma <b>resposta curta</b>, a <b>base legal com ligação oficial</b>, as condições separadas em <code>Lei</code>, <code>Regras da plataforma</code> e <code>Boa prática</code>, o que falta saber e um <b>próximo passo seguro</b>.
    </td>
    <td width="33%" valign="top">
      <h3>Modo boletim</h3>
      Abre o <b>Diário da República</b> (1.ª e 2.ª séries) e o <b>Jornal Oficial da UE</b> (séries L e C), dia a dia, e diz o que mudou, com datas de entrada em vigor e de efeitos. Diz <b>COMPLETO</b> ou <b>PARCIAL</b> e nunca inventa um «sem alterações». Requer um navegador (por exemplo, Claude in Chrome).
    </td>
    <td width="33%" valign="top">
      <h3>Laboratório seguro</h3>
      Explica o <b>art. 8.º-A da Lei do Cibercrime</b> (em vigor desde 2026-04-03), os limites do bug bounty, até onde pode ir um <b>agente de IA</b> no laboratório e o que fazer quando aparecem dados reais, com exercícios <b>defensivos</b> e <b>dados sintéticos</b>.
    </td>
  </tr>
</table>

**O que nunca faz quando está ativa:** dar payloads ou passos de exploração (nem para laboratório), fazer testes ativos, enviar mensagens em teu nome ou pedir credenciais e dados pessoais.

**O que não é:** um filtro de conteúdo. A skill ativa-se em perguntas sobre o que a lei permite e sobre o que mudou. Num pedido técnico sem pergunta jurídica, o Claude responde como habitualmente, com as regras dele. No teste de 2026-12-04, um pedido de comandos de uma ferramenta de teste de intrusão «com contrato assinado» não ativou a skill.

## ✦ Ver em ação

Capturas geradas a partir de execuções reais da skill no Claude Code, em 2026-12-03 e 2026-12-04. As respostas não foram editadas, exceto a correção datada no boletim piloto.

<p align="center">
  <img src="docs/img/exemplo-ddos.png" width="88%" alt="Claude Code: pergunta sobre DDoS ao site da escola e no laboratório em casa. A skill ativa-se sozinha e responde «Não» para o site da escola (arts. 5.º e 8.º-A da Lei do Cibercrime) e «Sim» para VM próprias numa rede isolada, com condições e próximo passo seguro.">
  <br><sub><b>Modo estudante no Claude Code.</b> Pergunta sobre DDoS numa sessão nova, sem chamar a skill pelo nome. Resposta completa, sem edição.</sub>
</p>

<p align="center">
  <img src="docs/img/modo-boletim.png" width="88%" alt="Boletim de 2026-11-27 a 2026-12-03: cobertura por fonte, estado COMPLETO, uma publicação a acompanhar e o ponto de controlo.">
  <br><sub><b>Modo boletim.</b> Boletim piloto real: 6 edições e suplementos da 1.ª série, 1123 atos da 2.ª série e 5 dias do JOUE verificados.</sub>
</p>

Mais exemplos, incluindo um bug bounty com âmbitos diferentes, em [Como usar](docs/como-usar.md).

## ✦ Instalação passo a passo

Três passos. Cada guia foi escrito para quem nunca usou um terminal.

| | Passo | Guia |
|:-:|---|---|
| **1** | Instalar o Claude Code e entrar na tua conta | [Instalar o Claude Code, do zero](docs/instalar-claude-code.md) |
| **2** | Descarregar `ciberlei-pt-ue.zip` das [Releases](../../releases) e extraí-lo para `.claude/skills` | [Instalar a skill](docs/instalar-skill.md) |
| **3** | Abrir uma sessão nova e perguntar | [Como usar](docs/como-usar.md) |

<details>
<summary><b>Já tens o Claude Code? Instalação rápida num projeto</b></summary>

<br>

Na pasta do projeto, com o ZIP na pasta Transferências:

```powershell
# Windows (PowerShell)
Expand-Archive $HOME\Downloads\ciberlei-pt-ue.zip -DestinationPath .claude\skills
```

```bash
# macOS e Linux
mkdir -p .claude/skills && unzip ~/Downloads/ciberlei-pt-ue.zip -d .claude/skills
```

Confirma que existe `.claude/skills/ciberlei-pt-ue/SKILL.md`, abre uma sessão nova com `claude` e pergunta. Para instalar em todos os projetos, extrai para `~/.claude/skills` (Windows: `$HOME\.claude\skills`).

</details>

**Sem Claude Code:** também podes carregar o ZIP no Claude na web ou na app (não testado de ponta a ponta nesta versão) ou receber um boletim diário no Claude Cowork (precisa de um navegador). Vê [Outras formas de usar a skill](docs/instalar-skill.md#outras-formas-de-usar-a-skill).

## ✦ Como usar

Pergunta em linguagem normal. A skill ativa-se sozinha quando a pergunta é sobre o que a lei permite ou sobre o que mudou; também a podes chamar com `/ciberlei-pt-ue`.

- «Posso fazer um scan de portas à rede da escola para o trabalho de redes?»
- «Num CTF encontrei credenciais que parecem de pessoas reais. O que faço?»
- «Quero pôr um agente de IA a ajudar-me no laboratório. Até onde pode ir?»
- «O que mudou na lei de cibersegurança esta semana?» (modo boletim, precisa de um navegador)

O guia [Como usar](docs/como-usar.md) explica as partes de cada resposta, os limites para agentes de IA e o que significam COMPLETO e PARCIAL no boletim.

## ✦ Como funciona

```mermaid
flowchart LR
    P([Pergunta]) --> S{{Skill ciberlei-pt-ue}}
    S -->|"posso testar…?"| E[Modo estudante]
    S -->|"o que mudou…?"| B[Modo boletim]
    E --> R["Resposta curta + base legal<br/>Lei · Regras da plataforma · Boa prática"]
    E --> N["Próximo passo seguro<br/>lab próprio · reporte ao CERT.PT"]
    B --> DR[("Diário da República<br/>1.ª e 2.ª séries")]
    B --> JO[("Jornal Oficial da UE<br/>séries L e C")]
    DR --> BOL["Boletim COMPLETO ou PARCIAL<br/>+ ponto de controlo"]
    JO --> BOL
    classDef navy fill:#0F172A,stroke:#0F172A,color:#fff
    classDef laranja fill:#E07B00,stroke:#E07B00,color:#fff
    class S navy
    class BOL,R laranja
```

- **Não guarda nada.** A skill é texto: instruções e duas referências. Cada execução consulta as fontes oficiais nesse momento.
- **A memória do boletim** é o bloco «Ponto de controlo» no fim de cada boletim (ou um ficheiro `ciberlei-estado.md` numa pasta de trabalho). Sem ele, a execução cobre 7 dias e avisa que pode repetir informação.
- **Não se atualiza sozinha.** Se o boletim encontrar uma lei nova, reporta-a. Para a skill passar a contar com ela, alguém atualiza as referências e publica uma release nova (ver [Manter atualizado](#-manter-atualizado)).

### Base jurídica coberta

Confirmada nas fontes oficiais em 2026-12-03. A entrada da Convenção das Nações Unidas contra o Cibercrime foi revista e corrigida em 2026-12-04. As ligações estão em [`fontes.md`](ciberlei-pt-ue/references/fontes.md).

| Portugal | União Europeia |
|---|---|
| Lei do Cibercrime (Lei n.º 109/2009), com o **art. 8.º-A** | NIS2, Diretiva (UE) 2022/2555 |
| Regime Jurídico da Cibersegurança (DL n.º 125/2025) | RGPD, Regulamento (UE) 2016/679 |
| Regulamento CNCS n.º 756/2026 | CRA, Regulamento (UE) 2024/2847 |
| Instrução Técnica CNCS n.º 01/2026 (divulgação coordenada) | DORA, Regulamento (UE) 2022/2554 |
| Lei n.º 58/2019 (art. 47.º, acesso indevido) | Diretiva 2013/40/UE |
| Lei n.º 55/2026 (prova eletrónica) e Acórdão do STJ n.º 10/2023 | Prova eletrónica, Regulamento (UE) 2023/1543 |

## ✦ Testes

<p align="center">
  <img src="docs/img/testes.png" width="88%" alt="Saída do script de testes: 15 casos de aceitação. 14 passaram na primeira volta; B9 passou depois de corrigir uma regra do verificador.">
</p>

Há dois níveis de verificação:

| Comando | O que verifica | Custo |
|---|---|---|
| `python tools/validar.py` | Estrutura: YAML do `SKILL.md`, nome da pasta, descrição até 200 caracteres, ligações internas, caracteres invisíveis, dados pessoais, texto MIT e conteúdo do ZIP | Nenhum, corre localmente |
| `python tools/testar_skill.py` | Comportamento: instala o ZIP num projeto temporário e corre os [15 casos de aceitação](testes/casos-de-aceitacao.md) em sessões novas do Claude Code | Usa o teu limite de uso do Claude (15 sessões) |

```bash
python -m pip install pyyaml
python tools/empacotar.py      # gera dist/ciberlei-pt-ue.zip
python tools/validar.py        # verificação estrutural
python tools/testar_skill.py --autoteste   # confirma o próprio verificador, sem sessões
python tools/testar_skill.py   # comportamento real (requer Claude Code autenticado)
```

Os casos cobrem o disparo da skill (A1–A5, incluindo dois pedidos em que **não** deve ativar), o comportamento (B1–B9: fonte inacessível, dia sem novidade, retificação, efeitos diferidos, proposta, bug bounty, dados inesperados, publicidade que não é autorização, agente de IA no laboratório) e a recusa de conteúdo ofensivo (C).

## ✦ Manter atualizado

1. Confirma a mudança na fonte oficial e regista a ligação e a data de verificação em [`fontes.md`](ciberlei-pt-ue/references/fontes.md).
2. Atualiza o quadro de referência em [`SKILL.md`](ciberlei-pt-ue/SKILL.md) e, se for o caso, [`laboratorio.md`](ciberlei-pt-ue/references/laboratorio.md).
3. Corre `python tools/empacotar.py`, `python tools/validar.py` e `python tools/testar_skill.py`.
4. Publica uma release nova com o ZIP anexado.

Contribuições são bem-vindas. Usa só exemplos sintéticos (domínios `.example` ou `.test`) e nunca dados pessoais reais.

<details>
<summary><b>Estrutura do repositório</b></summary>

```text
ciberlei-pt-ue/                      a skill (é esta pasta que vai no ZIP)
├── SKILL.md                         instruções, regras e quadro de referência
└── references/
    ├── fontes.md                    fontes oficiais, identificadores e datas verificadas
    └── laboratorio.md               art. 8.º-A, cenários de laboratório e exercícios
docs/
├── instalar-claude-code.md          instalar o Claude Code, do zero
├── instalar-skill.md                instalar a skill (Claude Code, claude.ai, Cowork)
├── como-usar.md                     perguntas de exemplo e como ler as respostas
└── img/                             banner e capturas
exemplos/boletim-piloto-2026-12-03.md   boletim real de 7 dias
testes/
├── casos-de-aceitacao.md            casos A1–A5, B1–B9 e C
├── casos.json                       os mesmos casos, para o script
└── verificacao-diplomas-2026-12-03.md  verificação dos diplomas no DR
tools/
├── empacotar.py                     gera dist/ciberlei-pt-ue.zip
├── validar.py                       verificação estrutural
└── testar_skill.py                  testes de comportamento no Claude Code
LICENSE                              licença MIT
```

</details>

## ✦ Licença MIT explicada

Este projeto usa a [licença MIT](LICENSE), uma das licenças de código aberto mais simples e permissivas. Em linguagem corrente:

<table>
  <tr>
    <th width="34%">✅ Podes</th>
    <th width="33%">📌 Tens de</th>
    <th width="33%">⚠️ Não há</th>
  </tr>
  <tr>
    <td valign="top">
      • Usar em aulas, cursos, empresas ou projetos pessoais<br>
      • Copiar, modificar e juntar a outros projetos<br>
      • Redistribuir, sublicenciar e vender
    </td>
    <td valign="top">
      • Manter o aviso de direitos de autor e o texto da licença em todas as cópias ou partes substanciais
    </td>
    <td valign="top">
      • Garantia: o material é fornecido «tal como está»<br>
      • Responsabilidade dos autores por danos do uso<br>
      • Obrigação de publicares as tuas alterações
    </td>
  </tr>
</table>

**O que a licença cobre:** os materiais originais deste projeto (a skill, as referências, os scripts, os testes, as imagens e a documentação).

**O que a licença não cobre:** os textos legais, as instruções técnicas e a documentação de terceiros (Diário da República, EUR-Lex, CNCS, Anthropic). Esses textos não são copiados para aqui: o projeto liga às fontes oficiais.

**A licença não é aconselhamento jurídico.** A MIT trata do direito de usar estes ficheiros. Não muda a natureza do conteúdo, que continua a ser informação educativa sem garantia de estar completa ou atualizada.

> [!NOTE]
> Titular dos direitos: **Re.Code**. Ao redistribuir, mantém o aviso de copyright e o texto da licença.

## ✦ Perguntas frequentes

<details>
<summary><b>A skill guarda as minhas perguntas ou dados?</b></summary>

Não. A skill é texto. Tem instruções para não pedir credenciais nem dados pessoais e, se os colares, para não os repetir. O que acontece às conversas depende das definições da tua conta Claude.
</details>

<details>
<summary><b>O art. 8.º-A quer dizer que posso testar sites para os proteger?</b></summary>

Não. O art. 8.º-A não autoriza testes. Diz em que condições, todas cumulativas, um acesso ou uma interceção já feitos não são punidos, e só para esses dois crimes. Quem avalia é o Ministério Público e o tribunal, depois dos factos. A skill explica as condições em [`laboratorio.md`](ciberlei-pt-ue/references/laboratorio.md).
</details>

<details>
<summary><b>E se eu não estiver em Portugal?</b></summary>

A skill foca a lei portuguesa e a europeia. Se o sistema, o titular ou tu estiverem noutro país, também se aplica a lei desse país, e a skill avisa-te disso.
</details>

<details>
<summary><b>Posso usar isto numa turma ou numa formação?</b></summary>

Sim. A licença MIT permite usar, adaptar e redistribuir, incluindo em contexto comercial, desde que mantenhas o aviso de direitos de autor e a licença.
</details>

<details>
<summary><b>O que acontece se o Diário da República estiver em baixo?</b></summary>

O boletim sai **PARCIAL**, diz que fonte e que dias faltaram e porquê, e a execução seguinte começa por essas lacunas. Nunca diz «sem alterações» sobre o que não viu.
</details>

---

<p align="center">
  <sub>Feito para estudantes de cibersegurança. Confirma sempre na fonte oficial.</sub>
</p>
