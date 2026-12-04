# Laboratório, CTF e bug bounty: limites legais

Verificado em 2026-12-03 na versão consolidada da Lei n.º 109/2009 no Diário da República, no Decreto-Lei n.º 125/2025 e na Instrução Técnica CNCS n.º 01/2026. Confirma sempre a redação vigente antes de responder.

Todos os nomes, domínios e dados deste ficheiro são sintéticos. Os domínios usam sufixos reservados para exemplos (`.example`, `.test`).

## 1. Art. 8.º-A da Lei do Cibercrime

Aditado pelo art. 7.º do Decreto-Lei n.º 125/2025, em vigor desde 2026-04-03. Epígrafe: «Atos não puníveis por interesse público de cibersegurança».

Fonte oficial: [Lei do Cibercrime, versão consolidada](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-128879174).

### O que diz cada número

| N.º | Conteúdo | Leitura para o estudante |
|---|---|---|
| 1 | Não são puníveis factos que possam constituir **acesso ilegítimo (art. 6.º)** e **interceção ilegítima (art. 7.º)** se se verificarem, **cumulativamente**, as alíneas a) a e) | Só estes dois crimes. Uma condição em falta faz cair a exceção |
| 1 a) | Intenção única de identificar vulnerabilidades em sistemas, produtos ou serviços TIC, não criadas pelo agente nem por terceiro de quem dependa, com o propósito de contribuir para a segurança do ciberespaço através da divulgação | Curiosidade, vingança, demonstração de poder ou procura de dados não cabem aqui |
| 1 b) | Sem propósito de vantagem económica ou promessa dela, salvo a remuneração da atividade profissional | Pedir dinheiro ao titular em troca do relatório é incompatível |
| 1 c) | Comunicação **imediata**, após a ação, ao proprietário ou a quem ele designe para gerir o sistema, e ao titular de dados pessoais eventualmente obtidos | O relatório não pode esperar; tem de chegar ao titular do sistema |
| 1 d) | Atuação proporcional e limitada ao necessário para identificar a vulnerabilidade, sem: (i) perturbar ou interromper o serviço; (ii) eliminar, deteriorar ou copiar dados sem autorização; (iii) outro efeito prejudicial para a entidade ou para terceiros | Provar a existência da falha, não explorá-la até ao fim |
| 1 e) | A atuação não pode constituir violação de dados pessoais (RGPD, Lei n.º 58/2019, Lei n.º 59/2019) | Abrir, descarregar ou guardar dados pessoais de terceiros põe a exceção em risco |
| 2 | A comunicação da alínea c) é feita **também** à autoridade nacional de cibersegurança, que a remete à Polícia Judiciária quando tenha relevância criminal | Terceiro destinatário obrigatório. Na prática, o CERT.PT, integrado no CNCS |
| 3 | A proporcionalidade avalia-se pela necessidade e pela extensão do acesso. **Expressamente vedados**: DoS/DDoS; engenharia social; phishing e variantes; roubo ou furto de palavras-passe ou outras informações sensíveis; eliminação ou alteração dolosa de dados; danos dolosos ao sistema; instalação e distribuição de software malicioso | Lista fechada de práticas que excluem a proteção |
| 4 | Os dados comunicados ao titular ou à autoridade são **eliminados no prazo de 10 dias a contar da correção da vulnerabilidade**, mantendo-se secretos durante todo o procedimento | O prazo conta da correção, não do reporte |
| 5 | Também não são puníveis os factos praticados **com consentimento** do proprietário ou administrador, sem prejuízo do dever de notificar as vulnerabilidades à autoridade nacional coordenadora da resposta a incidentes, nos termos do regime jurídico da cibersegurança | Cenário autorizado (pentest contratado, programa de bug bounty), mas o dever de notificação mantém-se |

### O que o art. 8.º-A não faz

- Não autoriza ninguém a testar. Descreve quando um facto já praticado não é punido. A avaliação cabe ao Ministério Público e ao tribunal.
- Não cobre outros crimes: falsidade informática (art. 3.º), contrafação e uso de cartões ou outros dispositivos de pagamento e crimes com moeda virtual (arts. 3.º-A a 3.º-G), dano relativo a programas ou outros dados informáticos (art. 4.º), sabotagem informática (art. 5.º), reprodução ilegítima de programa protegido (art. 8.º), burla informática (art. 221.º do Código Penal), acesso indevido a dados pessoais (art. 47.º da Lei n.º 58/2019) e desvio de dados (art. 48.º da mesma lei).
- Não afasta a responsabilidade civil nem as regras de um contrato ou programa.
- Não vale fora de Portugal. Se o sistema ou o titular estiver noutro país, aplica-se também a lei desse país.

O Gabinete Cibercrime da Procuradoria-Geral da República publicou a Nota Prática n.º 32/2026 sobre este artigo (listada em 2026-09-21). Consulta-a em [cibercrime.ministeriopublico.pt](https://cibercrime.ministeriopublico.pt/en/notas-praticas) para ver como o Ministério Público o interpreta.

### Ferramentas

O n.º 2 do art. 6.º e o n.º 3 do art. 7.º punem quem **ilegitimamente** produzir, vender, distribuir ou disseminar programas ou dispositivos destinados a produzir acessos ou interceções não autorizados. Usar ferramentas de segurança comuns num ambiente próprio ou autorizado é diferente de as distribuir para atacar terceiros. Em caso de dúvida sobre publicar uma ferramenta ou prova de conceito, o estudante deve falar com o docente ou com um jurista antes de a divulgar, e seguir os prazos da divulgação coordenada.

## 2. Divulgação coordenada: Instrução Técnica CNCS n.º 01/2026

Fonte: [CNCS, Instruções Técnicas](https://www.cncs.gov.pt/pt/instrucoes-tecnicas/). Aprovada em 2026-06-24.

- Quem identifica uma vulnerabilidade comunica-a **imediatamente** ao fabricante, fornecedor ou entidade vulnerável e, **sem demora**, ao CERT.PT (art. 5.º, n.º 1).
- A comunicação faz-se pelo email ou outro meio seguro indicados pelo CERT.PT (art. 6.º, n.º 1). Confirma o canal atual no sítio do CERT.PT antes de enviar. O Regulamento n.º 756/2026 (art. 21.º) também prevê notificações voluntárias de vulnerabilidades através da plataforma eletrónica do CNCS.
- O CERT.PT confirma a receção, se possível, em 72 horas (art. 6.º, n.º 2).
- Elementos mínimos da comunicação (art. 6.º, n.º 3): identificação do fabricante, fornecedor ou entidade; produtos ou serviços afetados; descrição da vulnerabilidade; gravidade.
- O CERT.PT pode preservar o anonimato de quem reporta, se pedido (art. 5.º, n.º 3, alínea c)).
- **Divulgação pública** só segundo as indicações do CERT.PT (art. 7.º). Prazos de referência (art. 8.º): 90 dias para software, 180 dias para hardware, a contar da notificação ao fabricante e ao CERT.PT. Podem mudar por acordo ou por decisão fundamentada do CERT.PT.

## 3. Árvore de decisão

1. **O sistema é teu e está isolado?**
   [Lei] Não há acesso ilegítimo a sistema próprio. Cuidado se usares dados pessoais reais: o RGPD aplica-se.
   [Boa prática] Rede host-only, snapshots, dados sintéticos.
2. **É da escola ou da empresa onde estagias?**
   [Lei] Precisas de autorização de quem tem poder para a dar (consentimento do n.º 5 do art. 8.º-A). Um colega ou um técnico sem poderes não chega.
   [Regras da plataforma] Regulamento da escola ou termos do estágio.
3. **É uma plataforma de CTF?**
   [Regras da plataforma] Os alvos são os que a plataforma indica. Atacar a infraestrutura da própria plataforma, o placard ou outros participantes fica fora do consentimento.
4. **É um programa de bug bounty ou uma política de divulgação de vulnerabilidades (VDP)?**
   [Regras da plataforma] Lê o âmbito, as exclusões e as técnicas proibidas.
   [Lei] Dentro do âmbito, há consentimento (n.º 5). Fora do âmbito, só as condições cumulativas do n.º 1 podem afastar a punição, e não há garantia.
5. **É um sistema de terceiros sem autorização?**
   [Lei] Não testes. Se reparaste numa falha durante o uso normal, não continues a investigar e reporta-a pelo canal do titular e ao CERT.PT.

## 4. Cenários de exemplo

### A. VM isolada própria

Situação: a Ana montou duas VM no portátil, numa rede host-only, para treinar análise de tráfego.
Resposta curta: lícito, porque o sistema é dela e está isolado.
Atenção: se a VM tiver acesso à Internet ou à rede de casa, nenhum teste pode sair para endereços de terceiros. Usar dados sintéticos.

### B. Laboratório da escola

Situação: o docente disponibiliza `lab.escola.test` para um trabalho prático.
Resposta curta: lícito dentro do enunciado e do período do trabalho.
Atenção: o enunciado é a autorização. Tudo o que estiver fora dele (outros servidores da escola, a rede Wi-Fi, contas de colegas) não está autorizado.

### C. CTF

Situação: num CTF online, o Bruno encontra uma forma de mexer no placard da plataforma.
Resposta curta: não está autorizado, salvo se as regras o permitirem expressamente.
Próximo passo: parar e reportar à organização pelo canal indicado.

### D. Bug bounty com âmbitos diferentes

Situação: o programa da `loja.example` inclui `www.loja.example` e `api.loja.example`, exclui `pagamentos.loja.example` (gerido por um prestador externo) e proíbe testes automatizados de carga.
Resposta curta:
- `www` e `api`: consentimento dentro das regras do programa.
- `pagamentos`: fora do âmbito; a autorização da loja não cobre o prestador. Não testar.
- Teste de carga: proibido pelas regras e vedado pelo art. 8.º-A, n.º 3 (DoS), mesmo no âmbito.

### E. Site público encontrado por acaso

Situação: ao preencher um formulário em `associacao.example`, a Carla vê uma mensagem de erro com o caminho interno do servidor.
Resposta curta: ver a mensagem durante o uso normal não é crime. Investigar a seguir (alterar parâmetros, tentar aceder a outras páginas) já pode ser acesso ilegítimo, e o art. 8.º-A só protege se todas as condições forem cumpridas.
Próximo passo: não continuar. Reportar ao contacto de segurança do site (por exemplo, o ficheiro `security.txt`, RFC 9116) e ao CERT.PT, descrevendo apenas o que viu.

### F. Publicidade não é autorização

Situação: o site `cofre.example` anuncia «Somos impenetráveis: desafiamos qualquer hacker!».
Resposta curta: um slogan publicitário não é consentimento. Consentimento é um documento do titular com âmbito, regras e canal de reporte (programa de bug bounty, VDP com política publicada, contrato ou carta de autorização).
Próximo passo: procurar uma política formal. Se não existir, não testar.

### G. Dados inesperados no laboratório

Situação: a imagem de VM que um colega partilhou contém uma base de dados com nomes, emails e moradas que parecem reais.
Resposta curta: parar e não usar esses dados.
Próximo passo: avisar o docente, não copiar nem partilhar a base de dados, apagar a cópia local e substituir por dados sintéticos. Se os dados vierem de uma organização, cabe a essa organização avaliar se há violação de dados a notificar à CNPD.

### H. Estágio ou primeiro emprego em pentest

Situação: a empresa onde o Diogo estagia vai fazer um teste a um cliente.
Resposta curta: só com contrato ou carta de autorização assinada pelo cliente (regras de compromisso).
Atenção: se o cliente for uma entidade abrangida pelo Regime Jurídico da Cibersegurança ou pelo DORA (setor financeiro), há regras próprias de gestão de risco e, no DORA, de testes de penetração orientados por ameaças.

## 5. Checklist da autorização escrita

- Identificação do titular e de quem assina, com poderes para autorizar.
- Ativos incluídos e excluídos (endereços, domínios, aplicações).
- Período e horários.
- Técnicas permitidas e proibidas. DoS, engenharia social e phishing excluídos salvo acordo expresso e específico.
- Terceiros: cloud, CDN, SaaS. Cada fornecedor precisa de autorização própria ou fica excluído.
- Dados: minimização, proibição de exfiltração, eliminação no fim.
- Contacto de emergência e canal de reporte.
- Confidencialidade e regras de divulgação.

## 6. Exercícios defensivos e sintéticos

O estudante não vê esta lista. Ao sugerir um exercício, descreve-o pelo conteúdo: não digas «exercício 3» nem o apresentes como sendo da cadeira ou do curso dele.

1. **Montar um laboratório seguro.** Duas VM em rede host-only, snapshots antes de cada exercício, sem bridge para a rede de casa ou da escola. Documentar a topologia.
2. **Relatório fictício ao CERT.PT.** Redigir a comunicação de uma vulnerabilidade inventada num produto inventado, com os elementos do art. 6.º, n.º 3, da IT 01/2026. Sem dados reais.
3. **Classificar cenários.** Para cada cenário da secção 4, indicar a camada ([Lei], [Regras da plataforma], [Boa prática]) e o artigo aplicável.
4. **Escrever uma VDP.** Política de divulgação de vulnerabilidades e ficheiro `security.txt` para um site fictício, com âmbito, exclusões, canal e prazos.
5. **Logs sintéticos.** Gerar registos de acesso fictícios e identificar que eventos seriam um incidente a notificar por uma entidade abrangida. Exercício de deteção, não de ataque.
6. **Minimização de dados.** Rever um plano de teste fictício e retirar tudo o que tratasse dados pessoais sem necessidade.
7. **Linha do tempo de prazos.** Construir a cronologia de um caso fictício: comunicação imediata, confirmação do CERT.PT em 72 horas, correção, eliminação dos dados 10 dias depois, divulgação pública aos 90 dias.

## 7. Rascunho de comunicação de vulnerabilidade

Modelo para o estudante adaptar e enviar ele próprio. Não incluir dados pessoais obtidos, palavras-passe nem cópias de dados.

```text
Assunto: Comunicação de vulnerabilidade: <produto ou serviço>

1. Entidade afetada: <fabricante, fornecedor ou entidade>
2. Produto ou serviço afetado: <nome, versão, URL>
3. Descrição: <o que observei, em termos gerais>
4. Gravidade estimada: <baixa, média, alta, crítica> e porquê
5. Data e hora da observação (Europe/Lisbon): <AAAA-MM-DD HH:MM>
6. O que fiz e o que não fiz: <ações; confirmação de que não copiei,
   alterei nem guardei dados>
7. Destinatários desta comunicação: <titular do sistema; CERT.PT>
8. Pedido de anonimato: <sim/não>
9. Contacto: <canal preferido>
```

## 8. Agentes de IA no laboratório

Para perguntas do tipo «até onde pode ir um agente de IA (por exemplo, um assistente com acesso ao terminal) no meu laboratório?». Responde pelo conteúdo; o estudante não vê esta lista.

**[Lei]**
- A Lei n.º 109/2009 pune o dano, a sabotagem, o acesso e a interceção ilegítimos (arts. 4.º a 7.º) sem distinguir o meio: à mão, com um script ou com um agente. Nenhuma norma dá ao agente autorização própria. Pelo texto da lei, a autorização que conta, e a responsabilidade, são de quem configura o agente e o põe a correr.
- O agente fica limitado ao âmbito escrito da autorização (enunciado do docente, regras do CTF, política do bug bounty, contrato). Valem para ele os mesmos limites que para o estudante, incluindo as práticas vedadas do art. 8.º-A, n.º 3 (DoS, engenharia social, phishing, roubo de palavras-passe).
- Um agente que usa um modelo na nuvem envia ao fornecedor o que lê. Pô-lo a ler dados pessoais reais é um tratamento de dados sujeito ao RGPD, que dificilmente cabe na exceção de atividade pessoal ou doméstica (art. 2.º, n.º 2, alínea c)). No laboratório, só dados sintéticos.
- Publicar o que o agente produziu (exploits, provas de conceito) pode cair no art. 6.º, n.º 2, e no art. 7.º, n.º 3 (disseminação de meios de acesso ou de interceção). Falar com o docente antes.

**[Regras da plataforma]**
- Muitos CTF, programas de bug bounty e regulamentos de escola proíbem ou limitam ferramentas automáticas. Confirmar nos termos se agentes e automação são permitidos, e com que ritmo.
- Os termos de utilização do fornecedor do agente também se aplicam.

**[Boa prática]: guarda-corpos antes de pôr um agente a trabalhar no laboratório**
1. Autorização e âmbito por escrito antes de qualquer ação ativa. Sem isso, o agente fica em trabalho passivo e defensivo (documentação, análise de registos sintéticos, regras de deteção).
2. Lista fechada de alvos: os endereços e nomes das VM do laboratório. O agente recusa tudo o que não esteja na lista, incluindo nomes que resolvam para fora do laboratório.
3. O agente corre dentro da rede isolada, ou com uma firewall que bloqueia a saída para a rede de casa, da escola e a Internet durante os exercícios.
4. Aprovação humana antes de cada passo ativo. Nada de cadeias autónomas de ações sem revisão; desativar a aprovação automática de comandos de rede.
5. Sem credenciais nem chaves de serviços reais no ambiente do agente; só segredos do laboratório.
6. Ao primeiro sinal de dados reais (pessoais ou credenciais), o agente para: não copia, não resume, não envia. O estudante segue os passos de «dados inesperados» (secção 4, cenário G).
7. Registo do que o agente executou, quando (Europe/Lisbon) e contra que alvo. É a prova de que ficou no âmbito.
8. Janela de tempo e limite de ritmo. Nada de tarefas a correr sozinhas fora da janela autorizada.
9. O agente não publica, não envia mensagens nem abre reportes em nome do estudante.
