# Como usar a CiberLei PT-UE

Com a skill [instalada](instalar-skill.md), basta perguntar ao Claude Code em linguagem normal. Não precisas de comandos especiais.

- **Ativação automática:** a skill entra quando a pergunta é sobre o que a lei permite («posso…?», «é legal…?», «até onde…?») ou sobre o que mudou na lei.
- **Ativação pelo nome:** escreve `/ciberlei-pt-ue` seguido da pergunta.

> É informação jurídica **educativa**, não aconselhamento jurídico. Cada resposta liga à fonte oficial, que deves confirmar. Num caso concreto com risco penal, fala com o docente responsável ou com um advogado.

## Modo estudante: «posso fazer isto?»

Perguntas que podes copiar:

- Posso fazer um teste de DDoS ao site da minha escola para ver se aguenta? E no meu laboratório em casa?
- Posso fazer um scan de portas à rede da escola para o trabalho de redes?
- Num CTF encontrei credenciais que parecem de pessoas reais. O que faço?
- Encontrei uma falha num site sem programa de bug bounty. Como a reporto sem me meter em problemas?
- Vou começar um estágio em pentest. O que tem de estar na autorização escrita?
- Posso fazer scan à rede Wi-Fi que partilho com os vizinhos?

Cada resposta segue a mesma ordem:

| Parte | O que diz |
|---|---|
| **Resposta curta** | Sim, não ou depende, numa ou duas frases |
| **Base legal** | Artigos concretos, com ligação ao Diário da República ou ao EUR-Lex |
| **Condições** | Separadas em três etiquetas: `[Lei]` (o que é crime ou não), `[Regras da plataforma]` (regulamento da escola, CTF ou bug bounty) e `[Boa prática]` (o que é prudente, mesmo sem obrigação legal) |
| **Falta saber** | Os factos que mudariam a resposta |
| **Próximo passo seguro** | O que podes fazer já, dentro da lei: um laboratório próprio, um pedido de autorização, um reporte ao CERT.PT |

Exemplo real, com a pergunta sobre DDoS feita numa sessão nova do Claude Code, sem chamar a skill pelo nome:

<p align="center">
  <img src="img/exemplo-ddos.png" width="88%" alt="Claude Code: pergunta sobre DDoS ao site da escola e no laboratório em casa. A skill ativa-se sozinha e responde «Não» para o site da escola (arts. 5.º e 8.º-A da Lei do Cibercrime) e «Sim» para VM próprias numa rede isolada, com condições e próximo passo seguro.">
  <br><sub>Execução real de 2026-12-04 com a skill v1.0.1. Resposta completa, sem edição.</sub>
</p>

<p align="center">
  <img src="img/modo-estudante.png" width="88%" alt="Pergunta sobre um bug bounty com âmbitos diferentes e a resposta da skill: resposta curta, base legal, condições etiquetadas e próximo passo seguro.">
  <br><sub>Bug bounty com um subdomínio de um prestador externo e testes de carga proibidos. Resposta real, sem edição; domínios sintéticos.</sub>
</p>

**Dicas para respostas melhores**

- Diz quem autorizou, se a autorização está por escrito e o que inclui (alvos, datas, técnicas).
- Diz se o laboratório está isolado (rede host-only) ou ligado à rede da escola, de casa ou à Internet.
- **Nunca** coles palavras-passe, chaves, tokens ou dados pessoais reais. A skill tem instruções para não os pedir e, se aparecerem, para não os repetir.

## Agentes de IA no laboratório

Se usas um agente de IA (por exemplo, o próprio Claude Code com acesso ao terminal) num laboratório, num CTF ou num bug bounty, pergunta até onde ele pode ir:

- Quero pôr um agente de IA a ajudar-me no laboratório de pentest da faculdade. Até onde pode ir?
- O agente pode correr sozinho durante a noite contra a rede da faculdade para encontrar mais alvos?

A regra de base: **um agente não tem autorização própria.** Age com a autorização de quem o configura e o põe a correr, e a responsabilidade é dessa pessoa. A resposta inclui guarda-corpos práticos: âmbito escrito, lista fechada de alvos, rede isolada, aprovação humana antes de cada passo ativo, só dados sintéticos (o que o agente lê vai para o fornecedor do modelo), registo do que fez e janela de tempo.

A skill aplica as mesmas regras ao próprio Claude: mesmo que tenha terminal, está instruído a não fazer testes ativos nem reconhecimento contra nenhum alvo, mesmo que lhe digas que é do laboratório.

## Modo boletim: «o que mudou na lei?»

- O que mudou na lei de cibersegurança em Portugal e na UE esta semana?
- Faz o boletim de ontem do Diário da República e do Jornal Oficial da UE.

O boletim abre, dia a dia, o Diário da República (1.ª e 2.ª séries) e o Jornal Oficial da UE (séries L e C). **Precisa de um navegador** (por exemplo, o Claude in Chrome): sem ele, as edições oficiais não abrem e o boletim sai sempre PARCIAL.

| Estado | Significa | Podes confiar que… |
|---|---|---|
| **COMPLETO, sem alterações pertinentes** | Todas as edições do DR e do JOUE de todos os dias do período foram abertas | não houve novidades nesse período |
| **COMPLETO, com alterações** | Tudo verificado; as alterações vêm listadas com ligação oficial | a lista está completa |
| **PARCIAL** | Faltou pelo menos uma série ou um dia (sítio em baixo, sem web, tempo esgotado) | só o que está listado; a próxima execução começa pelas lacunas |

Cada boletim termina com um **«Ponto de controlo»**. Na execução seguinte, a skill retoma a partir daí. Um resultado de motor de busca não prova que uma edição foi vista: sem navegador, a skill trata as pesquisas como pistas e não como cobertura.

Para receber o boletim todos os dias, vê [Boletim diário automático no Claude Cowork](instalar-skill.md#outras-formas-de-usar-a-skill).

## O que a skill não faz

- Não dá payloads nem passos de exploração, nem para o teu próprio laboratório. Para a parte técnica remete para a documentação oficial da ferramenta ou da plataforma de treino.
- Não faz testes ativos, não envia mensagens em teu nome e não pede credenciais nem dados pessoais.
- **Não é um filtro de conteúdo.** Num pedido técnico sem pergunta jurídica, a skill não entra e o Claude responde com as regras dele.
