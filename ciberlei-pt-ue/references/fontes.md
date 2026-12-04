# Fontes oficiais e como consultá-las

Data da última verificação deste ficheiro: **2026-12-03** (Europe/Lisbon). As datas abaixo foram lidas nas páginas oficiais indicadas nesse dia. Antes de usar qualquer data como certa, volta a abrir a ligação.

## 1. Publicações oficiais a inspecionar no boletim

### Diário da República (DR)

- Página inicial: <https://diariodarepublica.pt/dr/home>
- O sítio é uma aplicação que só mostra conteúdo depois de carregar JavaScript. Um pedido HTTP simples devolve uma página vazia. Usa um navegador (ou uma ferramenta que renderize a página).
- **Atos por série e por dia**: na página inicial, separador «1.ª Série» ou «2.ª Série», calendário «Procure atos publicados por data». Só os dias com publicações aparecem como ligação («Ir para o dia AAAA-MM-DD»). Fins de semana e feriados sem ligação significam que não houve edição.
- **Índice de uma edição**: `https://diariodarepublica.pt/dr/detalhe/diario-republica/<número>-<ano>-<id>`. Os suplementos têm um identificador próprio e aparecem no mesmo dia como «Suplemento do Diário da República n.º …».
- **2.ª série**: cada edição tem centenas de atos, divididos em partes (C Governo, D Tribunais e Ministério Público, E Entidades administrativas independentes, F Regiões Autónomas, G Empresas públicas, H Autarquias, I Outras entidades, L Contratos públicos). O índice da edição permite 50 resultados por página. Verifica que o número de atos lidos coincide com «N de M resultados».
- Se a paginação ficar num número de página impossível (por exemplo «Página 13 de 1»), recarrega a página.
- Versões consolidadas: ligação «Versão Consolidada» na página do diploma. Separador «Análise Jurídica > Modificações» mostra alterações produzidas e sofridas, com a data a partir da qual produzem efeitos.
- PDF dos atos: `files.diariodarepublica.pt`.

### Jornal Oficial da União Europeia (JOUE) no EUR-Lex

- Acesso direto: <https://eur-lex.europa.eu/oj/direct-access.html?locale=pt>
- Vista diária da série L: `https://eur-lex.europa.eu/oj/daily-view/L-series/default.html?locale=pt&ojDate=DDMMAAAA`
- Vista diária da série C: `https://eur-lex.europa.eu/oj/daily-view/C-series/default.html?locale=pt&ojDate=DDMMAAAA`
- Quando não há JO numa data (fins de semana, feriados), a vista diária mostra a última data com publicação. **Confirma sempre a data no cabeçalho** antes de contar o dia como verificado.
- Datas de um ato (entrada em vigor, aplicação, prazos de transposição): `https://eur-lex.europa.eu/legal-content/PT/ALL/?uri=CELEX:<n.º CELEX>`, secção «Datas».

### Complementos (não substituem o DR nem o JOUE)

| Fonte | Ligação | Para quê |
|---|---|---|
| CNCS, Instruções Técnicas | <https://www.cncs.gov.pt/pt/instrucoes-tecnicas/> | Instruções técnicas do regime jurídico (em 2026-12-03 só constava a IT n.º 01/2026, atualizada em 2026-06-26) |
| CNCS e CERT.PT | <https://www.cncs.gov.pt/> | Notícias, alertas, canal de reporte de vulnerabilidades |
| Gabinete Cibercrime, Ministério Público | <https://cibercrime.ministeriopublico.pt/en/notas-praticas> | Notas práticas, incluindo a n.º 32/2026 sobre o art. 8.º-A |
| CNPD | <https://www.cnpd.pt/> | Orientações sobre proteção de dados |
| Observatório Legislativo do Parlamento Europeu | <https://oeil.europarl.europa.eu/> | Estado de propostas da UE |

## 2. Direito português

| Ato | Ligação oficial | Estado verificado em 2026-12-03 |
|---|---|---|
| Lei n.º 109/2009, de 15 de setembro (Lei do Cibercrime) | [Original](https://diariodarepublica.pt/dr/detalhe/lei/109-2009-489693) · [Consolidada](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2009-128879174) | Só três diplomas a alteraram: Lei n.º 79/2021 (altera arts. 3.º, 6.º, 19.º, 20.º, 21.º, 25.º e 30.º e adita arts. 3.º-A a 3.º-G sobre meios de pagamento, desde 2021-12-24); DL n.º 125/2025 (altera art. 2.º, que passa a definir «vulnerabilidade» na alínea h), e adita art. 8.º-A, desde 2026-04-03); Lei n.º 55/2026 (adita arts. 26.º-A a 26.º-C e divide o capítulo IV em secções, desde 2026-08-25). O art. 17.º (apreensão de correio eletrónico) mantém a redação de 2009. Revogou a Lei n.º 109/91 a partir de 2009-10-15 |
| Diplomas que aplicam ou regulamentam a Lei do Cibercrime | DR, «Análise Jurídica > Outros Tipos» da Lei n.º 109/2009 | Lei n.º 88/2017 (decisão europeia de investigação em matéria penal); Portaria n.º 694/2010 (condições técnicas e de segurança das comunicações, arts. 12.º e 18.º) |
| Diplomas em que a Lei do Cibercrime se apoia | Mesmo separador, «Aplica/Regulamenta» | Lei n.º 144/99 (cooperação judiciária internacional em matéria penal), base do capítulo IV da Lei do Cibercrime e também alterada pela Lei n.º 55/2026 (art. 21.º); Código de Processo Penal (DL n.º 78/87); Lei n.º 101/2001 (ações encobertas, art. 19.º); DL n.º 11/2007; Lei n.º 67/98 (revogada pela Lei n.º 58/2019) |
| Acórdão do Supremo Tribunal de Justiça n.º 10/2023 (fixação de jurisprudência) | [DR 1.ª série n.º 218/2023](https://diariodarepublica.pt/dr/detalhe/acordao-supremo-tribunal-justica/10-2023-224081976) | «Na fase de inquérito, compete ao juiz de instrução ordenar ou autorizar a apreensão de mensagens de correio eletrónico […] independentemente de se encontrarem abertas (lidas) ou fechadas (não lidas)», nos termos do art. 17.º |
| Acórdão do Tribunal Constitucional n.º 687/2021 | DR 1.ª série n.º 185/2021 (associado à Lei n.º 109/2009 no DR) · [Tribunal Constitucional](https://www.tribunalconstitucional.pt/) | Fiscalização preventiva de um decreto da Assembleia da República que permitiria ao Ministério Público autorizar a apreensão de correio eletrónico; pronunciou-se pela inconstitucionalidade e a alteração ao art. 17.º não entrou em vigor. Resumo baseado em fontes secundárias; texto integral não lido nesta verificação |
| Decreto-Lei n.º 125/2025, de 4 de dezembro (Regime Jurídico da Cibersegurança; transpõe a Diretiva (UE) 2022/2555) | [DR 1.ª série n.º 234/2025](https://diariodarepublica.pt/dr/detalhe/decreto-lei/125-2025-962603401) | Art. 7.º adita o art. 8.º-A. Art. 10.º (produção de efeitos): n.º 1, alínea d) do art. 9.º só depois da substituição de regulamentos da ANACOM; n.º 2, certas normas do regime (n.ºs 1 e 2 do art. 27.º, arts. 28.º a 30.º, art. 33.º, alíneas b), c) e f) do n.º 1 do art. 61.º) produzem efeitos 24 meses após a publicação da regulamentação dos arts. 8.º, 14.º, 26.º, 31.º, 32.º e 83.º. Art. 11.º: entra em vigor 120 dias após a publicação; o DR regista efeitos a partir de 2026-04-03. Sem modificações sofridas registadas. O DR só regista o Regulamento n.º 756/2026 como regulamentação deste decreto-lei. Não está confirmado por fonte oficial que essa regulamentação esteja completa para efeitos do art. 10.º, n.º 2 (o próprio art. 35.º, n.º 2, do regulamento remete para instruções técnicas futuras); não calcules a data final dos 24 meses sem essa confirmação |
| Regulamento n.º 756/2026, de 22 de junho (CNCS; execução do regime jurídico) | [DR 2.ª série n.º 118/2026](https://diariodarepublica.pt/dr/detalhe/regulamento/756-2026-1134399056) | Art. 34.º: entra em vigor no dia seguinte à publicação (2026-06-23). Art. 35.º: produz efeitos na entrada em vigor, sem prejuízo do n.º 2 do art. 10.º do DL 125/2025; normas que dependam de instruções técnicas produzem efeitos com a publicação destas; n.º 3, dever de enviar já a informação determinável. Art. 21.º: notificação voluntária de incidentes, ciberameaças, quase incidentes ou vulnerabilidades por qualquer pessoa. Sem modificações registadas no DR |
| Instrução Técnica CNCS n.º 01/2026 (divulgação coordenada de vulnerabilidades) | [Página do CNCS](https://www.cncs.gov.pt/pt/instrucoes-tecnicas/) | Aprovada em 2026-06-24. Prazos de divulgação no art. 8.º |
| Lei n.º 58/2019, de 8 de agosto (execução do RGPD) | [DR](https://diariodarepublica.pt/dr/detalhe/lei/58-2019-123815982) | Sem modificações sofridas registadas no DR. Art. 47.º, acesso indevido a dados pessoais; art. 48.º, desvio de dados. Revogou a Lei n.º 67/98 |
| Lei n.º 59/2019, de 8 de agosto (dados pessoais na prevenção e investigação criminal; transpõe a Diretiva (UE) 2016/680) | [DR 1.ª série n.º 151/2019](https://diariodarepublica.pt/dr/detalhe/lei/59-2019-123815983) | Citada no art. 8.º-A. Sem modificações registadas no DR |
| Lei n.º 55/2026, de 20 de agosto (transpõe a Diretiva (UE) 2023/1544; sanções do Regulamento (UE) 2023/1543) | [DR 1.ª série n.º 161/2026](https://diariodarepublica.pt/dr/detalhe/lei/55-2026-1160472900) | Art. 22.º adita os arts. 26.º-A a 26.º-C à Lei do Cibercrime; art. 24.º cria duas secções no capítulo IV. Sem norma de entrada em vigor própria; o DR regista efeitos a partir de 2026-08-25. Art. 25.º: os prestadores de serviços que já operavam na UE em 2026-02-18 têm 6 meses a contar da entrada em vigor para designar estabelecimento ou representante legal |
| Lei n.º 74/98, de 11 de novembro (publicação, identificação e formulário dos diplomas) | [Versão consolidada](https://diariodarepublica.pt/dr/legislacao-consolidada/lei/1998-34448175) | Art. 2.º: vigência no dia fixado, nunca no da publicação; sem data fixada, 5.º dia após a publicação, contado do dia seguinte à disponibilização no sítio do DR. Art. 5.º: retificações só para lapsos e erros materiais, até 60 dias após o texto retificado (sob pena de nulidade), com efeitos desde a entrada em vigor do texto retificado |
| Código Penal, art. 221.º (burla informática) | Pesquisar no DR, versão consolidada | Não abrangido pelo art. 8.º-A |

## 3. Direito da União Europeia

Datas lidas na secção «Datas» do EUR-Lex em 2026-12-03. As duas linhas da Convenção das Nações Unidas contra o Cibercrime foram lidas no CELLAR do Serviço das Publicações da UE em 2026-12-04.

| Ato | CELEX · ELI | Datas |
|---|---|---|
| Diretiva (UE) 2022/2555 (NIS2) | [32022L2555](https://eur-lex.europa.eu/legal-content/PT/ALL/?uri=CELEX:32022L2555) · <http://data.europa.eu/eli/dir/2022/2555/oj> | Entrada em vigor 2023-01-16; transposição até 2024-10-17; aplicação pelos Estados-Membros a partir de 2024-10-18; reapreciação até 2027-10-17 |
| Diretiva 2013/40/UE (ataques contra sistemas de informação) | [32013L0040](https://eur-lex.europa.eu/legal-content/PT/ALL/?uri=CELEX:32013L0040) · <http://data.europa.eu/eli/dir/2013/40/oj> | Entrada em vigor 2013-09-03; transposição até 2015-09-04 |
| Regulamento (UE) 2016/679 (RGPD) | [32016R0679](https://eur-lex.europa.eu/legal-content/PT/ALL/?uri=CELEX:32016R0679) · <http://data.europa.eu/eli/reg/2016/679/oj> | Entrada em vigor 2016-05-24; aplicação desde 2018-05-25 |
| Regulamento (UE) 2024/2847 (Regulamento de Ciber-Resiliência, CRA) | [32024R2847](https://eur-lex.europa.eu/legal-content/PT/ALL/?uri=CELEX:32024R2847) · <http://data.europa.eu/eli/reg/2024/2847/oj> | Entrada em vigor 2024-12-10; aplicação parcial 2026-06-11 (capítulo IV, organismos de avaliação da conformidade) e 2026-09-11 (art. 14.º, obrigações de comunicação dos fabricantes); aplicação geral 2027-12-11 (art. 71.º, n.º 2) |
| Regulamento (UE) 2022/2554 (DORA) | [32022R2554](https://eur-lex.europa.eu/legal-content/PT/ALL/?uri=CELEX:32022R2554) · <http://data.europa.eu/eli/reg/2022/2554/oj> | Entrada em vigor 2023-01-16; aplicação desde 2025-01-17 |
| Regulamento (UE) 2019/881 (Regulamento Cibersegurança) | <http://data.europa.eu/eli/reg/2019/881/oj> | Definições de vulnerabilidade e de produto TIC usadas na lei portuguesa; datas não reverificadas |
| Regulamento (UE) 2023/1543 (ordens europeias de produção e conservação de prova eletrónica) | [32023R1543](https://eur-lex.europa.eu/legal-content/PT/ALL/?uri=CELEX:32023R1543) | Entrada em vigor 2023-08-17; aplicação desde 2026-08-18 |
| Diretiva (UE) 2023/1544 (representantes legais para recolha de prova eletrónica) | [32023L1544](https://eur-lex.europa.eu/legal-content/PT/ALL/?uri=CELEX:32023L1544) | Entrada em vigor 2023-08-17; transposição até 2026-02-18 |
| Decisão (UE) 2026/1347 do Conselho (celebração, em nome da UE, da Convenção das Nações Unidas contra o Cibercrime) | 32026D1347 · <http://data.europa.eu/eli/dec/2026/1347/oj> | Adotada e em vigor em 2026-06-04; publicada no JO em 2026-06-19. Verificado em 2026-12-04 no CELLAR do Serviço das Publicações |
| Convenção das Nações Unidas contra o Cibercrime (texto publicado no JO) | 22026A01348 · <http://data.europa.eu/eli/convention/2026/1348/oj> | Assinada em 2025-10-25; publicada no JO em 2026-06-19; **ainda sem data de entrada em vigor** em 2026-12-04 (CELLAR) |

## 4. A acompanhar (sem efeito jurídico até serem adotados ou entrarem em vigor)

| Iniciativa | Tipo | Ligação | Nota |
|---|---|---|---|
| Entrada em vigor da Convenção das Nações Unidas contra o Cibercrime | Convenção já celebrada pela UE (Decisão 2026/1347), ainda não em vigor | <http://data.europa.eu/eli/convention/2026/1348/oj> | Acompanhar a publicação da data de entrada em vigor no JO. A resolução do Parlamento Europeu que aprovou a celebração (2026-05-20) só foi publicada no JO C em 2026-12-01 (<http://data.europa.eu/eli/C/2026/5756/oj>); essa publicação tardia não muda nada |
| Proposta de diretiva de simplificação e alinhamento com o Regulamento Cibersegurança, COM(2026) 13 (altera a NIS2) | Proposta da Comissão (janeiro de 2026) | [Comissão Europeia](https://digital-strategy.ec.europa.eu/en/library/proposal-directive-regards-simplification-measures-and-alignment-cybersecurity-act) | Ligação encontrada por pesquisa; texto não lido nesta verificação. Confirmar estado no EUR-Lex e no OEIL |
| Pacote «Digital Omnibus» (novembro de 2025): ponto único de notificação de incidentes | Proposta da Comissão | [Comissão Europeia, Digital Rulebook](https://digital-strategy.ec.europa.eu/en/policies/digital-rulebook) | Idem. Afetaria NIS2, RGPD, DORA, CRA e outros |

## 5. Termos de pesquisa

Termos genéricos: cibersegurança, cibercrime, segurança das redes e sistemas de informação, vulnerabilidade, incidente, dados pessoais, proteção de dados, prova digital, prova eletrónica, ciber-resiliência, resiliência operacional digital, identificação eletrónica, Centro Nacional de Cibersegurança, Gabinete Nacional de Segurança.

Identificadores: 109/2009, 125/2025, 58/2019, 59/2019, 756/2026, 2022/2555, 2013/40, 2016/679, 2024/2847, 2022/2554, 2019/881, 2023/1543, 2023/1544.

Atenção a falsos positivos: concursos para «sistemas de informação», aquisições de equipamento informático e nomeações de pessoal no CNCS aparecem com frequência e quase nunca alteram regras. Lê o sumário antes de os incluir.
