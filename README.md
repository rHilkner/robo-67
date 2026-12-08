# Robô 67

Jogo idle/clicker sobre um programador que começa codando no quarto e vai crescendo até... bem, até onde a tecnologia deixar. Visual isométrico vetorial, pensado primeiro para celular.

O jogo inteiro é um único arquivo: `index.html` (HTML + CSS + JavaScript em canvas, sem dependências além da fonte Rubik do Google Fonts). Para jogar, abra o arquivo no navegador.

## Como funciona

- **Linhas de código**: tocar no PC gera linhas. IAs e pessoas da equipe geram linhas sozinhas.
- **Dinheiro**: produtos custam linhas e rendem dinheiro por dia.
- **Tempo**: 1 hora do jogo = 1 segundo. Um dia dura 24 segundos. Aluguéis e salários são cobrados no fim do dia.
- **Bugs**: com 3+ produtos, bugs andam pelo cenário e cortam a receita. Toque para esmagar.
- **Boosts**: compras temporárias com recarga, com preço proporcional à receita.
- **Segredos**: easter eggs escondidos no cenário dão bônus de produção.
- **Renomear empresa**: a partir do nível 2, a engrenagem no canto superior direito abre os ajustes com a opção de trocar o nome da empresa.

## Níveis

| # | Nível | Status | Meta para concluir |
|---|-------|--------|--------------------|
| 1 | O Quarto | pronto | Juntar $5 milhões e abrir a startup |
| 2 | A Startup | pronto | Virar unicórnio (valuation de $1 bilhão na Série B), passando por Seed e Série A |
| 3 | A Sede | pronto | 1 bilhão de usuários (marcos de 10 mi e 100 mi no caminho) |
| 4 | Big Tech | pronto | Valor de mercado de $1 trilhão (marcos de $250 bi e $500 bi) |
| 5 | Cidade Inteligente | pronto | Conectar os 16 bairros com felicidade de 85% (marcos em 4, 8 e 12 bairros) |
| 6 | Estação Orbital | pronto | 800 PFLOPS e o laser de dados para Marte ($200 tri) |
| 7 | Colônia em Marte | pronto | 5.000 colonos e a sonda Ícaro rumo ao Sol ($3 quatri) |
| 8 | Esfera de Dyson | pronto | 100% do Sol coberto (208 coletores) e acender a esfera ($2 qui) |
| 9 | Laboratório do Tempo | pronto | 36 commits no passado e voltar ao quarto ($5.000 qui) |
| 10 | O Multiverso | pronto | Universo v10 e reescrever o nível 1 ($200 sep); final e Nova jornada+ |

O roteiro completo está em [`ROADMAP.md`](ROADMAP.md).

### Nível 1 · O Quarto
Quarto isométrico com o programador, o gato, a cafeteira e o mural de apps. Produtos: App, Jogo mobile, Plataforma SaaS, Rede social. Equipe: Estudar (nível do programador), Claudinho, Claudão, Claudinho QA, Claudinho Marketing. Setup com 10 melhorias reveladas em sequência. O programador levanta quando você para de tocar (café, livro, cochilo, alongamento) e só produz e orienta as IAs enquanto está na mesa.

Segredos do nível 1: carinho demais no gato, a caneca de café, o pôster SHIP IT, o relógio depois da meia-noite, a janela à noite e esmagar 20 bugs na mão.

### Nível 2 · A Startup
Escritório com zonas em obra que se abrem (área de convivência separada por vidro, sala ao lado) e um **mezanino**: um andar de cima com mais 4 mesas, numa vista própria. Suba pela escada em caracol ou pelo botão no canto da cena; um ponto vermelho avisa se o servidor caiu ou há bugs no térreo. Pessoas ocupam mesas (limite de 3 → 7 → 11 com o mezanino → +3 remotas), recebem salário e rendem conforme a **moral**, que sobe com mimos (café, plantas, sofá, geladeira, pingue-pongue, videogame, cachorro) e RH. O **servidor cai** de vez em quando (toque no rack ou contrate SRE). A meta é o **valuation** (receita anual × 5): rodadas Seed ($10 mi) e Série A ($100 mi), e a fase termina quando a startup vira **unicórnio** ($1 bilhão). Ritmo calibrado com `sim/nivel2_real.py` para cerca de 40 minutos. O nível de Estudar continua do nível 1.

Segredos do nível 2: patinho de borracha, o gato, a foto do quarto, café em excesso, estrela cadente, carinho no cachorro, interromper o pingue-pongue, programar de madrugada e ouvir as frases da equipe.

### Nível 3 · A Sede
Prédio em corte que cresce andar por andar (subsolo com data center, térreo com recepção, departamentos, refeitório, academia, diretoria e telhado com o nome da empresa e heliponto). A câmera é arrastável na vertical. Entra um terceiro recurso, **usuários**:

- Receita por dia = usuários × receita por usuário (subida pelos produtos de monetização e pelos squads de vendas).
- Todo dia uma parte dos usuários vai embora (3% na base); squads de suporte e chatbot seguram essa perda.
- Crescimento vem de squads de marketing, produtos de crescimento e campanhas pagas.
- Os **racks** do data center limitam a capacidade: acima dela, a receita cai 30% e a perda triplica.
- Squads ocupam andares (4 por andar, até 2 andares por departamento). Salários no fim do dia.
- Eventos: o servidor do subsolo cai (toque no data center para reiniciar; fora do ar a receita cai 40%) e visitantes VIP chegam na recepção (toque para levar ao elevador e ganhar bônus).

Segredos do nível 3: gongo de vendas, o gato na recepção, as fotos da história no térreo, a visita do futuro, música de elevador, voo de helicóptero, maratona na esteira e fogos no topo à noite.

### Nível 4 · Big Tech
Campus a céu aberto com a torre-sede no centro, lago com chafariz, praça com a estátua do Robô 67, Museu do Quarto, pessoas, ciclistas e drones.

- **Prédios do campus** (até o nível 3, com manutenção diária): engenharia, data center, marketing, atendimento, comunicação, laboratório de IA e parque.
- **Aquisições**: 8 startups com bônus permanentes, reveladas em sequência; viram casinhas com nome no campus.
- **Reputação** (0 a 100%): multiplica o crescimento e o valor de mercado e reduz a perda de usuários. Sobe com comunicação, parque e aquisições.
- **Crises** a cada ~1 minuto, com duas escolhas e 22 s para responder: vazamento de dados, multa antitruste, meme viral, apagão global, convite para podcast.
- O mundo tem 8 bilhões de pessoas: perto disso o crescimento desacelera.
- **Valor de mercado** = receita anual × 4 × (0,5 + reputação).

Segredos do nível 4: patinho gigante no lago, o gato no topo da sede, a estátua do Robô 67, o Museu do Quarto, pegar um drone, arco-íris no chafariz, o ciclista e fogos na sede à noite.

### Nível 5 · Cidade Inteligente
Mapa isométrico de uma cidade com 16 bairros. Bairros desconectados ficam cinza e "offline"; os conectados ganham cor e acendem as janelas à noite. Carros autônomos rodam nas ruas, drones voam entre a sede e os bairros, e um ônibus amarelo da Linha 67 faz a volta da cidade.

- **Bairros**: cada um aumenta a receita e comporta 4 frotas de carros e 4 de drones.
- **Energia**: fazendas solares só geram de dia; turbinas e usinas de fusão geram sempre; baterias guardam energia para a noite. Se faltar, há **apagão**: a cidade escurece, a receita cai pela metade e a felicidade despenca.
- **Trânsito**: carros além da capacidade das ruas (4 por bairro + 3 por IA de trânsito) engarrafam e derrubam a felicidade.
- **Felicidade** (0 a 100%): multiplica a receita. Sobe com o app do cidadão, parques e o festival.
- Software da cidade custa linhas: IA de trânsito, app do cidadão, rede inteligente (−8% de consumo) e pagamentos (+10% de receita).

Segredos do nível 5: o gato no topo da sede, o ônibus da Linha 67, a ventania (toque rápido nas turbinas), o semáforo disco, o balão, o foguete na beira do mapa, o patinho na fonte e o cometa à noite.

### Nível 6 · Estação Orbital
Uma estação no espaço, com a Terra embaixo, a Lua no canto e um céu estrelado. Cada módulo comprado sobe num foguete e se encaixa na treliça.

- **Módulos** (ocupam vagas na treliça): data center (+10 PFLOPS, gasta 2 MW), laboratório (linhas), habitação (astronautas) e torre laser (derruba destroços).
- **Desmontar**: cada card de módulo tem "Desmontar 1" (toque duas vezes); tira primeiro um módulo quebrado, devolve 30% do preço e libera a vaga.
- **Treliça** abre +4 vagas e espaço para 2 asas solares; **asas solares** dão energia.
- **Astronautas**: cada 2 data centers precisam de 1; sem gente suficiente o processamento cai. Eles consertam módulos quebrados.
- **Destroços e chuva de meteoros**: pedras voam até a estação. Toque nelas para destruir; se acertarem, o módulo para até ser consertado (toque nele para acelerar). Navegação e escudo reduzem o perigo.
- **Receita** = processamento (PFLOPS) × preço; o compilador quântico multiplica o processamento.

Segredos do nível 6: gato astronauta, pato espacial, satélite 67, OVNI, a Lua, três toques na antena, aurora na Terra e pegar carona num foguete.

### Nível 7 · Colônia em Marte
Base marciana com domos de vidro, estufas, geradores de oxigênio, painéis solares, reatores, minas de cristal e robôs mineradores. Foguetes pousam trazendo colonos, que andam de traje entre os domos.

- **Corrente de sobrevivência**: energia → oxigênio → colonos → receita. Sem energia, o oxigênio cai; sem oxigênio, o tanque esvazia e colonos voltam para a Terra.
- **Tempestades de areia** a cada 4 sóis: o solar rende 20% (painéis autolimpantes ajudam). Reatores nucleares não são afetados.
- **Redemoinhos de poeira** andam até os painéis e os sujam: toque neles para desfazer, e toque nos painéis para limpar.
- **Robôs mineradores** levam minério das minas até a base.

Segredos do nível 7: gato marciano, Rover 67, Fobos e Deimos, o marciano da cratera, batatas na estufa, caçar um redemoinho, a bandeira e o pato perto da cratera.

### Nível 8 · Esfera de Dyson
O Sol no centro, com até 8 anéis de coletores dourados girando em volta (os da frente passam na frente do Sol). Mercúrio manda cápsulas de material, o cérebro estelar brilha em roxo e a estação de controle leva o nome da empresa.

- **Coletores** custam dinheiro e 250 t de material, minerado em **Mercúrio**. Cada anel novo abre mais vagas.
- **Montadores autônomos** instalam coletores sozinhos, um por dia.
- **Cérebro estelar**: a energia só vira dinheiro se houver núcleos suficientes para processá-la.
- **Erupções solares**: o Sol avisa e começa uma contagem; toque no Sol para erguer os escudos, senão parte dos coletores queima. A previsão de erupções dá mais tempo e escudo automático.

Segredos do nível 8: gato de chapéu, pato em órbita, o pálido ponto azul, a sonda Ícaro, o cometa, a mancha solar 67, as IAs que sonham e o trânsito de Mercúrio.

### Nível 9 · Laboratório do Tempo
Um laboratório escuro com um **telão** na parede. O telão mostra, ao vivo e animada, a cena de verdade daquele nível (o quarto, a startup, a sede, o campus, a cidade, a estação, Marte e o Sol). A linha do tempo embaixo escolhe a era exibida.

- **Commits no passado**: cada era tem 6 commits com nome, como "Comprar a cadeira gamer" no Quarto ou "Ligar a usina de fusão" na Cidade. Ao enviar um commit, aquela mudança **aparece na cena da era** e o telão mostra "COMMIT APLICADO".
- **Janela da era**: tocar no telão, no card da era (aba Eras) ou duas vezes num nó da linha do tempo abre a era em tela grande, com a lista dos 6 commits (feitos, próximo e futuros), o botão de enviar e setas para trocar de era.
- Cada commit multiplica toda a receita (efeito borboleta). Eras antigas rendem mais (+48% no Quarto, +6% no Sol) e custam mais. Custam linhas e **cronitons** (dos reatores de táquions).
- **Paradoxos** saem do telão em direção à linha do tempo. Toque neles; os que caem sobem a **instabilidade**. Em 100%, um **colapso temporal** desfaz 2 commits. Estabilizadores destroem paradoxos sozinhos.
- **Meta**: 36 commits e $5.000 qui para voltar ao quarto e encontrar você mesmo.
- Técnica: `renderEra` desenha um nível antigo num canvas emprestando o contexto global (estado, câmera, camada estática, partículas) e devolvendo tudo depois; enquanto isso `inEra` bloqueia salvar, sons, avisos e crises. Bases e commits das eras em `ERA_BASE` e `ERA_COMMITS`.

Segredos do nível 9: gato de Schrödinger, relógio ao contrário, pato de todas as eras, loop temporal (toque várias vezes na cena de uma era), Robô 67, o primeiro bug, um dinossauro na era errada e a caneca de café.

### Nível 10 · O Multiverso (final)
Universos em bolhas sobre um fundo com o código-fonte real do jogo rolando. Cada versão de universo repete uma era da jornada: v1 é o Quarto, v2 a Startup... até v10, o Multiverso.

- **Fork** cria um universo v1. **Toque num universo e depois em outro da mesma versão** para juntá-los (estilo 2048): cada versão rende 3x a anterior.
- **Conflitos de merge** (20% das fusões): o universo para de render até ser resolvido; toque nele ou espere o resolvedor.
- Expandir o multiverso (9 → 25 espaços), forkador automático e merge automático (os dois podem ser pausados no card, assim como o montador autônomo do nível 8).
- **Final**: ao reescrever o nível 1, a tela vira um editor que mostra o próprio código do jogo, seguido dos créditos e da avaliação.
- **Nova jornada+**: recomeça do quarto com tudo rendendo 2x, inclusive os toques (acumula a cada jornada; guardado em `dq-ngp`). O selo do nível mostra o multiplicador, ex.: "Nível 1 · O Quarto · 2x".

Segredos do nível 10: gato de todos os universos, pato multiversal, ler o código, fusão em cadeia, você no cantinho, Robô 67, buraco negro e o quarto dentro do menor universo.

### Ajustes e feedback
- **Indicadores da cena** (bolinhas no topo) têm um "?": tocar (ou passar o mouse) mostra o que cada um significa (`CHIP_TIPS`, `decorateChips`, classe `.hastip`).
- O botão de som abre **Ajustes**: volume de 0 a 100%, silenciar e enviar feedback.
- **Feedback** (botão abaixo da loja) e **avaliação de 1 a 5 estrelas** no fim de cada fase vão para o Google Forms (campos Fase, Nota e Comentário).
- Hospedado num site comum, o envio é direto. Dentro do artifact do claude.ai a política de segurança bloqueia envios para outros sites, então o jogo mostra o texto pronto para copiar e o link do formulário.

## Estrutura do código (`index.html`)

- **Dados e fórmulas do nível 1**: `ITEMS1`, `perDay`, `lps`, `rent`...
- **Motor isométrico**: `P(x,y,z)` projeta o mundo na tela; `box`, `cyl`, `qX/qY/qZ`, `onX/onY` desenham sólidos e planos.
- **Personagens**: `drawStanding`, `drawSeatedAt`, `head`, `setLook` (aparência por pessoa), poses `walk/drink/read/stretch/phone/game/paddle`.
- **Nível 2**: `ITEMS2`, `perDay2`, `lps2`, `drawStatic2`, `drawables2` (móveis e pessoas ordenados por profundidade), `tap2`, `dayEnd2`, segredos.
- **Nível 3**: `ITEMS3`, `perDay3`, `lps3`, `acq3`, `churn3`, `cap3`, `drawStatic3`/`drawFloor` (andares), `render3`, `tap3`, câmera (`camY`, `camMax`, `focusFloor`).
- **Nível 5**: `ITEMS5`, `perDay5`, `supply5`/`demand5`/`batCap` (energia), `jam5` (trânsito), `hapTarget`, `drawStatic5`, `drawBlock`, `drawEnergy`, `render5`, `update5`, `tap5`.
- **Nível 6**: `ITEMS6`, `st.mods` (módulos por vaga), `st.dmg` (consertos), `pf6`, `perDay6`, `drawSpace`, `drawStatic6`, `render6`, `update6` (foguetes, destroços, torres), `tap6`.
- **Visual geral**: `drawBackdrop` (céu com nuvens, estrelas e lua conforme a hora) e sombras projetadas automáticas em `box`.
- **Nível 7**: `ITEMS7`, `supply7`/`demand7`/`ef7` (energia), `o2sup7`, tanque `st.T`, colonos `st.P`, tempestade `st.storm`, `drawStatic7`, `render7`, `update7`, `tap7`.
- **Feedback**: `openFeedback`, `mountRate` (estrelas no fim da fase), `VOL` (volume).
- **Despacho por nível**: `pick(n1, …, n7)` e o objeto `G` escolhem as funções do nível atual (`G.perDay`, `G.render`, `G.tap`...). Para criar um nível novo, defina os itens e as funções dele e acrescente um ramo em `pick` e em `G`.
- **Nível 4**: `ITEMS4`, `perDay4`, `mcap`, `acq4`, `churn4`, `repTarget`, crises (`CRISES`, `openCrisis`), `drawStatic4`, `drawables4`, `tap4`.
- **Tela de fim de fase**: `showEnd({...})`, reutilizada por todos os níveis.
- **Save**: `localStorage`, chave `devquarto3`.
- **Teste**: abra com `#dqtest` no fim do endereço para expor `window.__dq` (projeção e estado), usado nos testes automatizados.

## Simulações de economia (`sim/`)

Scripts Python usados para ajustar preços e duração dos níveis. Uma tick = 1 hora de jogo = 1 segundo real.

```bash
python3 sim/nivel1.py 2.5 5000000      # toques por segundo, meta em $
python3 sim/nivel2.py 2.5 15           # toques por segundo, nível de Estudar herdado
python3 sim/nivel3.py 2.5 20           # idem, para a sede
python3 sim/nivel4.py 2.5               # campus da Big Tech
python3 sim/nivel5.py 2.5               # cidade inteligente
python3 sim/nivel6.py 2.5               # estação orbital
python3 sim/nivel7.py 2.5               # colônia em Marte
python3 sim/nivel8.py 2.5               # esfera de Dyson
python3 sim/nivel9.py 2.5               # laboratório do tempo
python3 sim/nivel10.py 2.5              # o multiverso
```

O jogador simulado compra de forma gulosa; jogadores reais tendem a ser mais rápidos que ele.
