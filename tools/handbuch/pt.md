## 1 Introdução

O voyzSESSION PRO é um software de gravação e mistura (DAW) para produções de voz: voice-over e comentário off sobre imagem, dobragem, peças de rádio, podcasts e audiolivros.

Nas produções sobre imagem, carrega um vídeo, grava o texto em sincronia com ele {{e exporta a mistura final como ficheiro de áudio ou diretamente no vídeo ou no MXF.}{e exporta a mistura final como ficheiro de áudio ou diretamente no vídeo.}} As produções só de áudio, como podcast, audiolivro ou peça de rádio, dispensam o vídeo. Para elas existe o editor de guião, perfis de loudness para rádio, podcast e audiolivro, bem como {{formatos de exportação como MP2, MP3, FLAC e Opus.}{formatos de exportação como WAV, AAC e FLAC. Se começou um projeto no iPad, pode passá-lo para o voyzSESSION PRO no Mac ([secção 15.9](#k15-9)).}}

### 1.1 Modo Assist e modo Manual

|                   | Modo Assist                                                  | Modo Manual                                           |
|-------------------|--------------------------------------------------------------|-------------------------------------------------------|
| Pensado para      | Locutores, redatores e editores sem conhecimentos de som     | Técnicos de som e engenheiros de som                  |
| Quem mistura      | O automatismo (AUTO MIX)                                       | O próprio utilizador, com todas as funções de uma DAW profissional   |
| Utilização típica | Gravação e entrega rápida                                    | Edição e mistura fina                                 |
| Resultado         | Mistura conforme a norma de loudness escolhida, com um clique | {{Controlo total sobre faders, plug-ins e automação}{Controlo total sobre faders, módulos de som e automação}}     |

O que o AUTO MIX calcula no modo Assist é assumido pelo modo Manual como ponto de partida. Pode gravar em ambos os modos.

### 1.2 Requisitos do sistema

{{|                     | Recomendado                                            | Mínimo                                              |
|---------------------|--------------------------------------------------------|-----------------------------------------------------|
| Mac                 | Processador Apple (M1 ou mais recente)                 | Mac com Intel com AVX2 e FMA (funciona, não recomendado)     |
| Sistema operativo   | macOS 14 Sonoma ou mais recente                        | macOS 14 Sonoma                                     |
| Memória             | 32 GB em projetos com mais de 30 minutos e vídeo 4K    | 16 GB                                               |
| Espaço em disco     | SSD                                                    | 5 GB livres, mais espaço para o material do projeto |
| Áudio               | Interface de áudio com microfone e auscultadores       | Microfone integrado ou microfone USB                |

Em Macs com Intel e com menos de 16 GB de memória, a app mostra uma única vez, no primeiro arranque, uma indicação sobre o hardware. O controlador de áudio para a gravação remota precisa do macOS 13, a câmara virtual do macOS 12.3. Ambos os requisitos são cumpridos com o macOS 14. Nos Mac com Intel, a app precisa de um processador com AVX2 e FMA. Todos os Mac com Intel para os quais a Apple oferece o macOS 14 os têm; noutros processadores a app mostra um aviso e não arranca. A transcrição no editor de guião demora bastante mais nos Mac com Intel do que nos Mac com processador Apple.

}{|                   | Recomendado                                     | Mínimo                                   |
|-------------------|-------------------------------------------------|------------------------------------------|
| iPad              | iPad com processador M                          | qualquer iPad com iPadOS 26              |
| Sistema operativo | iPadOS 26 ou mais recente                       | iPadOS 26                                |
| Espaço            | 5 GB livres                                     | Espaço para o material do projeto, mais cerca de 720 MB para o modelo de voz |
| Áudio             | Interface de áudio com microfone e auscultadores | Microfone integrado ou microfone USB    |

O modelo de voz só é necessário para transcrever ([secção 5.2](#k5-2)). A app funciona em ecrã inteiro e na horizontal. Se o seu iPadOS permitir uma janela mais pequena, toda a interface é reduzida na mesma proporção.

}}{{### 1.3 Instalação

1.  Descarregue a versão atual (`voyzsession-<versão>.dmg`) de pegelwerk.com.
2.  Abra o DMG e arraste o voyzSESSION PRO para a pasta Aplicações. A câmara virtual só funciona se a app estiver nessa pasta.
3.  Inicie a app. O macOS pede acesso ao microfone. Permita-o, caso contrário não é possível gravar.
4.  Ao abrir o prompter pela primeira vez, o macOS pede autorização para o reconhecimento de fala. Permita também este acesso, para que o texto possa seguir a sua voz.

A app anuncia novas versões com a etiqueta ATUALIZAR na barra superior.

}{### 1.3 Instalação

1.  Descarregue o voyzSESSION PRO da App Store.
2.  Abra a app. O iPadOS pede acesso ao microfone. Permita-o, caso contrário não é possível gravar.
3.  Ao abrir o prompter pela primeira vez, o iPadOS pede autorização para o reconhecimento da fala. Permita também este acesso, para que o texto possa seguir a sua voz.

As novas versões chegam através da App Store.

}}{{### 1.4 Licença e período de avaliação

No primeiro arranque abre-se a janela «voyzSESSION PRO - Licença». Mostra dois caminhos lado a lado: à esquerda **Experimente grátis durante 7 dias**, à direita **Já tem uma licença?** para iniciar sessão. Por baixo está a caixa do contrato de licença. Volta a abri-la em qualquer momento com **Licença...** no menu da app ou com a etiqueta de licença na barra superior.

Marque primeiro **Aceito o contrato de licença**. Sem esta caixa não começa a avaliação nem o início de sessão; a app destaca então a linha da caixa. **Ler o contrato de licença** mostra o contrato na app; mais tarde encontra-o em **Contrato de licença...** no menu da app. Depois de aceitar, a caixa desaparece e a janela indica a versão do contrato aceite.

**Avaliação:** **Iniciar avaliação** desbloqueia todas as funções durante 7 dias, sem endereço de e-mail e uma vez por Mac. Um endereço para novidades é opcional e precisa da sua própria caixa. Uma etiqueta na barra superior mostra os dias restantes.

**Iniciar sessão** depois da compra, sem palavra-passe:

1.  Introduza o endereço de e-mail da sua compra e clique em **Enviar código**.
2.  Introduza o código de 6 dígitos do e-mail e clique em **Iniciar sessão**. Em alternativa, pode clicar na ligação do e-mail.

Se tiver uma chave de licença, no primeiro arranque clique em **Ou cole a chave de licença do e-mail de compra...** em **Já tem uma licença?** (a ligação do e-mail de compra abre o campo sozinha), cole-a em **Chave de licença** ou arraste o ficheiro `license.lic` para a janela e clique em **Ativar**.

O Mac verifica a licença automaticamente online e precisa para isso de uma ligação à Internet pelo menos uma vez a cada 90 dias. Numa subscrição, tem ainda de ficar online uma vez após cada renovação, ou seja, cerca de uma vez por mês na subscrição mensal; sem ligação, a app continua a funcionar mais três dias e depois só a exportação fica bloqueada. Gravar, editar e misturar não precisam de Internet. **Verificar online** inicia a verificação de imediato. **Terminar sessão neste Mac** liberta a licença para outro Mac. Para isso, o Mac precisa de uma ligação à Internet; se o servidor de licenças não estiver acessível, a sessão mantém-se iniciada. **Comprar licença** leva à loja; numa subscrição, o botão chama-se **Gerir subscrição**.

**Mac sem Internet:** com uma licença perpétua ou uma subscrição anual, pode ativar um Mac que nunca está ligado à Internet.

1.  Na janela da licença, clique em **Ativar sem Internet...** e depois em **Guardar pedido...**.
2.  Transfira o ficheiro para um computador com Internet, abra [pegelwerk.com/offline](https://pegelwerk.com/offline), escolha o ficheiro e confirme com o código que recebe por e-mail. Depois guarde o ficheiro de licença.
3.  No Mac sem Internet, abra o ficheiro de licença com **Abrir licença...** ou arraste-o para a janela da licença.

Com uma licença perpétua, o ficheiro de licença não expira. Com uma subscrição anual, é válido até ao fim do período pago; após cada renovação, obtenha um novo da mesma forma, a app avisa-o. **Libertar este Mac...** liberta a licença para outro Mac: sem Internet, a app guarda um ficheiro de libertação que envia na mesma página web. A subscrição mensal e o período de avaliação precisam de Internet.

Depois de terminado o período de avaliação, a app continua a abrir projetos, reproduzir e gravar; guardar e exportar ficam bloqueados até iniciar sessão ou ativar uma licença. O mesmo acontece se o Mac não tiver conseguido verificar a licença online a tempo. Se uma subscrição tiver expirado, só a exportação fica bloqueada; guardar continua a ser possível. A cópia de recuperação continua em todos os casos, pelo que o seu trabalho não se perde.

}{### 1.4 Subscrição e funções gratuitas

Pode gravar e editar sem subscrição e sem limite de tempo. Para a mistura e a sua exportação precisa de uma subscrição.

| Sem subscrição | Com subscrição |
|----------------|----------------|
| Gravar, também em várias faixas e com interface | **AUTO MIX** |
| Carregar vídeo, prompter | **MIXER** com todos os módulos de som, incluindo a redução de ruído |
| Reproduzir e ouvir | Exportar a mistura como ficheiro de áudio ou vídeo |
| Todas as funções de edição, incluindo o editor de guião com transcrição | Exportar stems e faixas processadas |
| Faixas editadas e regiões individuais como ficheiro, sem processamento do som | |
| Passar o projeto para o Mac | |

Os botões **AUTO MIX**, **MIXER** e **EXPORT** estão sempre visíveis. Sem subscrição, abre-se a página **Subscrição**; depois de subscrever, continua a ação em que tocou. Aí escolhe uma subscrição anual ou mensal. O pagamento é feito através da sua conta Apple. Se a App Store oferecer um período de avaliação, ele aparece indicado nessa página.

- **Exportar sem subscrição:** toque em **EXPORT** e depois em **Exportar as faixas editadas sem processamento**. Obtém um ficheiro WAV por faixa, com os seus cortes, os seus fades e a sua correção de clip gain.
- **Gerir a subscrição:** Definições \> **Subscrição...** mostra o estado da sua subscrição e leva à gestão. **Restaurar compras** ativa num novo iPad uma subscrição já existente.
- **Quando a subscrição termina,** todos os projetos se mantêm. Pode continuar a abri-los, a reproduzi-los e a editá-los, também os que têm uma mistura pronta.

}}## 2 A interface

A janela principal é composta por três áreas fixas: em cima, a barra superior; ao centro, a área de trabalho; em baixo, a barra de transporte com os botões de reprodução e gravação. A área de trabalho mostra sempre a timeline; por cima, mostra o vídeo, o prompter e o editor de guião conforme necessário. Entre a área de trabalho e a barra de transporte pode ser apresentada a barra de navegação.

{{}{### 2.9 Utilização com o dedo

| Gesto | Efeito |
|-------|--------|
| Toque | Selecionar, premir um botão, colocar o cursor de reprodução |
| Toque longo (cerca de meio segundo) | Abre o menu de contexto, por exemplo em regiões, cabeçalhos das faixas, marcadores, módulos de som e botões como **REC** e **PRE** |
| Duplo toque | Introduzir ou repor um valor, eliminar um marcador |
| Arrastar com um dedo | Deslocar uma região, criar um intervalo de tempo, mover um controlo |
| Deslocar com dois dedos | Percorrer a timeline |
| Afastar ou juntar dois dedos | Zoom: na horizontal o tempo, na vertical a altura das faixas |

Um botão bloqueado indica o motivo quando toca nele.

**Regiões na timeline:** arrastar desloca uma região, independentemente do ponto em que lhe pega. Ao tocar numa região, aparecem as suas pegas ([secção 6.1](#k6-1)).

**Com teclado, rato ou trackpad:** com um teclado ligado, aplicam-se os atalhos de teclado deste manual ([anexo A](#anhang-a)). Com um rato ou um trackpad, o botão direito corresponde ao toque longo.

}}### 2.1 Barra superior

Os elementos da esquerda para a direita:

| Elemento                   | Função                                                                                                                                         |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
{{| FICHEIRO                   | Novo projeto, Abrir, Recentes, Guardar, Guardar como, Modelos ([capítulo 15](#k15))                                                           |}{| Três traços                | Menu principal com Editar, Visualização, Definições e as informações sobre a app ([secção 2.5](#k2-5)) |
| FICHEIRO                   | Novo projeto, Abrir, Recentes, Guardar, Guardar como, Modelos, passar para o Mac ([capítulo 15](#k15)) |}}
| PROJETO...                 | Definições do projeto: frequência de amostragem, taxa de fotogramas, timecode inicial, perfil, estilo de mistura                              |
{{| Nome do projeto com seta }{| Símbolo de lista com seta }}  | As suas **sessões**: alternar entre vários projetos ([secção 15.4](#k15-4)) |
| VÍDEO, PROMPTER, GUIÃO     | Mostrar ou ocultar o vídeo, o prompter e o editor de guião por cima da timeline ([secção 2.2](#k2-2))                                               |
| MIXER                      | Colocar o mixer sobre a janela principal ([secção 2.2](#k2-2))                                                                                    |
| MEDIA                      | Mostrar e ocultar o painel multimédia                                                                                                          |
| ABRIR VÍDEO                | Abrir um vídeo. Com um vídeo carregado, aparece ao lado um x para o remover. A remoção pode ser desfeita.                                      |
| NÍVEL                      | Verificação de nível do microfone                                                                                                              |
| A/V...                     | Definições de áudio e vídeo (interface, entrada e saída)                                                                                       |

{{Abre o manual do utilizador através do menu da app: voyzSESSION PRO \> Manual (Cmd+Shift+/). Está incluído na app e funciona sem ligação à Internet.

Durante o período de avaliação, uma etiqueta com a inscrição AVALIAÇÃO mostra os dias restantes. Quando existe uma nova versão, aparece uma etiqueta ATUALIZAR que leva à página de download.

}{Abre este manual no menu principal com **Manual**. Está incluído na app e funciona sem ligação à Internet.

}}### 2.2 Vídeo, prompter e editor de guião

Por cima da timeline existem até três áreas. Cada uma é mostrada ou ocultada em separado: com **VÍDEO**, **PROMPTER** e **GUIÃO** na barra superior ou no menu Visualização (Cmd+1, Cmd+2, Cmd+3). Um botão azul indica que a área está visível. A timeline está sempre visível.

| Visível                               | Disposição                                                              |
|---------------------------------------|-------------------------------------------------------------------------|
| Nada                                  | Só a timeline, em toda a altura                                         |
| Uma área                              | Em toda a largura                                                       |
| Prompter ou editor de guião e vídeo     | Texto à esquerda, vídeo à direita                                       |
| Prompter e editor de guião              | Um por cima do outro, o prompter em cima. Com vídeo, ambos à esquerda   |

- Arraste o separador por cima da timeline para cima para ter mais timeline e para baixo para ter mais espaço por cima.
- Arraste o separador entre o texto e o vídeo para a direita para ter mais texto e para a esquerda para um vídeo maior. O vídeo nunca fica mais largo do que a imagem a essa altura; para uma imagem maior, dê-lhe mais altura.
- Um duplo clique num separador repõe a divisão automática.
- O projeto guarda quais as áreas visíveis e onde estão os separadores. Um projeto novo mostra o vídeo e o prompter.

**MIXER** coloca o mixer sobre a janela principal. Outro clique em **MIXER** ou um clique em **VÍDEO**, **PROMPTER** ou **GUIÃO** fecha-o.

### 2.3 Barra de transporte

{{- **À esquerda:** desfazer e refazer, um seletor basculante para o zoom do eixo do tempo e outro para a altura das faixas.
- **Ao centro:** }{A barra de transporte tem duas filas. A de cima serve para gravar e reproduzir, a de baixo para editar e exportar.

- **Em cima, à esquerda:** }}\|\<\< (para o início), recuar, **PLAY/STOP**, **REC**, **LOOP**, avançar, \>\>\| (para o fim). Um toque breve numa tecla de bobinagem salta 1 segundo; mantendo-a premida, bobina com velocidade crescente até 32 vezes a velocidade normal.
- {{**Contador de posição:**}{**Em cima, ao centro, o contador de posição:**}} mostra a posição atual, a vermelho durante a gravação, a verde durante a reprodução. Depois de um clique, pode introduzir um tempo. Com o botão direito, escolhe a apresentação em timecode, minutos:segundos ou amostras.
- {{**Grupo de gravação:**}{**Em cima, à direita, o grupo de gravação:**}} **V-PUNCH** (punch por reconhecimento de fala), **PRE** (pre-roll antes da gravação, 0 a 10 segundos) e **POST** (post-roll depois do punch-out).
{{- **À direita:** o comutador}{- **Em baixo, à esquerda:** desfazer e refazer, a grelha ([secção 6.5](#k6-5)), **SHUFFLE** ([secção 6.3](#k6-3)) e a velocidade de reprodução.
- **Em baixo, à direita:** o comutador}} **ASSIST \| MANUAL**, o botão do estilo de mistura (mostra o ativo, por exemplo **REPORTAGEM** ou **TRAILER**, [secção 7.1](#k7-1)), o botão **AUTO MIX** (só no modo Assist) e **EXPORT**.

{{Por baixo dos botões fica uma linha de mensagens em que a app indica}{Na fila de baixo, entre os botões, fica uma linha de mensagens em que a app indica}} o processo em curso, por exemplo «A gerar a mistura...». As mensagens de sucesso aparecem a verde. Se o **AUTO MIX** se acender a azul, a mistura guardada já não corresponde ao projeto e deve ser calculada de novo.

**Velocidade de reprodução:** o botão à direita de **SHUFFLE** mostra a velocidade de reprodução, **1x** de origem. Um clique abre os passos de **0.5x** a **3x**; os mesmos estão em Visualização \> **Velocidade de reprodução**. O tom mantém-se. Assim pode ouvir entrevistas longas mais depressa ou verificar uma passagem mais devagar. A velocidade afeta apenas a reprodução: a exportação, o bounce e a gravação correm sempre à velocidade normal. Durante uma gravação, com uma faixa armada, ao monitorizar uma entrada e {{quando o computador não acompanha}{quando o iPad não acompanha}} (então até parar, com um aviso), a reprodução corre a 1x; o botão fica então cinzento. A redução de ruído acompanha a velocidade escolhida. O contador, o cursor de reprodução e a imagem mostram o ponto que está a ouvir. A velocidade é guardada com o projeto.

### 2.4 Barra de navegação

A barra de navegação é mostrada e ocultada através de Visualização \> Barra de navegação. Mostra o projeto inteiro como forma de onda. Um clique salta para o ponto escolhido. Uma moldura assinala o excerto visível da timeline, {{que pode deslocar com o rato}{que pode deslocar com o dedo}}.

À esquerda, introduz o **START**, o **FIM** e a **DURAÇÃO** do intervalo. À direita ficam os botões para marcadores: **MK +** define um marcador, os botões **MK** com seta saltam para o marcador anterior ou seguinte, **MARKER** mostra todos os marcadores e capítulos para saltar até eles e define um capítulo no cursor de reprodução ([secção 12.5](#k12-5)). Um projeto pode conter até 999 marcadores.

{{### 2.5 Barra de menus}{### 2.5 Menu principal e menu Ficheiro

O menu principal (três traços em cima, à esquerda) contém os menus Editar, Visualização e Definições. O menu Ficheiro abre-se com **FICHEIRO**. Os atalhos de teclado funcionam com um teclado ligado.}}

| Menu            | Item                                                                                                                   | Atalho de teclado   |
|-----------------|------------------------------------------------------------------------------------------------------------------------|---------------------|
{{| voyzSESSION PRO | Acerca do pegelWERK voyzSESSION PRO..., Stream Deck: instalar plug-in..., Stream Deck: carregar layout                 |                     |
| voyzSESSION PRO | Manual                                                                                                                 | Cmd+Shift+/         |
| voyzSESSION PRO | Mostrar o registo no Finder                                                                  |                     |
| voyzSESSION PRO | Sair de pegelWERK voyzSESSION PRO                                                                                      | Cmd+Q               |
}{| Menu principal  | Manual                                                                                       | Cmd+Shift+/         |
| Menu principal  | Acerca do pegelWERK voyzSESSION PRO...                                                       |                     |
}}| Ficheiro | Novo projeto vazio | Cmd+N |
| Ficheiro | Novo projeto com faixa de voz, Novo a partir de modelo ([capítulo 15](#k15)) |  |
| Ficheiro | Abrir projeto... | Cmd+O |
| Ficheiro | Recentes |  |
| Ficheiro | Guardar | Cmd+S |
| Ficheiro | Guardar como... | Cmd+Shift+S |
| Ficheiro | Reverter para a versão guardada, Reverter para uma cópia de segurança ([capítulo 15](#k15)) |  |
| Ficheiro | Guardar atual como modelo... ([capítulo 15](#k15)) |  |
{{| Ficheiro        | Importar AAF... ([secção 3.5](#k3-5))                                                                                  |                     |
}{| Ficheiro | Passar para o Mac... ([secção 15.9](#k15-9)) |  |
}}| Ficheiro | Importar projeto Hindenburg... ([secção 3.5](#k3-5)) | |
| Ficheiro        | Reconform... ([secção 6.13](#k6-13))                                                                                   |                     |
| Ficheiro        | Fila de exportação... ([secção 12.9](#k12-9))                                                                          |                     |
| Editar          | Desfazer, Refazer                                                                                                        | Cmd+Z, Cmd+Shift+Z  |
| Editar          | Histórico de desfazer                                                                                                  |                     |
| Editar          | Cortar, Copiar, Colar                                                                                                  | Cmd+X, Cmd+C, Cmd+V |
| Editar          | Eliminar                                                                                                               | Delete ou Retrocesso |
| Editar          | Eliminar e deslocar, Inserir tempo                                                                                     |                     |
| Editar          | Selecionar tudo                                                                                                        | Cmd+A               |
| Editar          | Posicionar..., Bloquear posição, Definir o ponto de sincronização no cursor de reprodução                              |                     |
| Editar          | Ajustar à grelha (lig./desl.)                                                                                          |                     |
| Editar          | Cobrir com bip, Disfarçar voz, Cobrir palavras com bip... ([secção 6.14](#k6-14))            |                     |
| Visualização    | Vídeo, Prompter, Editor de guião (lig./desl.) ([secção 2.2](#k2-2))                                                    | Cmd+1, Cmd+2, Cmd+3 |
| Visualização    | Barra de navegação (lig./desl.) ([secção 2.4](#k2-4))                                                                  |                     |
| Visualização    | Curva de loudness (lig./desl.) ([secção 12.12](#k12-12))                                                               |                     |
{{}{| Visualização    | Capítulos ([secção 12.5](#k12-5))                                                            | Cmd+Shift+K         |
}}| Visualização    | Zoom: Aproximar, Afastar                                                                                               | Cmd+=, Cmd+Menos        |
| Visualização    | Zoom: Zoom à seleção, Ajustar o projeto inteiro                                                                        | Z, 0                |
| Visualização | Velocidade de reprodução: 0.5x a 3x ([secção 2.3](#k2-3)) | |
| Definições      | Geral...                                                                                                               | Cmd+,               |
| Definições      | Áudio/vídeo...                                                                                                         |                     |
| Definições      | Comandos de teclado... ([secção 15.5](#k15-5))                                                                         | Alt+K               |
| Definições      | Crossfade na sobreposição (lig./desl.)                                                                                 |                     |
{{| Janela          | Janela da cabine                                                                                                       | Cmd+Shift+B         |
| Janela          | Capítulos                                                                                                              | Cmd+Shift+K         |
| Janela          | Janela de vídeo                                                                                                        | Cmd+9               |
| Janela          | Vídeo em: Automático, um ecrã externo, Como janela, Mostrar timecode ([secção 13.4](#k13-4)), Hardware de vídeo ([secção 13.5](#k13-5))                           |                     |
}{| Definições      | Subscrição... ([secção 1.4](#k1-4))                                                          |                     |
}}
O menu Editar é descrito na [secção 6.4](#k6-4).

Novo projeto, Abrir, Guardar, Reverter para a versão guardada, cópias de segurança e Modelos {{estão no botão **FICHEIRO** da barra superior e no menu Ficheiro.}{estão no menu **FICHEIRO** da barra superior.}}

## 3 Primeiros passos

Este capítulo conduz do projeto vazio até à primeira gravação.

### 3.1 Criar e guardar um projeto

1.  Escolha **FICHEIRO** \> **Novo projeto vazio** (Cmd+N). Para uma simples gravação de voz existe **Novo projeto com faixa de voz**, para um podcast **Novo a partir de modelo** \> **Podcast (4 faixas, -16 LUFS)**. Cmd+O abre um projeto existente.
2.  Guarde o projeto de imediato com **FICHEIRO** \> **Guardar...** (Cmd+S){{, de preferência num SSD com espaço suficiente.}{. Dê-lhe um nome. No iPad, os projetos ficam sempre na pasta `Projects` da app; na app Ficheiros encontra-a em **No meu iPad** \> **voyzSESSION**.}}

A app grava as gravações diretamente na pasta do projeto. Num projeto ainda não guardado, ao premir **REC** pela primeira vez aparece a mensagem «A gravação precisa de uma pasta de projeto».

Se trabalha frequentemente com a mesma distribuição de faixas, crie os projetos novos através de **FICHEIRO** \> **Novo a partir de modelo** ([capítulo 15](#k15)).

### 3.2 Configurar o dispositivo de áudio

1.  Clique em **A/V...** na barra superior.
2.  {{Em **SAÍDA**, escolha a saída dos auscultadores ou a sua interface e, em **ENTRADA**, o seu microfone.}{É o iPadOS que determina o dispositivo: se ligar uma interface ou um microfone USB, a app passa a usá-lo automaticamente. Numa interface com várias entradas, escolha a entrada no cabeçalho da faixa ([secção 4.1](#k4-1)).}}
3.  Se se ouve diretamente através da interface (Direct Monitor no aparelho), deixe **Monitorização direta por hardware (silencia o monitor de software)** ligado. Sem essa possibilidade, desligue a opção. {{Nesse caso ouve-se através do software.}{Nesse caso ouve-se através da app. Para isso precisa de auscultadores, de preferência com fio, porque o Bluetooth atrasa o som. No altifalante do iPad haveria um apito (feedback), por isso a app mantém aí o microfone mudo.}}

Grave sempre com auscultadores. Na reprodução por altifalantes, o som do vídeo entra no microfone.

### 3.3 Ajustar o nível do microfone (Verificação de nível)

Abre a Verificação de nível através de **NÍVEL** na barra superior. Na predefinição, não aparece automaticamente no arranque.

{{1.  Escolha o microfone em cima.}{1.  Verifique a entrada em cima.}}
2.  Diga algumas frases ao volume a que vai gravar mais tarde.
3.  Ajuste o pré-amplificador (gain) na interface de modo que a indicação mostre «Nível ideal».

| Indicação         | Nível de pico      | Medida                                                         |
|-------------------|--------------------|----------------------------------------------------------------|
| Sem sinal         | abaixo de -50 dBFS | Verificar o cabo, a seleção do microfone e a alimentação phantom |
| Demasiado baixo   | abaixo de -18 dBFS | Aumentar o gain na interface                                   |
| Nível ideal       | -18 a -3 dBFS      | Manter a definição                                             |
| Demasiado alto    | acima de -3 dBFS   | Reduzir o gain, caso contrário a gravação distorce             |

Na mesma janela escolhe o perfil de loudness, ou seja, a norma para a qual entrega, por exemplo EBU/ARD-ZDF ou Podcast. A opção «Não mostrar na próxima abertura» vem assinalada de fábrica. Se quiser que a Verificação de nível apareça em cada arranque, desmarque a opção ou ative-a em Definições \> Geral.

### 3.4 Carregar um vídeo

{{1.  Clique em **ABRIR VÍDEO** ou arraste o ficheiro para a janela.
2.  São suportados MP4, MOV, M4V e MXF. WebM não é suportado.
3.  No caso de MXF, a app cria primeiro uma cópia de reprodução (proxy). Uma barra de progresso mostra o processo. Da próxima vez que o abrir, a cópia é reutilizada.
}{1.  Toque em **ABRIR VÍDEO** e escolha o ficheiro, por exemplo na iCloud Drive ou numa pen USB.
2.  São suportados MP4, MOV e M4V. Só a versão para Mac abre MXF.
3.  A app copia o vídeo para a sua própria pasta. Com ficheiros grandes, isso demora um momento. A cópia está na app Ficheiros, na pasta `Videos` da app; se já não precisar dela, elimine-a aí.
}}
{{Se o vídeo tiver mais de duas faixas de áudio, o que acontece com frequência em MXF, aparece}{Se o vídeo tiver mais de duas faixas de áudio, aparece}} a janela «Que faixas de áudio pretende?»:

- Assinale cada faixa necessária. Na predefinição não está selecionada nenhuma faixa.
- Com o parêntese ao lado de um par (1+2, 3+4, etc.), cria duas faixas mono como uma faixa estéreo.
- **Escolha a função de cada linha:** Pré-mistura IT, Voz, Som direto, Música, Ambiente, Estádio ou Efeitos. A função controla mais tarde o AUTO MIX ([capítulo 7](#k7)).
- **Importar** aplica a seleção. Se, em vez disso, fechar a janela, toda a importação é cancelada.

Os vídeos com uma ou duas faixas de áudio são importados sem pergunta, com a definição «Sem função».

**Com um modelo:** se o projeto contiver faixas de reprodução vazias de um modelo ([secção 15.4](#k15-4)), o som do vídeo vai para essas faixas. A janela aparece então pré-preenchida, com as marcas e as funções como no modelo. Uma indicação diz quantas faixas vão para as faixas já existentes do modelo. Confirma com **Importar**, para ver um número de faixas diferente no material novo antes de ter efeito. Nos vídeos com uma ou duas faixas de áudio, a app faz a atribuição sem pergunta. Só há pré-preenchimento quando o número da faixa e o formato (mono ou estéreo) correspondem ao modelo; caso contrário, são criadas faixas novas, como até aqui.

{{Uma sequência da edição de vídeo é importada através de um ficheiro AAF ([secção 3.5](#k3-5)).

}{}}{{### 3.5 Importar uma sequência da edição (AAF)

Com Ficheiro \> **Importar AAF...** traz as faixas de áudio de uma sequência da edição de vídeo para o projeto aberto, por exemplo do Avid Media Composer, do Adobe Premiere Pro ou do DaVinci Resolve. As faixas são acrescentadas, e cada clip fica na sua posição de timecode.

1.  Escolher Ficheiro \> **Importar AAF...** e abrir o ficheiro AAF.
2.  Na janela «Importar AAF», decidir se **Adotar os níveis de clip da montagem** se aplica. Na predefinição, a opção está desligada: o volume dos clips e os keyframes de nível da edição são ignorados, e o AUTO MIX trabalha com o material em bruto. Ligada, estes valores atuam além do ajuste de nível do AUTO MIX, como linha de clip gain no take.
3.  Clicar em **Importar**. A app lê a sequência e descodifica os ficheiros multimédia. Uma barra de progresso mostra o processo.
4.  Se os ficheiros multimédia não estiverem no caminho indicado no AAF, aparece «Ficheiros multimédia não encontrados». Com **Escolher pasta...**, a app procura-os numa pasta e nas suas subpastas; com **Importar sem eles**, os clips afetados ficam de fora.
5.  Verificar as funções (ver abaixo) e confirmar.

Os ficheiros multimédia podem estar incorporados no AAF ou ligados como ficheiros próprios, também como MXF OP-Atom do Avid. São importados os clips, os nomes dos clips, os fades, o pan das faixas e a automação de pan. Os pares mono que formam uma faixa estéreo na edição são combinados em faixas estéreo. Num projeto vazio, a app adota o timecode inicial da sequência. Se o projeto já contiver material, os clips são colocados segundo o timecode do projeto.

**Funções:** para que o AUTO MIX trate as faixas corretamente, cada faixa recebe uma função ([secção 7.1](#k7-1)).

- **A partir dos nomes das faixas:** se uma faixa mono se chamar, por exemplo, «Voice», «Voiceover», «Narrator», «Sprecher» ou «Kommentar», passa a ser uma faixa de voz. Nomes como «Music», «Musik», «Atmo» ou «FX» dão a função correspondente.
- **A partir do conteúdo:** para as faixas sem função no nome, a app ouve o som e propõe uma função na janela «Funções a partir do conteúdo»: Som direto, Música, Efeitos ou Ambiente. A fala é sempre proposta como Som direto, porque a faixa de voz para o texto off normalmente só é criada depois, na gravação. Verifique as propostas e altere-as se necessário. **Sem funções do conteúdo** importa estas faixas sem função.
- **Clips sem fala em faixas de fala:** se numa faixa de som direto ou de voz houver um clip sem fala, por exemplo um ruído ou som de sala, o AUTO MIX ajustaria o seu nível como se fosse fala. A app lista esses clips. Os clips assinalados vão para uma faixa própria com a função adequada. **Deixar os clips nas suas faixas** importa tudo sem alterações.

Depois da importação, um relatório resume o que foi importado e o que não foi. Não são importados, entre outros, os efeitos de clip e de faixa, as alterações de velocidade (os clips correm à velocidade original), o pan em clips individuais e as formas especiais de fade, que são substituídas pela forma padrão. Em clips com mais de dois canais, são importados os canais 1 e 2. A importação não é possível durante uma gravação nem enquanto o projeto é guardado.

}{### 3.5 Importar um projeto Hindenburg

}}{{**Importar um projeto Hindenburg:** }{}}Ficheiro \> **Importar projeto Hindenburg...** {{adiciona da mesma forma um projeto}{adiciona um projeto}} Hindenburg (ficheiro `.nhsx`) ao projeto aberto.{{ Também pode arrastar o ficheiro para a janela.}{}}

- São importadas as faixas, as regiões com posição, duração e nome, os fades, as regiões e faixas silenciadas, o pan, os grupos de regiões, o texto existente com os oradores e o Bin.
- **Adotar os níveis das regiões e o volume das faixas** {{está desligado por predefinição, como no AAF.}{está desligado por predefinição.}} Quando ligado, são importados os níveis das regiões, as curvas de nível e o volume das faixas.
- Num projeto vazio são também importados os capítulos, os marcadores e os dados do episódio. Se o projeto já contiver material, os capítulos passam a marcadores.
- As faixas Speak, Interview, Ambience e Music recebem a função a partir do nome.
- Os efeitos e o solo não são importados. O relatório após a importação indica-os.
- Os ficheiros de áudio do projeto têm de estar acessíveis. Caso contrário, a aplicação pede a pasta.

### 3.6 Primeira gravação

1.  No cabeçalho da faixa de voz, clique em **R** para armar a faixa. O botão acende-se a vermelho.
2.  Prima **REC**{{ ou a tecla R}{}}. Depois do pre-roll (**PRE**, predefinição de 4 segundos), a gravação começa.
{{3.  Pare a gravação e a reprodução com a barra de espaço. **STOP REC** ou a tecla R termina só a gravação e a reprodução continua.
4.  Com a barra de espaços reproduz a gravação.}{3.  Pare a gravação e a reprodução com **PLAY/STOP**. **STOP REC** termina só a gravação e a reprodução continua.
4.  Com **PLAY/STOP** reproduz a gravação.

A gravação continua se mudar para outra app ou bloquear o iPad. Enquanto a app grava ou reproduz, o ecrã não se desliga sozinho. Uma chamada termina a gravação; o que foi gravado até aí mantém-se.}}

O [capítulo 4](#k4) descreve a gravação em pormenor, o [capítulo 7](#k7) a mistura automática e o [capítulo 12](#k12) a exportação.

## 4 Gravar

Grava-se em todas as faixas que estejam armadas. Podem estar várias faixas armadas ao mesmo tempo, e cada uma delas é audível, tal como noutras DAWs.

### 4.1 Cabeçalho da faixa

| Botão   | Nome                                 | Função                                                                                                                                         |
|---------|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| R       | Armar                                | O REC grava nesta faixa.{{ Alt+clique atua em todas as faixas.}{}}                                                                                   |
| I       | Monitorizar a entrada (INPUT ONLY)   | Ligado: a entrada é sempre audível, também durante a reprodução e sem R. Desligado (Auto Input): com a faixa armada, a entrada só é audível com o transporte parado e durante a gravação. Só se grava com R. |
| M       | Mute                                 | Silenciar a faixa                                                                                                                              |
| S       | Solo                                 | Ouvir só esta faixa                                                                                                                            |
| AC      | AutoCut                              | Corta automaticamente a próxima gravação nas pausas                                                                                            |
| MM      | Mic Mix | Mistura automática de vários microfones: a faixa que está a falar mantém-se, as outras são atenuadas. Cada clique avança um nível (MM1 a MM3, depois desligado) |
| IMPORT  | Importar                             | Trazer um ficheiro de áudio para esta faixa                                                                                                    |
| Entrada | Seleção de entrada                   | Entrada da interface que vai para a faixa                                                                                                      |

{{O botão I aparece quando a monitorização por hardware está desligada e, em faixas com a entrada voyzSESSION Return, aparece sempre.}{O botão I aparece quando a monitorização por hardware está desligada ([secção 15.2](#k15-2)).}} Também pode ligar e desligar **R** e **I** durante a reprodução; o som continua sem interrupção.

O botão MM aparece em faixas de voz e de som direto. Todas as faixas com MM formam um único grupo, voz e som direto juntos. Atua a partir de duas faixas, igual na monitorização e na exportação. MM2 e MM3 dão a uma faixa prioridade sobre as faixas com MM1. Numa faixa estéreo contam os dois canais.{{ O cue para o locutor recebe as faixas sem esta atenuação.}{}} Se não for possível ligar o MM, o sidechain da faixa dependeria do seu próprio grupo ([secção 8.6](#k8-6)); a app indica-o.

Novas faixas criam-se com **+ Faixas**, por cima dos cabeçalhos das faixas. Na janela **Novas faixas**, escolha **Número** (1 a 16), **Formato** (mono ou estéreo), **Função** e **Saída** e clique em **Criar**. As faixas de voz são sempre mono. Por predefinição, a saída está em **Grupo da função**: as faixas de voz vão para o grupo VOICE, as faixas com qualquer outra função vão para o grupo IT. Se esse grupo não existir, a nova faixa vai para o master. Só no modo Manual é possível escolher aqui outra saída ([secção 8.4](#k8-4)). Cada nova faixa recebe a próxima entrada livre da interface. Um projeto tem no máximo 32 faixas.

Clicando com o botão direito no cabeçalho da faixa ou através da roda dentada, acede a outros comandos:

- **Alterar nome ...**, **Saída** ([secção 8.4](#k8-4)), **Mover para cima**, **Mover para baixo**
- **Voz de referência** (só faixas de voz), combinar ou dividir estéreo, **Visualização**
- **Função:** altera a função da faixa, também a de uma faixa de voz. Se uma faixa de voz receber outra função, passa a ser uma faixa de reprodução. Isso não é possível com a faixa de áudio de um vídeo. Só uma faixa mono pode passar a faixa de voz.
- **Duplicar faixa**, **Desativar** ou **Ativar**, **Ocultar faixa**, **Mostrar todas as faixas**, **Altura da faixa** ([secção 6.9](#k6-9))
- **Renderizar no lugar...** (só no modo Manual, [secção 12.11](#k12-11))
- **Eliminar faixa**

As faixas também podem ser deslocadas arrastando o cabeçalho. {{Com Cmd+clique ou Shift+clique seleciona várias faixas.}{Para selecionar várias faixas precisa de um teclado ligado: mantenha Cmd ou Shift premido e toque nos cabeçalhos das faixas.}} A última faixa de voz não pode ser eliminada. A cor de uma faixa altera-se no mixer com um duplo clique no nome da faixa.

### 4.2 Pre-roll, contagem e post-roll

- **PRE** (pre-roll) determina durante quanto tempo o vídeo corre antes do ponto de gravação. É possível definir de 0 a 10 segundos; a predefinição é de 4 segundos. Com um duplo clique no número, introduz um valor.
- **POST** (post-roll) determina durante quanto tempo a reprodução continua depois do fim de uma gravação num intervalo.
- Durante o pre-roll, o botão faz a contagem decrescente (por exemplo «**PRE** 3.2s») e depois mostra **STOP REC**. Premir durante o pre-roll cancela. Durante a gravação termina só a gravação e a reprodução continua: assim é possível entrar e sair várias vezes numa só passagem. {{A barra de espaço para ambas.}{**PLAY/STOP** termina ambas.}}
- **REC durante a reprodução** grava de imediato no cursor de reprodução, sem salto e sem pre-roll (punch-in em andamento). O pre-roll só se aplica ao arrancar com o transporte parado.
- Se gravar sobre um take existente, a nova gravação substitui a parte sobreposta. O que fica antes e depois mantém-se. Um take que a nova gravação cubra por completo não é descartado. Vai para a lista de takes ([secção 4.6](#k4-6)).

**Contagem e streamer:** com um clique com o botão direito em **PRE** escolhe-se como a entrada é anunciada.

| Item                    | Efeito                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Um clique por segundo   | Um clique em cada segundo do pre-roll (predefinição)                                                                                                        |
| Três bips (ADR)         | Bips de 1 kHz a 3, 2 e 1 segundo antes da entrada; o quarto tom fica em silêncio. Com um pre-roll mais curto, só soam os tons restantes.                   |
| Sem contagem            | Nenhum som no pre-roll                                                                                                                                      |
| Streamer na imagem      | Uma barra branca percorre a imagem da esquerda para a direita durante o pre-roll e chega à margem direita exatamente na entrada                             |

{{A contagem também se ouve no cue, ou seja, na cabine e na estação remota da gravação remota. O streamer aparece na janela da cabine e na janela de vídeo, por cima da imagem. Na janela principal corre na faixa de timecode por baixo do vídeo.}{O streamer corre na faixa de timecode por baixo do vídeo.}} A escolha aplica-se a todos os projetos, tal como a duração do pre-roll.

### 4.3 Intervalo, loop e punch

Na parte superior da régua há uma faixa para um intervalo. Este intervalo serve tanto para o loop como para a gravação no intervalo.

- **Criar um intervalo:** arrastar na faixa vazia. Arrastar uma extremidade altera a duração, arrastar no meio desloca o intervalo, um duplo clique elimina-o. O início, o fim e a duração também podem ser introduzidos na barra de navegação.
- {{**LOOP** ou a tecla L repete}{**LOOP** repete}} o intervalo. Se não houver nenhum intervalo definido, a app usa o excerto visível.
- **Gravar só no intervalo (punch):** um clique com o botão direito em **REC** alterna entre «Gravar até STOP» e «Gravar no intervalo». No segundo caso, o intervalo é apresentado a cor de laranja, e a gravação começa e termina exatamente nas suas extremidades. Se premir REC durante a reprodução antes do intervalo, a gravação espera pelo seu início. Até lá, o botão mostra o tempo de espera (por exemplo «**PUNCH** 2.5s»). Dentro do intervalo, a gravação começa de imediato. Se o cursor de reprodução estiver depois do intervalo ou pouco antes do seu fim, a reprodução para e a gravação arranca como a partir do transporte parado, com pre-roll.

### 4.4 Voice Punch

Com **V-PUNCH** define por voz o ponto de entrada depois de um erro de leitura:

1.  Prima **V-PUNCH**.
2.  Diga as últimas palavras corretas antes do erro.
3.  A app procura esse ponto, coloca a entrada na pausa a seguir, reproduz o pre-roll e inicia a gravação. A partir daí, volte a ler.

{{Com Shift+clique em **V-PUNCH**, diz também as primeiras palavras depois do erro.}{Se mantiver **V-PUNCH** premido, pode escolher no menu **Substituir apenas o erro (diga depois como continua)**. Diga então também as primeiras palavras depois do erro.}} Assim, só a parte errada é substituída e o original continua a seguir.

Requisitos: o projeto está guardado, o prompter está visível, o transporte está parado, uma faixa de voz está armada, o {{reconhecimento de fala do macOS}{reconhecimento da fala do iPadOS}} está autorizado e o take já está transcrito.

### 4.5 Marcadores

| Operação                         | Função                                         |
|----------------------------------|------------------------------------------------|
{{| Alt+M ou MK +                 }{| MK + (teclado: Alt+M)         }}   | Definir marcador no cursor de reprodução       |
{{| 1 a 9 }{| Teclado: 1 a 9 }}                           | Definir marcador na posição 1 a 9                |
{{| Shift+1 a 9 }{| Teclado: Shift+1 a 9 }}                     | Saltar para o marcador 1 a 9                   |
{{| Alt+vírgula, Alt+ponto }{| MK com seta (teclado: Alt+vírgula, Alt+ponto) }}          | Para o marcador anterior ou seguinte           |
| Arrastar a bandeirinha           | Deslocar o marcador                            |
| Clique na legenda                | Dar nome ao marcador                           |
| Duplo clique na bandeirinha      | Eliminar o marcador (pode ser desfeito)         |

**Marcadores de um ficheiro:** se um ficheiro WAV importado contiver marcadores, por exemplo de um gravador de campo, a aplicação coloca-os no sítio certo e indica quantos são. Desfazer remove primeiro apenas os marcadores, a importação mantém-se.

**Marcas de tempo para a automação de rádio:** um clique direito na bandeira abre um menu. Em **Marca de tempo para a automação de rádio (cart)** escolhe o que acontece nesse ponto, por exemplo «Fim da intro, início da voz» ou «Iniciar o elemento seguinte». O marcador passa a ter o identificador como nome, por exemplo `INTe`. **Sem marca de tempo** retira-a. A [secção 12.8](#k12-8) explica como as marcas de tempo chegam ao ficheiro.

### 4.6 Takes por área de gravação (lista de takes)

Se gravar o mesmo trecho várias vezes, nenhuma passagem se perde. Um take que uma nova gravação cubra por completo vai para a lista de takes. Os takes cobertos parcialmente continuam a ser cortados como antes. Na timeline soa sempre apenas o último take escolhido.

Com um clique com o botão direito no take abre-se o submenu **Takes**. A seguir ao nome aparece o número de takes, por exemplo «Takes (3)».

- No topo, com um visto, está o take que soa neste momento. Por baixo seguem os restantes takes desta área de gravação.
- Um clique noutro take troca-o pelo que está a soar. O take escolhido vai para a sua posição de gravação e o anterior passa para a lista. Troca-se sempre um take inteiro.
- **Classificação** atribui ao take que soa 1 a 5 pontos ou **Sem classificação**. Os pontos aparecem na lista como estrelas a seguir ao nome.
- **Eliminar os outros takes** remove da lista os restantes takes desta área de gravação. Os respetivos ficheiros passam a contar como não utilizados (painel multimédia, grupo SEM USO).

Cada uma destas ações pode ser desfeita. A lista de takes é guardada com o projeto. Inserir tempo e Eliminar e deslocar levam consigo os takes da lista. Duplicar faixa copia apenas o take que soa. Enquanto uma faixa tiver uma lista de takes, não pode ser combinada numa faixa estéreo nem dividida. Para isso, elimine primeiro os outros takes.

Se um take mais curto tiver sido trocado por um mais longo, pode ficar uma lacuna atrás dele, porque o take mais longo já tinha cortado ali a gravação anterior.

{{## 5 Prompter, editor de guião e janela da cabine}{## 5 Prompter e editor de guião}}

O prompter mostra o texto a ler durante a gravação e segue a voz. O editor de guião mostra o que foi dito como texto. Aí pode cortar áudio marcando palavras e eliminando-as.

### 5.1 Prompter

Com **CARREGAR GUIÃO** abre um ficheiro de texto no formato .txt, .rtf ou .pdf (PDF só com camada de texto). {{Também pode arrastar o ficheiro para a janela ou colar o texto com Cmd+V.}{Em alternativa, toque em **EDIT** e cole o texto.}}

Enquanto fala, {{o reconhecimento de fala do macOS acompanha}{o reconhecimento da fala do iPadOS acompanha}} e faz avançar a linha atual. {{Se fizer scroll com a roda do rato, o acompanhamento}{Se deslocar o texto com dois dedos, o acompanhamento}} é suspenso durante 8 segundos. Se o prompter não conseguir seguir a voz, por exemplo porque falta a função de ditado, mostra uma indicação. Se o ditado estiver {{desligado no macOS, o macOS envia}{desligado no iPadOS, o iPadOS envia}} o áudio do microfone para os servidores da Apple para o reconhecimento, e o prompter segue com atraso. Se estiver ligado, {{o próprio Mac reconhece a fala}{o próprio iPad reconhece a fala}}.

| Operação                              | Função                                                                                                         |
|---------------------------------------|----------------------------------------------------------------------------------------------------------------|
| LANG                                  | Idioma do reconhecimento de fala, independente do idioma da app                                               |
| EDIT / PRONTO                           | Editar o texto diretamente. Entretanto, o reconhecimento de fala fica em pausa.                               |
| A- / A+, Cmd+Menos / Cmd+Mais / Cmd+0 | Tamanho da letra                                                                                               |
| Teclas de seta                        | Uma palavra para a frente ou para trás                                                                         |
| Page Up, Page Down                    | 20 palavras para a frente ou para trás                                                                         |
| Home                                  | Para o início do texto                                                                                         |
| Clique numa palavra                   | A palavra passa a ser a linha atual. Se o texto estiver associado a uma gravação, a timeline também salta.     |
| DO TAKE                               | Cria um texto de prompter a partir da transcrição de uma gravação                                              |

### 5.2 Editor de guião

O editor de guião mostra a transcrição de todas as faixas de voz e de som direto, cada faixa na sua cor. {{A transcrição é feita no próprio Mac.}{A transcrição é feita no próprio iPad; as suas gravações não são enviadas para lado nenhum.}} Começa assim que o editor de guião está visível e passa então a abranger também cada nova gravação. Enquanto está oculto, a app só transcreve quando uma função precisa do texto (Voice Punch, **DO TAKE** no prompter) ou quando «Transcrever gravações automaticamente» está ligado em Definições \> Geral. Se um projeto importado já contiver uma transcrição ([secção 3.5](#k3-5)), o editor de guião abre-se sozinho.

{{}{**Carregar o modelo de voz:** para transcrever, a app precisa de um modelo de voz. Da primeira vez pergunta «Carregar o modelo de voz?». **Carregar** transfere cerca de 720 MB da Internet, uma única vez e de preferência por Wi-Fi. Entretanto pode continuar a trabalhar, e a transferência prossegue mesmo que mude de app. Depois disso, a transcrição funciona sem Internet.

}}**Entrevistas importadas:** um ficheiro de áudio importado tem inicialmente «Sem função», a não ser que o nome contenha uma abreviatura como «OT» ou «DX». Sem função, não é transcrito. Escolha **Som direto** no botão de função do cabeçalho da faixa e a faixa é transcrita ([secção 7.1](#k7-1)). As faixas com outras funções, como música, efeitos ou ambiente, não são transcritas.

- **Transcrever** aparece enquanto ainda não existe texto. Se o texto faltar apenas em alguns takes, o botão chama-se **Transcrever em falta**.
- Um clique numa palavra coloca o cursor de reprodução na pausa anterior.
- **Cortar áudio:** {{marcar palavras arrastando e premir Delete.}{marcar palavras arrastando, manter o dedo sobre a marcação e escolher **Eliminar**.}} A app corta o áudio, coloca os cortes nas pausas mais próximas e fecha o espaço. O processo pode ser desfeito num só passo. Só são cortadas as faixas de voz (Voz, Som direto), também em **Remover hesitações**. A música, o ambiente e os efeitos continuam sem corte; a sua automação com os ducks do AUTO MIX, as curvas de grupo e AUX, os marcadores e os capítulos acompanham a fala. Num projeto com vídeo o espaço mantém-se, para que o som fique com a imagem.
- **Mover frases:** {{marcar palavras e premir Cmd+X (Cmd+C só copia). Depois clicar na palavra antes da qual devem ficar e premir Cmd+V.}{marcar palavras, manter o dedo sobre elas e escolher **Cortar** (**Copiar** deixa-as no lugar). Depois manter o dedo sobre a palavra antes da qual devem ficar e escolher **Colar**.}} Texto e som deslocam-se juntos, as faixas de voz abrem espaço nesse ponto e a música e o ambiente continuam sem corte. Com a frase deslocam-se também a atenuação da música, a automação e os marcadores e capítulos que estejam nesse ponto. Num projeto com vídeo não é possível colar no texto; cole na timeline.
- **Corrigir uma palavra:** duplo clique na palavra, alterar o texto, premir Return. Só o texto muda, não o áudio.
- **Detetar oradores:** se numa faixa se ouvirem várias pessoas, clique em **Oradores** e escolha **Detetar oradores** e depois o número, de 2 a 6, ou **Número desconhecido**. Se houver várias faixas com texto, escolha primeiro a faixa. {{A deteção é feita no próprio Mac.}{A deteção é feita no próprio iPad.}} Depois, o texto indica quem fala, por exemplo «Orador 1». Se duas vozes forem parecidas, indique o número exato.
- **Alterar um nome:** clicar no nome, escrever o novo nome, premir Return. O nome muda em todo o projeto. Dois oradores com o mesmo nome contam como uma só pessoa.
- **Atribuir orador:** marcar palavras, clicar com o botão direito e escolher **Atribuir orador** e depois um nome ou **Novo orador**. Assim corrige os trechos em que a deteção se enganou.
- **Colocar cada orador na sua própria faixa** (botão **Oradores**) divide a faixa por pessoas. As novas faixas têm o nome dos oradores e herdam as definições da faixa original. As posições na timeline não mudam. **Remover os nomes dos oradores** retira os nomes dessa faixa.
- Quando o editor de guião é estreito, o botão **Oradores** está oculto. Nesse caso, abra o menu clicando com o botão direito no texto.
- **Remover hesitações** procura palavras de hesitação como «hã», **Pesquisa de texto** encontra pontos na transcrição.
- **TEXT EXPORT** guarda a transcrição ou legendas (SRT, VTT, TXT, JSON).
- **Cobrir com bip** e **Disfarçar voz:** marque palavras e escolha o comando com o botão direito ([secção 6.14](#k6-14)).

Os tempos das palavras servem para orientação. Para cortes muito precisos, convém ouvir o resultado.

{{### 5.3 Janela da cabine

A janela da cabine (Janela \> Janela da cabine, Cmd+Shift+B) destina-se a um monitor na cabine do locutor, ligado por HDMI. Mostra à esquerda o prompter e à direita a imagem com timecode. Durante a gravação aparece uma moldura vermelha; no pre-roll, o timecode fica vermelho. O prompter da janela da cabine corre em sincronia com o prompter da janela principal. Se estiver ligado um segundo ecrã, a janela abre-se aí em ecrã inteiro.

}{}}## 6 Editar na timeline

A timeline mostra todas as faixas e está sempre visível na janela principal. Ganha espaço quando oculta as áreas por cima ou arrasta o separador para cima ([secção 2.2](#k2-2)). Aqui corta, desloca e aplica fades aos takes.

### 6.1 Editar takes

{{A metade superior e a metade inferior de um take reagem de forma diferente:

| Zona                             | Arrastar faz                                                      |
|----------------------------------|-------------------------------------------------------------------|
| Metade inferior                  | Deslocar o take                                                   |
| Metade superior                  | Marcar uma área de seleção amarela no take                        |
| Extremidade esquerda ou direita  | Encurtar ou alongar o take                                 |
| Pega de fade no canto            | Ajustar o fade-in ou o fade-out                                   |
| Área livre de uma faixa          | Abrir um intervalo de tempo sobre várias faixas ([secção 6.3](#k6-3)) |

- Cmd+clique acrescenta takes à seleção, Cmd+A seleciona todos os takes.
}{**Arrastar** desloca um take, independentemente do ponto em que lhe pega, também para outra faixa. **Tocar** seleciona-o e mostra as suas pegas:

| Pega no take em que tocou | Efeito |
|---------------------------|--------|
| Arrastar a barra na extremidade esquerda ou direita | Encurtar ou alongar o take |
| Arrastar o ponto redondo ao lado da extremidade | Ajustar o fade-in ou o fade-out |
| Tocar no botão com o valor em dB | Ajustar o clip gain ([secção 6.8](#k6-8)) |
| Tocar em **M** | Silenciar o take |
| Tocar em **X** | Eliminar o take |
| Arrastar na metade superior | Marcar uma área de seleção amarela no take |

Se um take for muito baixo ou estreito, nem todos os botões cabem. Nesse caso, amplie com dois dedos ou mantenha o dedo sobre o take: o menu contém todos os comandos. Arrastando na área livre de uma faixa, cria um intervalo de tempo ([secção 6.3](#k6-3)).

- Para selecionar vários takes precisa de um teclado ligado: mantenha Cmd premido e toque nos takes. Editar \> **Selecionar tudo** seleciona todos os takes.
}}- Com a tecla Control ou Shift premida, um take arrastado só muda de faixa; a posição no tempo não se altera. Na régua aparece então «TEMPO BLOQUEADO».
- Ao arrastar, o take ajusta-se à grelha ([secção 6.5](#k6-5)). Com a tecla Alt premida não há ajuste.
- Cmd+seta para cima ou para baixo desloca o take para a faixa vizinha; com Shift é criada uma cópia.
- Seta para a esquerda ou para a direita desloca a seleção um fotograma; com Shift, um segundo.
- Um take com a posição bloqueada não pode ser deslocado ([secção 6.6](#k6-6)).

{{### 6.2 Cortar, eliminar, copiar

}{### 6.2 Cortar, eliminar, copiar

Com o dedo, use um toque longo num take: **Dividir aqui** divide-o nesse ponto, e o menu tem ainda Eliminar, Silenciar e os restantes comandos. Cortar, Copiar, Colar e Eliminar também estão no menu principal, em **Editar**. Com um teclado ligado, aplicam-se estas teclas:

}}| Comando                                                        | Atalho de teclado      |
|----------------------------------------------------------------|------------------------|
| Dividir no cursor de reprodução ou cortar a área de seleção    | Cmd+E                  |
| Cortar                                                         | Cmd+X                  |
| Copiar, colar                                                  | Cmd+C, Cmd+V           |
| Eliminar                                                       | Delete ou Retrocesso   |
| Duplicar                                                       | Cmd+D                  |
| Silenciar o take                                               | M                      |
| AutoCut (remover silêncio)                                     | S                      |
| Encurtar o início até ao cursor de reprodução, Encurtar o fim a partir do cursor de reprodução | Q, W |
| Guardar a seleção no bin 1 a 9 ([secção 6.11](#k6-11)) | Cmd+Alt+1 a 9 |
| Desfazer, refazer                                                | Cmd+Z, Cmd+Shift+Z     |

- **Copiar** e **Cortar** atuam sobre um intervalo de tempo, se houver um selecionado; caso contrário, sobre todos os takes selecionados. De um intervalo de tempo só é copiado o trecho dentro do intervalo. Vários takes mantêm a sua posição relativa, também em várias faixas.
- **Cortar** e **Eliminar** removem o trecho do intervalo de tempo. A lacuna mantém-se, nada se desloca. Se não houver intervalo selecionado, {{Delete elimina os takes selecionados.}{o comando elimina os takes selecionados.}}
- **Colar** insere o conteúdo no início do intervalo de tempo selecionado ou, caso contrário, no cursor de reprodução. A faixa de destino é a faixa superior do intervalo; caso contrário, a faixa selecionada; caso contrário, a faixa do take selecionado. Conteúdos de várias faixas ocupam as faixas visíveis abaixo pela mesma ordem. O que é colado sobrescreve o que está por baixo. Se não houver faixas suficientes, a app indica «Não há faixas suficientes abaixo da faixa de destino para colar».
- **Q** encurta o take desde o início até ao cursor de reprodução, **W** desde o cursor de reprodução até ao fim. Ambos atuam sobre os takes selecionados sob o cursor de reprodução; caso contrário, sobre o take sob o cursor em cada faixa selecionada. Sem Shuffle o espaço mantém-se, com Shuffle a faixa avança ([secção 6.3](#k6-3)).

As partes divididas recebem nomes sequenciais, por exemplo «Take 3-01» e «Take 3-02».

{{O clique com o botão direito num take oferece, entre outros:}{Um toque longo num take oferece, entre outros:}} **Alterar nome ...**, **Substituir áudio...**, **Exportar região como ficheiro...** ([secção 12.10](#k12-10)), **Silenciar**, **Remover silêncios (AutoCut)**, **Remover seleção**, **Manter só a seleção**, **Fade / Crossfade (F)**, **Dividir aqui**, **Armar o esticamento - depois arraste a extremidade**, os comandos de clip gain ([secção 6.8](#k6-8)), **Cobrir com bip** e **Disfarçar voz** ([secção 6.14](#k6-14)), **Takes** ([secção 4.6](#k4-6)), **Posicionar...**, **Mover para o carimbo temporal original**, **Procurar canais do gravador de campo...**, **Bloquear posição**, **Definir o ponto de sincronização aqui**, as formas de fade, **Mover take**, **Copiar take** e **Eliminar**. Um clique com o botão direito num espaço vazio oferece «Inserir áudio aqui...».

### 6.3 Intervalo de tempo sobre várias faixas

Arrastando numa zona livre de uma faixa, cria-se um intervalo de tempo. Se ao arrastar se mover para cima ou para baixo sobre outras faixas, o intervalo aplica-se a todas essas faixas. A área de seleção amarela num take também pode ser arrastada sobre outras faixas. Passa então a ser um intervalo de tempo sobre várias faixas. O intervalo aparece a amarelo em toda a altura da faixa.

- Um clique curto sem arrastar coloca apenas o cursor de reprodução.
{{- Shift+clique alarga o intervalo até ao ponto e à faixa clicados.
}{}}- Qualquer outro clique anula o intervalo.
- As faixas ocultas não fazem parte do intervalo.
- O início e o fim ajustam-se à grelha; com Alt, não.

Um clique com o botão direito dentro do intervalo abre um menu com **Cortar**, **Copiar**, **Eliminar**, **Eliminar e deslocar** e **Inserir tempo**. Os mesmos comandos estão no menu Editar.

**Eliminar e deslocar** remove o intervalo de tempo de todo o projeto. Tudo o que está depois avança, em todas as faixas, mesmo que o intervalo só tenha sido arrastado sobre algumas faixas. São deslocados os takes, as curvas de automação de faixas, grupos, buses AUX, master e VCAs{{, a automação de plug-ins, os marcadores}{, os marcadores}} e os capítulos. Um marcador dentro do intervalo removido passa para o início deste.

**Inserir tempo** é o contrário. Na extremidade inicial do intervalo é inserido silêncio com a duração do intervalo, também em todo o projeto. Os takes que atravessam a extremidade inicial são aí divididos e a parte direita recua. A automação, os marcadores, os capítulos e os takes da lista de takes acompanham.

Cada um dos dois comandos é um único passo de desfazer. O vídeo não acompanha; a app avisa disso. Se depois da extremidade inicial houver takes com posição bloqueada, a app não executa o comando e indica «... regiões bloqueadas seriam movidas - desbloquear primeiro». Se não houver intervalo selecionado, indica «Selecione primeiro um intervalo - arraste sobre as faixas». Uma área de seleção amarela dentro de um take também conta como intervalo de tempo.

**Shuffle:** o botão **SHUFFLE** na barra de transporte, ao lado do botão da grelha, liga e desliga o modo de edição Shuffle, tal como Editar \> **Shuffle**. Quando está ligado, o texto fica azul. No modo Shuffle, **Eliminar** e **Cortar** fecham o espaço, **Colar** abre espaço, e **Q** e **W** encurtam sem deixar espaço. Ao contrário de **Eliminar e deslocar**, só avançam as faixas afetadas: num intervalo de tempo, as suas faixas; com takes selecionados, as faixas desses takes. Todas as outras faixas, os marcadores, os capítulos, os grupos e os buses AUX ficam no lugar. Ao colar, todas as faixas de destino deslocam-se o comprimento do que foi copiado, para se manterem sincronizadas. Um take bloqueado depois da edição impede que a sua faixa se desloque. Num projeto com vídeo, a imagem não se move e a app indica-o. Cada comando é um passo de desfazer. A definição é guardada com o projeto.

### 6.4 Menu Editar e histórico de desfazer

{{O menu **Editar** na barra de menus contém os mesmos comandos que as teclas. Menu e teclas executam a mesma função.}{O menu **Editar** abre-se no menu principal (três traços em cima, à esquerda).}}

- **Desfazer** e **Refazer** indicam o passo em causa, por exemplo «Desfazer: Mover região». Os passos sem nome próprio chamam-se «Edição».
- **Histórico de desfazer** lista os passos numerados, o mais recente em cima. Um clique numa entrada desfaz todos os passos até essa entrada, inclusive. Por baixo, em «{{Desfeito - clique para refazer}{Desfeito - toque para refazer}}», estão os passos desfeitos. Um clique repõe-nos até essa entrada.
- **Cortar**, **Copiar**, **Colar** e **Eliminar** funcionam como descrito na [secção 6.2](#k6-2). **Colar** fica cinzento enquanto nada tiver sido copiado.
- **Eliminar e deslocar** e **Inserir tempo** só estão ativos com um intervalo de tempo selecionado ([secção 6.3](#k6-3)).
- **Selecionar tudo** seleciona todos os takes.
- **Posicionar...**, **Bloquear posição** e **Definir o ponto de sincronização no cursor de reprodução** atuam sobre o take selecionado ([secção 6.6](#k6-6)).
- **Ajustar à grelha** liga e desliga a grelha ([secção 6.5](#k6-5)).
- **Cobrir com bip**, **Disfarçar voz** e **Cobrir palavras com bip...** substituem trechos por um bip ou por uma voz disfarçada ([secção 6.14](#k6-14)).
- **Shuffle** liga e desliga o modo de edição Shuffle ([secção 6.3](#k6-3)).
- **Pré-escutar o corte** reproduz até ao intervalo selecionado, salta-o e continua ([secção 6.15](#k6-15)).
- **Agrupar regiões** e **Desagrupar** juntam as regiões selecionadas ou voltam a separá-las ([secção 6.15](#k6-15)).

### 6.5 Grelha e ajuste

{{Na barra de transporte, a seguir aos seletores basculantes do zoom, está o botão da grelha.}{O botão da grelha está na fila de baixo da barra de transporte.}} Mostra o valor da grelha: **FRM** para um fotograma, **SEC** para um segundo, **10 S** para dez segundos, **MIN** para um minuto. Com a grelha ligada, o texto fica azul; caso contrário, cinzento. Um clique abre o menu:

| Entrada                                           | Efeito |
|---------------------------------------------------|--------|
| Ajustar                                           | Grelha ligada ou desligada |
| 1 fotograma (25), 1 segundo, 10 segundos, 1 minuto | Valor da grelha. Deslocar, encurtar, intervalos de tempo, cursor de reprodução, marcadores, fades e pontos de curva ajustam-se a este valor. O número depois de «fotograma» é a taxa de fotogramas do projeto. Escolher um valor liga também a grelha. |
| Ajustar a regiões e marcadores                    | O íman: as extremidades das regiões, os marcadores, os limites do intervalo e o cursor de reprodução atraem quando estão próximos, mesmo com a grelha desligada. |
| Grelha relativa (manter o desvio em relação à grelha) | Ao deslocar uma região, esta avança em passos de grelha e mantém o seu desvio em relação à grelha. |

De fábrica, a grelha está desligada e o íman ligado. Com a tecla Alt premida arrasta livremente. No esticamento é ao contrário: a extremidade move-se livremente e com Alt ajusta-se. Se um take tiver um ponto de sincronização, ao deslocar é o ponto de sincronização que se ajusta e não o início do take. A definição é guardada com o projeto; os projetos de versões anteriores comportam-se como antes.

### 6.6 Posicionar, bloquear posição, ponto de sincronização e hora original

**Posicionar:** com um clique com o botão direito no take e **Posicionar...** ou através de Editar \> **Posicionar...** abre-se a janela «Posicionar região». Introduza em **Início** a nova posição no formato do contador de posição e confirme com **OK**. Se o take tiver um ponto de sincronização, existe ainda o campo **Ponto de sincronização**. Se alterar este campo, o ponto de sincronização fica depois na hora introduzida. O take posicionado sobrescreve o que estiver por baixo no novo local.

**Hora original (carimbo temporal BWF):** um ficheiro WAV ou BWF importado com carimbo temporal guarda a hora do dia em que foi gravada a sua primeira amostra. O ficheiro continua a ser colocado no cursor de reprodução, como antes.

- A janela «Posicionar região» mostra então «Carimbo temporal original:» com a hora. O botão **Hora original** coloca o take nesse ponto.
- No menu de contexto do take aparece **Mover para o carimbo temporal original**.
- A posição é calculada a partir do timecode inicial do projeto (botão **PROJETO...**, [secção 15.3](#k15-3)). Se o carimbo temporal for anterior ao início do projeto, a app indica «O carimbo temporal original fica antes do início do projeto.» e a entrada fica cinzenta.

**Bloquear posição:** **Bloquear posição** no menu de contexto ou no menu Editar bloqueia a posição no tempo do take. Antes do nome aparece um cadeado. Um take bloqueado não pode ser arrastado, deslocado com as setas, posicionado nem movido para a hora original. Eliminar e deslocar, Inserir tempo e Reconform não são executados enquanto houver takes bloqueados que teriam de se mover. Um novo clique em **Bloquear posição** desfaz o bloqueio. Se estiverem selecionados vários takes e um deles estiver livre, o comando no menu Editar bloqueia todos. Se todos estiverem bloqueados, desbloqueia todos.

**Ponto de sincronização:** o ponto de sincronização marca um ponto concreto do take, por exemplo o início de uma palavra. Defina-o com um clique com o botão direito no ponto pretendido e **Definir o ponto de sincronização aqui** ou através de Editar \> **Definir o ponto de sincronização no cursor de reprodução**. No segundo caso, o cursor de reprodução tem de estar dentro do take. O ponto de sincronização aparece como uma linha vertical com um triângulo no rebordo superior. Mantém-se no seu lugar no som, mesmo que encurte o take. Remove-se com um clique com o botão direito e **Remover o ponto de sincronização**.

Posicionar, bloquear e o ponto de sincronização podem ser desfeitos e são guardados com o projeto.

### 6.7 Fades e crossfades

{{- **Tecla F:** marque uma área no início ou no fim de um take e prima F. É criado um fade. Se a marcação abranger o limite entre dois takes, é criado um crossfade.}{- **No take:** toque no take e arraste para dentro o ponto redondo ao lado da extremidade. É criado um fade.
- **A partir de uma marcação:** marque uma área no início ou no fim de um take, mantenha o dedo sobre ela e escolha **Fade / Crossfade (F)**. Se a marcação abranger o limite entre dois takes, é criado um crossfade.}}
- **Sobreposição:** se um take for arrastado sobre outro, é criado automaticamente um crossfade na sobreposição. Se ficar totalmente dentro de outro take, ambas as extremidades recebem um crossfade de 50 ms. Esta função desliga-se em Definições \> Crossfade na sobreposição. O take arrastado substitui então o que está por baixo.
- A duração de um crossfade {{altera-se arrastando as extremidades da caixa do crossfade.}{altera-se tocando num dos dois takes e arrastando depois as extremidades da caixa do crossfade.}}
- **Forma do fade:** se um take tiver um fade, escolha a curva com um clique com o botão direito em **Forma do fade-in** ou **Forma do fade-out**: **Padrão**, **Linear**, **Potência constante**, **Exponencial** ou **Logarítmica**. Num crossfade, a forma aplica-se aos dois lados. A reprodução e a exportação usam a mesma forma, e a timeline desenha-a assim.

### 6.8 Clip gain

{{Em baixo, à esquerda, em cada take há um pequeno controlo. Arrastar para cima ou para baixo torna o take inteiro mais alto ou mais baixo; com Shift, em passos finos. Um duplo clique repõe a correção.}{Toque no take e depois no botão com o valor em dB. Na janela que se abre, torna o take inteiro mais alto ou mais baixo ou repõe a correção.}}

{{Na linha de clip gain do take, cria pontos com um clique, arrasta-os}{Com **Editar a linha**, na mesma janela, desbloqueia a linha de clip gain: cria pontos tocando, arrasta-os}} até ao nível pretendido e elimina-os com um duplo clique. Assim é possível tornar palavras individuais mais altas ou mais baixas. A linha do AUTO MIX e a sua própria correção ficam sobrepostas como duas camadas. Com um clique com o botão direito no take, **Repor correção de clip gain** repõe a sua própria correção e **Remover clip gain do AUTO MIX** remove a camada do AUTO MIX.

**Normalizar o clip gain:** com um clique com o botão direito e **Normalizar clip gain...** leva um take a um valor-alvo.

1.  Escolher o **Método**: **Pico (dBFS)** ou **Loudness (LUFS)**.
2.  Em **Alvo**, introduzir o valor entre -60 e 0. São propostos -1 dBFS ou -23 LUFS. Depois disso, a janela propõe o último valor utilizado.
3.  Se o take clicado fizer parte de uma seleção de vários takes, o comando atua sobre todos. Em **Modo** escolhe então **Cada região individualmente** ou **Todas as regiões em conjunto**. Em conjunto altera todos os takes no mesmo valor e a relação de volume entre eles mantém-se.
4.  Confirmar com **OK**.

O take é medido tal como soa antes do channel strip e do fader, ou seja, com a linha de clip gain. Os fades não contam. O resultado é escrito como correção própria, fica depois visível no regulador e pode ser desfeito ou removido com **Repor correção de clip gain**. O AUTO MIX mantém-no. Takes em silêncio ou demasiado curtos para uma medição de loudness são ignorados. Se a margem da linha de clip gain não chegar, a app indica «limitado pela gama de clip gain».

O menu só aparece na visualização de forma de onda da faixa. Na visualização Volume, o clique com o botão direito oferece apenas a reposição da automação.

### 6.9 Duplicar, ocultar e desativar faixas, altura da faixa

Os comandos seguintes encontram-se com um clique com o botão direito no cabeçalho da faixa.

- **Duplicar faixa** cria, logo abaixo da faixa, uma cópia com todas as definições e todos os takes. A cópia tem o nome do original com «.dup» no fim. A lista de takes não é copiada.
- **Desativar** silencia a faixa na reprodução, na exportação e no AUTO MIX. A faixa fica escurecida e mostra a indicação «DESATIVADA». Uma faixa desativada não pode ser armada. **Ativar** desfaz isto. Ambos também podem ser {{desfeitos com Cmd+Z.}{desfeitos com Desfazer.}}
- **Ocultar faixa** retira a faixa da timeline. Continua a soar. Por baixo da faixa anterior, uma linha azul indica que ali há uma faixa oculta. **Mostrar todas as faixas** volta a mostrá-las. Entre parênteses indica-se quantas faixas estão ocultas.
- **Altura da faixa** define a altura desta faixa: **Pequena**, **Médio**, **Grande** ou **Muito grande**. **Altura comum** volta a seguir a altura de todas as faixas ([secção 6.10](#k6-10)).

Ocultar e a altura da faixa só alteram a visualização e não são passos de desfazer. As quatro definições são guardadas com o projeto.

### 6.10 Zoom e visualização

| Função                       | Operação                                                                              |
|------------------------------|---------------------------------------------------------------------------------------|
{{| Zoom do eixo do tempo        | Seletor basculante à esquerda na barra de transporte, Cmd+= e Cmd+Menos, Cmd+roda do rato |
| Mostrar o projeto inteiro    | Tecla 0                                                                               |
| Zoom à seleção               | Tecla Z                                                                               |
| Altura de todas as faixas    | Segundo seletor basculante, Control+Alt+seta para cima/baixo, Alt+roda do rato        |
| Altura de uma faixa          | Clique com o botão direito no cabeçalho da faixa, Altura da faixa                     |
| Ampliar a forma de onda      | Cmd+Alt+seta para cima/baixo, Shift+Alt+roda do rato                                  |
| Para o início, para o fim    | Return, End                                                                           |
| Bobinar                      | Vírgula, ponto (1 segundo cada)                                                       |

}{| Zoom do eixo do tempo     | Afastar ou juntar dois dedos na horizontal (teclado: Cmd+= e Cmd+Menos)       |
| Mostrar o projeto inteiro | Visualização \> Ajustar o projeto inteiro (teclado: 0)                        |
| Zoom à seleção            | Visualização \> Zoom à seleção (teclado: Z)                                   |
| Altura de todas as faixas | Afastar ou juntar dois dedos na vertical                                      |
| Altura de uma faixa       | Toque longo no cabeçalho da faixa, Altura da faixa                            |
| Percorrer a timeline      | Deslocar com dois dedos                                                       |
| Para o início, para o fim | Botões \|\<\< e \>\>\| na barra de transporte                                 |

**Ver mais faixas de uma só vez:** se arrastar o separador por cima da timeline até ao fundo, as faixas ficam mais baixas em vez de saírem do ecrã.

}}Por baixo das faixas encontra-se, por predefinição, a pista **Curva de loudness**, que indica o volume da mistura final ao longo do tempo ([secção 12.12](#k12-12)).

### 6.11 Painel multimédia

**MEDIA** na barra superior abre o painel multimédia (lista multimédia). Contém todo o material do projeto nos grupos IMPORTADO, SOM DO VÍDEO, GRAVAÇÕES e SEM USO.

- **IMPORT** {{traz ficheiros para o painel}{traz um ficheiro para o painel}}, mas ainda não para uma faixa. Os formatos possíveis são WAV, BWF, AIFF, FLAC, OGG, MP3, M4A, AAC e CAF. Os ficheiros importados mantêm o nome original.
- **Pré-escuta:** {{deixar o ponteiro do rato repousar brevemente sobre uma linha ou usar as teclas de seta. A barra de espaços inicia e para, Esc termina.}{tocar numa linha. Um novo toque interrompe a reprodução.}}
- **Colocar:** um duplo clique coloca o ficheiro no cursor de reprodução, na faixa selecionada. {{Em alternativa, arraste o ficheiro para a timeline.}{Ou arraste o ficheiro com o dedo para o lado e depois para uma faixa. Deslizar na vertical percorre a lista.}}
- As regiões aparecem indentadas por baixo do seu ficheiro. Um clique mostra a região na timeline; ao arrastar, só essa região é colocada.
- {{**Com o botão direito:**}{**Com um toque longo:**}} Importar para a faixa selecionada{{, Mostrar no Finder,}{,}} Remover da lista multimédia, Remover não utilizado.

**Bin 1 a 9 e favoritos:** {{Cmd+Alt+1 a 9 (também Editar \> **Guardar a seleção no bin**) guarda}{Editar \> **Guardar a seleção no bin** (teclado: Cmd+Alt+1 a 9) guarda}} a seleção da timeline como cópia no bin 1 a 9, tal como copiar: uma região, várias regiões ou um intervalo em várias faixas. O original fica, e a área de transferência também. Os bins estão no topo do painel multimédia. Um duplo clique insere a entrada no cursor de reprodução a partir da faixa selecionada e segue o botão **SHUFFLE** como colar; desfazer retira-a num passo. {{Clique direito: Inserir}{Toque longo: Inserir}} no cursor de reprodução, Alterar nome, Adicionar aos favoritos, Remover do bin. {{Um clique direito no cabeçalho}{Um toque longo no cabeçalho}} altera o nome do grupo. Só se guarda o excerto, com nome, nível, fades, correção de clip gain e texto, dentro do projeto. Os **FAVORITOS** estão disponíveis em todos os projetos; um favorito removido leva os seus ficheiros. As entradas do bin não se arrastam para a timeline.

{{Também se dispensa o painel: selecione a faixa e prima a tecla I. O ficheiro escolhido é inserido no cursor de reprodução.}{Também se dispensa o painel: toque em **IMPORT** no cabeçalho da faixa. O ficheiro escolhido é inserido nessa faixa, no cursor de reprodução.}}

### 6.12 Procurar canais do gravador de campo

Em reportagens e documentários, é frequente um gravador de campo gravar ao lado da câmara, por exemplo microfones de lapela e boom como BWF multicanal. O voyzSESSION PRO encontra os canais correspondentes a um take através do carimbo temporal BWF e cria-os como faixas próprias.

1.  Clicar com o botão direito no take e escolher **Procurar canais do gravador de campo...**. A entrada só aparece em takes com carimbo temporal BWF ([secção 6.6](#k6-6)). Em takes esticados fica cinzenta.
2.  Na janela «Escolher a pasta com os ficheiros do gravador de campo», indicar a pasta. A app analisa-a, com as subpastas, em segundo plano. A procura pode ser cancelada.
3.  São encontrados ficheiros WAV e BWF cuja hora de gravação cubra pelo menos metade do take. A janela «Canais do gravador de campo» mostra, por ficheiro, o nome com fita, cena e take e, por baixo, uma caixa por canal com o nome do canal tirado do ficheiro. Se faltar um nome, aparece «ficheiro canal 1», etc.
4.  Assinalar os canais pretendidos e clicar em **Criar faixas**.

Cada canal escolhido passa a ser uma faixa mono logo abaixo da faixa do take. A sua região cobre exatamente o período do take e fica alinhada com ele à amostra. O som é guardado com o projeto. Tudo isto é um único passo de desfazer. Ficheiros com uma frequência de amostragem diferente da do projeto são ignorados com um aviso. Se a app não encontrar nenhum ficheiro adequado, indica «Nenhum ficheiro do gravador de campo cobre esta região».

### 6.13 Reconform: adaptar o projeto a uma montagem alterada

Se a montagem de imagem mudar depois de já ter gravado, o Reconform adapta o projeto à nova versão. Para isso precisa da EDL de imagem da versão antiga e da nova, no formato CMX3600.

1.  Escolher Ficheiro \> **Reconform...**.
2.  Escolher primeiro a EDL de imagem antiga e depois a nova.
3.  A janela «Reconform» resume as alterações: quantos eventos de imagem têm as duas versões, quantos trechos se deslocam e quantos deles mudam de ordem, quanto foi removido da montagem e quantos pontos são novos.
4.  Clicar em **Aplicar** ou fechar sem alterações com **Cancelar**.

A correspondência é feita pelo material de origem: fita, nome do clip e timecode de origem. Cenas encurtadas, alongadas, eliminadas, inseridas e trocadas são, por isso, tratadas da mesma forma.

- Os takes, a automação de todas as faixas e buses, os marcadores e os capítulos acompanham a sua imagem para o novo lugar.
- Os takes que fiquem sobre um ponto de corte alterado são aí divididos.
- O material em trechos removidos da montagem é removido.
- Cada ponto novo na montagem recebe um marcador «Novo na montagem». Aí é preciso gravar de novo.
- O som da montagem, ou seja, o som do vídeo e as faixas do ficheiro de vídeo, não é deslocado. Carregue depois a nova versão do vídeo para que o seu som seja lido de novo.

No fim, a app indica quantas regiões foram movidas, divididas e removidas e quantos marcadores são novos. O Reconform é um único passo de desfazer.

Requisitos: o timecode inicial e a taxa de fotogramas do projeto correspondem à EDL (botão **PROJETO...**). Se os tempos não corresponderem, a app indica «Os tempos da EDL não correspondem ao timecode inicial do projeto - verifique-o na janela do projeto». Se houver takes com posição bloqueada no caminho, o Reconform é interrompido com um aviso. Durante uma gravação ou ao guardar, o Reconform não é possível.{{ Um ficheiro AAF como entrada ainda não é suportado.}{}}

### 6.14 Cobrir trechos com bip e disfarçar a voz

Palavras isoladas ou trechos inteiros podem ser substituídos por um bip ou reproduzidos com uma voz disfarçada. A app corta o trecho e coloca uma nova região no seu lugar. A duração e a posição mantêm-se. {{Cmd+Z desfaz o passo.}{Desfazer anula o passo.}}

1.  Selecione o trecho: palavras no editor de guião, um intervalo de tempo ou um ou vários takes na timeline.
2.  Escolha **Cobrir com bip** ou **Disfarçar voz** com o botão direito. Para uma seleção na timeline, os mesmos comandos estão no menu **Editar**.

**Disfarçar voz** oferece seis sonoridades: **Mais grave**, **Mais aguda**, **Intensa**, **Duas vozes**, **Robô** e **Sussurro**.

**Cobrir palavras com bip...** procura palavras na transcrição. Introduza uma ou várias, separadas por vírgulas. A lista mostra todas as ocorrências com o tempo e o contexto; um clique numa linha salta para esse ponto. As palavras inteiras estão assinaladas, as partes de palavras não. Só o botão em baixo à direita substitui os trechos assinalados. O comando precisa de uma transcrição ([secção 5.2](#k5-2)).

Na transcrição, um trecho coberto aparece como `[Beep]`, também nas legendas e textos exportados.{{ Em AAF e AES31, o trecho substituído fica em silêncio no ficheiro de áudio incluído.}{}}

Tenha em conta dois pontos se um trecho tiver de ficar em segredo:

- A gravação original fica na pasta do projeto. Nesse caso, entregue a exportação e não o projeto.
- Uma voz disfarçada é mais difícil de reconhecer, mas não é anónima. A maneira de falar, o sotaque e a escolha das palavras mantêm-se.

### 6.15 Pré-escutar o corte e agrupar regiões

**Pré-escutar o corte:** selecione o que quer cortar: um intervalo de tempo sobre as faixas, ou uma ou várias regiões. {{Prima **Alt+Espaço** ou escolha Editar \> **Pré-escutar o corte**.}{Escolha Editar \> **Pré-escutar o corte** (teclado: Alt+Espaço).}} A reprodução começa o tempo PRE antes do intervalo ([secção 4.2](#k4-2)), salta o intervalo e continua até parar. Todas as faixas saltam. Ouve como soa o corte antes de o fazer. O projeto não muda. Se a reprodução já estiver a decorrer, recomeça antes do intervalo.

**Agrupar regiões:** selecione pelo menos duas regiões, {{também em faixas diferentes (Cmd+clique), e prima **Cmd+G** ou escolha Editar \> **Agrupar regiões**.}{também em faixas diferentes (com um teclado ligado: manter Cmd premido e tocar), e escolha Editar \> **Agrupar regiões** (teclado: Cmd+G).}} À frente do nome de cada região do grupo aparecem dois elos. Um clique numa região do grupo seleciona o grupo inteiro. Atuam então sobre todas as regiões do grupo:

- Mover, copiar, colar, duplicar (Cmd+D), eliminar, deslocar com as setas e posicionar
- Encurtar e alongar na margem, fades: todas as regiões mudam na mesma quantidade
- Esticar: se armar o esticamento numa região e arrastar a extremidade dela, o grupo inteiro estica na mesma proporção. A extremidade oposta do grupo fica no lugar.
- Dividir (Cmd+E): todas as regiões sob o cursor de reprodução são divididas. O que fica à direita do corte forma um grupo próprio.
- Bloquear a posição e silenciar (M)

Uma cópia colada ou duplicada de um grupo volta a ser um grupo. {{**Cmd+Shift+G** ou Editar \> **Desagrupar** desfaz}{Editar \> **Desagrupar** (teclado: Cmd+Shift+G) desfaz}} o grupo da seleção. Agrupar e desagrupar podem ser desfeitos e são guardados com o projeto.

## 7 Modo Assist e AUTO MIX

No modo Assist, a app assume a mistura. {{O **AUTO MIX** (ou Cmd+M) trata}{O **AUTO MIX** trata}} a voz, baixa a música e o ambiente por baixo da fala e leva a mistura até à loudness do perfil escolhido. Depois do arranque, o modo Assist está ativo.

### 7.1 Preparação: perfil, estilo de mistura e funções

Em **PROJETO...** \> Perfil de loudness define para que norma entrega. O perfil determina apenas a entrega: a loudness alvo, o pico máximo permitido (true peak) e a normalização. O som da mistura é determinado pelo estilo de mistura (ver abaixo).

| Grupo     | Perfil                  | Loudness              | True peak          |
|-----------|-------------------------|-----------------------|--------------------|
| TV/Radio  | EBU/ARD-ZDF             | -23 LUFS              | -1 dBTP            |
| TV/Radio  | ATSC A/85 (EUA)         | -24 LUFS              | -2 dBTP            |
| TV/Radio  | ARIB TR-B32 (Japão)     | -24 LUFS              | -1 dBTP            |
| TV/Radio  | OP-59 (Austrália)       | -24 LUFS              | -2 dBTP            |
| TV/Radio  | CST-RT-040 (França)     | -23 LUFS              | -3 dBTP            |
| Streaming | Podcast                 | -16 LUFS              | -1 dBTP            |
| Streaming | YouTube                 | -14 LUFS              | -1 dBTP            |
| Outros    | Audiolivro              | -18 LUFS              | -3 dBTP            |
| Outros    | Studio 0 dB             | sem alvo de loudness  | pico a 0 dBTP      |

**Estilo de mistura:** determina a forma como o AUTO MIX pondera as faixas, independentemente do perfil de loudness. Escolhe-o com o botão ao lado de **AUTO MIX** na barra de transporte ou em **PROJETO...**, na linha **Estilo de mistura**. Uma mudança pode ser desfeita.

| Estilo de mistura        | Botão na barra |
|--------------------------|----------------|
| Reportagem / magazine    | REPORTAGEM     |
| Trailer / promo          | TRAILER        |
| Documentário             | DOC            |
| Desporto / comentário    | DESPORTO       |
| Podcast / conversa       | PODCAST        |
| Audiolivro / radioteatro | AUDIOLIVRO     |

A predefinição é **Reportagem / magazine**. O estilo de mistura define os valores iniciais, por exemplo a que distância o fundo fica por baixo da voz. Em **Trailer / promo**, a música e os efeitos estão em primeiro plano, e a voz fica por cima, mas a menor distância. Se o estilo de mistura ainda estiver na predefinição, o perfil de loudness Podcast muda-o para **Podcast / conversa**, e a app avisa. Se depois mudar para outro perfil, o estilo de mistura volta atrás, a não ser que o tenha escolhido por si.

Em **Reportagem / magazine**, **Podcast / conversa** e **Trailer / promo**, o AUTO MIX baixa a música e o ambiente de duas formas quando há voz ou som direto. Uma curva de volume reduz o nível, e bandas de EQ dinâmicas baixam ainda a gama de frequências da voz. Por isso, os graves descem menos do que os médios. As bandas ouvem o bus AUX «Key de voz», que o AUTO MIX cria para este fim ([secção 8.6](#k8-6)). Nos outros estilos de mistura atua apenas a curva de volume.

**Estilo de mistura próprio:** se um estilo de mistura lhe serve no essencial, mas tem de corrigir os mesmos faders depois de cada AUTO MIX, guarde essa correção como estilo de mistura próprio. São guardadas apenas as relações de nível entre as funções, não o som: o EQ, o compressor e o resto do processamento continuam a vir das funções e do estilo de mistura em que o estilo próprio se baseia.

1. Escolha o estilo de mistura mais próximo do que pretende e clique em **AUTO MIX**.
2. Mova os faders até o equilíbrio estar certo, por exemplo voz e som direto +2,5 dB, efeitos -2 dB.
3. Clique no botão do estilo de mistura e escolha **Guardar como estilo de mistura próprio...**. A janela mostra para cada função a média dos seus faders; aí ainda pode alterar os valores. Escreva um nome e clique em **Guardar**.

No modo Assist, os faders recuam depois esse valor, normalmente até 0: essa parte está agora no estilo de mistura e o AUTO MIX aplica-a. No modo Manual, os faders ficam onde estão; o estilo de mistura próprio aplica-se no próximo AUTO MIX no modo Assist.

Os estilos de mistura próprios aparecem em **Estilos de mistura próprios** na lista do botão ao lado de **AUTO MIX** e em **PROJETO...**, na linha **Estilo de mistura**. O botão mostra então o nome do estilo escolhido. O projeto guarda uma cópia dos valores e por isso soa igual {{noutro computador.}{noutro dispositivo.}}{{ **Mostrar estilos de mistura próprios no Finder** abre a pasta com os ficheiros; daí pode passá-los para outro computador ou eliminá-los.}{ **Eliminar estilo de mistura próprio** no mesmo menu volta a retirar um estilo.}} Se guardar com um nome que já existe, a app pergunta se o deve substituir.

Os projetos guardados com os antigos perfis Trailer, Documentário, Desporto, Podcast ou Audiolivro abrem com o perfil de loudness e o estilo de mistura correspondentes.

Cada faixa precisa ainda de uma função. Esta indica ao automatismo o que está na faixa. Escolhe a função através do botão de função no cabeçalho da faixa ou no mixer.

| Função                       | Abreviatura | Nível em relação à voz     | Tratamento pelo automatismo                                                            |
|------------------------------|-------------|-----------------------------|--------------------------------------------------------------------------------------|
| Voz                          | VOZ         | Nível de referência         | A voz é tratada e o nível é equilibrado                                              |
| Som direto                   | SD          | igualmente alto (0 LU)      | É equilibrado em relação à voz, cadeia de voz própria                           |
| Música                       | MUS         | 4 LU mais baixo             | É baixada quando há voz ou som direto                                       |
| Efeitos                      | FX          | 4 LU mais baixo             | São baixados                                                                            |
| Ambiente                     | AMB         | 14 LU mais baixo            | É baixado                                                                            |
| Estádio                      | EST         | 5 LU mais baixo             | Os saltos de nível são equilibrados, mas a faixa nunca é baixada                     |
| Pré-mistura IT               | IT          | cerca de 2 LU mais baixo    | Para uma pré-mistura já pronta vinda da edição, comporta-se como «Sem função»                 |
| Sem função                   | FUNC        | cerca de 2 LU mais baixo    | É baixada quando há voz ou som direto, sem tratamento do som             |

As faixas novas têm a função Voz. Uma faixa de reprodução mono passa a faixa de voz através do item de menu «Voz - converter em faixa de voz». Sem faixa de voz, é o som direto que serve de referência: a música e o ambiente são então baixados quando ele se ouve. Onde não há música, o ambiente fica um pouco mais alto.

### 7.2 Iniciar o AUTO MIX

1.  Tem de existir pelo menos uma gravação, e o Solo não pode estar ativo.
{{2.  Prima **AUTO MIX** à direita na barra de transporte ou Cmd+M.}{2.  Toque em **AUTO MIX** à direita na barra de transporte. Sem subscrição, abre-se a página **Subscrição** ([secção 1.4](#k1-4)).}}
3.  Uma janela de progresso mostra os vários passos: a preparar, preparação da voz, compressão e nível, timbre da voz, fundo e ducking, loudness. Com **Cancelar** termina o processo a qualquer momento.
4.  Depois disso, reproduz com **PLAY** a mistura final.

Antes do cálculo, no modo Assist, a app coloca em 0 dB os faders de todas as faixas, grupos e VCA. Isso pode ser desfeito. Se já tiverem sido definidos pontos de automação próprios em faixas de reprodução, a app pergunta: **Recalcular**, **Manter as minhas** ou **Cancelar**.

O **AUTO MIX** não arranca durante uma gravação («Não durante a gravação.»), com o Solo ativo («Desligue o **SOLO** antes do AUTO MIX.») nem no modo Manual. No modo Manual, quem normaliza é a exportação.

### 7.3 Resultado do AUTO MIX

Todas as decisões do automatismo podem ser vistas e alteradas:

- **Linha de clip gain da voz:** o volume da fala é equilibrado através de uma linha no take, num intervalo de até 9 dB para cima ou para baixo. A sua própria correção fica como segunda camada por cima.
- **Ducking como automação de volume:** a redução da música e do ambiente por baixo da fala está como curva na automação de volume da respetiva faixa.
- **Valores no channel strip:** o EQ, o compressor, o de-esser e os outros módulos estão preenchidos com os valores calculados. Clique com o botão direito num botão \> **Ver...** mostra o módulo bloqueado com esses valores.

A música, os efeitos, o ambiente e o som direto têm cada um a sua própria proteção de picos. Esta só atua quando o ficheiro final, de outro modo, ultrapassaria o limite de true peak do perfil. Por isso, um impacto forte na música já não baixa todo o fundo.

Se o **AUTO MIX** se acender a azul, a mistura guardada já não corresponde ao projeto, por exemplo depois de uma nova gravação ou de um corte. Prima então o botão de novo.

Depois de uma atualização da app, o **AUTO MIX** pode acender-se a azul mesmo num projeto sem alterações, porque o cálculo mudou. Prima então o botão de novo.

### 7.4 Opções de ajuste no modo Assist

- Os faders das faixas podem ser movidos. Os faders do grupo VOICE e do master estão fixos no modo Assist (indicação **FIXED**).
- Os botões do channel strip só ligam e desligam os módulos. O ajuste dos módulos fica a cargo do automatismo.
{{- Os slots de insert para plug-ins são visíveis, mas só ficam ativos no modo Manual.
}{}}- As saídas, os envios, os grupos e os buses AUX podem ser vistos, mas só podem ser alterados no modo Manual.

Quem quiser misturar por si próprio muda com **MANUAL** para o modo Manual. A mistura do AUTO MIX é assumida na íntegra como ponto de partida ([capítulo 8](#k8)).

## 8 Modo Manual: mixer, channel strip, grupos, master

No modo Manual, o voyzSESSION PRO é uma DAW completa e mistura por si próprio. A app não altera nenhum fader, a monitorização reproduz sem tratamento adicional e a exportação grava no ficheiro exatamente aquilo que ouve.

### 8.1 Mudar para o modo Manual

Clique em **MANUAL** na barra de transporte. A mudança também funciona durante a reprodução e é feita com uma transição sem estalidos.

Processo habitual: gravar no modo Assist e executar o **AUTO MIX**, depois mudar para o modo Manual. O channel strip, os módulos, as linhas de nível e o ducking são assumidos tal como soaram da última vez. Em seguida, corrige os pontos que pretende de outra forma.

| Função                            | Assist                         | Manual                                                  |
|-----------------------------------|--------------------------------|---------------------------------------------------------|
| Botão AUTO MIX                    | visível                        | oculto                                                  |
| Botões no channel strip           | só lig./desl.                  | lig./desl., abre o módulo para edição                   |
{{| Slots de insert (plug-ins)        | visíveis, inativos             | ativos                                                  |
}{}}| Automação                         | desligada (indicação AUTO a cinzento) | Read, Touch, Latch, Write, Trim                  |
| Fader VOICE e master              | fixo (indicação FIXED)         | livre                                                   |
| Saídas, envios, grupos, AUX        | ver                            | editar                                                  |
{{| Polaridade (Ø) e BYP              | visíveis, não utilizáveis      | utilizáveis }{| Polaridade (Ø)                    | visível, não utilizável        | utilizável  }}                                            |
| Saturate e reverberação           | não audíveis                   | audíveis                                                |
| Normalização                      | sempre, pelo AUTO MIX          | só com a opção «Normalizar» assinalada na janela de exportação |

Se a mistura tiver clipping no modo Manual, um limitador na saída protege o ouvido. A app avisa então que a exportação teria clipping. Nesse caso, baixe o fader do master ou assinale a opção «Normalizar» na exportação.

### 8.2 Mixer

Abre o mixer com **MIXER** {{na barra superior. Da esquerda}{na barra superior. Faz parte da subscrição ([secção 1.4](#k1-4)). Da esquerda}} para a direita estão as faixas, os grupos (primeiro VOICE e IT, depois os seus), os buses AUX e os VCAs. Esta zona pode ser deslocada lateralmente. {{À direita ficam fixos o master e o channel strip CUE.}{À direita fica fixo o master.

Por cima dos channel strips há botões para as suas áreas: **DSP**, **ENVIOS**, **ENTRADA / SAÍDA**, **AUTOMATION**, **PAN** e **LINK / VCA**. De origem, Entrada / saída e Link / VCA estão ocultas. Quanto menos áreas mostrar, maiores ficam os channel strips.}}

Cada faixa tem um channel strip com as seguintes áreas, de cima para baixo:

1.  **Botões DSP:** os nove módulos de som integrados ([capítulo 9](#k9))
2.  **ENTRADA:** entrada da interface. À direita do título está o botão **Ø** para a polaridade.
{{3.  **INSERTS:** cinco posições para plug-ins ([capítulo 10](#k10)). À direita do título está o botão **BYP**.
4.  **SENDS:** cinco posições para envios para buses AUX ([secção 8.5](#k8-5))
5.  **SAÍDA:**}{3.  **SENDS:** três posições para envios para buses AUX ([secção 8.5](#k8-5))
4.  **SAÍDA:**}} destino da faixa, escolhido com um clique ([secção 8.4](#k8-4))
6.  Modo de automação ([capítulo 11](#k11))
7.  **PAN:** posição na imagem estéreo; nas faixas estéreo, **BAL**
8.  **LINK** e **VCA** ([secção 8.7](#k8-7))
9.  Fader com indicador de nível, intervalo de menos infinito a +12 dB. O fader usa toda a altura livre da janela.
10. **S**, **M**, botão de gravação e **I:** solo, mute, prontidão para gravação, monitorização da entrada
11. Função e nome

Nos dois modos, o fader atua depois {{dos módulos de som e dos plug-ins da faixa}{dos módulos de som da faixa}}.

- **Ø** inverte a polaridade da faixa. É o primeiro estágio do channel strip, ainda antes da redução de ruído. Só pode ser comutado no modo Manual.
{{- **BYP** contorna de uma vez todos os plug-ins do channel strip. Um novo clique volta a ligá-los. O botão só pode ser usado no modo Manual e apenas se houver um plug-in carregado.
}{}}- **I** corresponde ao botão I no cabeçalho da faixa ([secção 4.1](#k4-1)).{{ Alt+clique atua sobre todas as faixas.
- **Proteção de solo:** Cmd+clique em **S**.}{
- **Proteção de solo** (com um teclado ligado): manter Cmd premido e tocar em **S**.}} Outros solos deixam então de silenciar esta faixa. O botão mostra (S).
- {{**Proteção de gravação:** Cmd+clique no botão de gravação. A faixa deixa então de poder ser armada, nem com Alt+clique, nem pelo cabeçalho da faixa, nem na superfície de controlo.}{**Proteção de gravação** (com um teclado ligado): manter Cmd premido e tocar no botão de gravação. A faixa deixa então de poder ser armada, também no cabeçalho da faixa.}} O botão mostra o seu símbolo entre parênteses.
- **Função:** um clique na função, em baixo no channel strip, altera-a, tal como no cabeçalho da faixa.

A polaridade, a proteção de solo e a proteção de gravação podem ser desfeitas e são guardadas com o projeto.

Com um clique com o botão direito num channel strip ou numa zona livre do mixer, acede a:

- **Visualização do channel strip:** mostra ou oculta áreas em todos os channel strips. É possível escolher {{Botões DSP, Inserts, Envios}{Botões DSP, Envios}}, Entrada / saída, Modo de automação, Pan e Link / VCA.
- **Tipos de canal visíveis:** mostra ou oculta individualmente {{faixas, grupos, AUX, VCA, e master e cue.}{faixas, grupos, AUX, VCA e master.}} **Mostrar tudo** volta a mostrar tudo. Os channel strips ocultos continuam a atuar.
- **Os membros do VCA seguem o VCA** ([secção 8.7](#k8-7))

A app memoriza estas definições para todos os projetos. No menu de contexto de um channel strip também combina duas faixas mono numa faixa estéreo ou volta a separá-las.

Ao lado do fader, uma barra ciano mostra a redução de ganho (gain reduction) do compressor, com marcas a 6 e 12 dB.

### 8.3 Botões DSP

Cada channel strip tem uma grelha de nove botões. No sentido de leitura, corresponde à ordem no percurso do sinal:

|                     |                          |                  |
|---------------------|--------------------------|------------------|
| REPR Restauro       | NR Redução de ruído      | EQ Equalizador   |
| TAME Ressonância    | DES De-esser             | CMP Compressor   |
| BRTH De-breath      | SAT Saturate             | REV Reverberação |

- Ligar abre o módulo, desligar fecha-o. Se um módulo já estiver ligado, o primeiro clique apenas abre a janela.
- **Alterar a ordem:** EQ, TAME, DES, CMP, BRTH e SAT podem ser arrastados {{para outra posição, tal como os inserts.}{para outra posição.}} Um asterisco azul indica que a ordem foi alterada. Clique com o botão direito \> Ordem padrão repõe-na. REPR e NR ficam fixos no início, REV fixo no fim. Estes botões têm um pequeno ponto.
- Um botão cinzento com a indicação «Só no Manual» só atua no modo Manual.

As faixas de reprodução (música, ambiente, som direto, etc.) têm a mesma grelha. Os nove módulos podem ser ligados em todas as faixas, também com as funções «Sem função» e «Pré-mistura IT». Em todas as faixas, SAT e REV só atuam no modo Manual. Nas faixas de reprodução, REPR contém apenas De-Click, sem De-Plosive.

A função determina que módulos estão ligados por predefinição no modo Assist:

- Com «Sem função» e «Pré-mistura IT», todos os módulos estão desligados. O AUTO MIX também não liga nenhum.
- **DES** só está ligado nas faixas de voz e de som direto; **BRTH**, só nas faixas de voz.
- O **de-esser** pode ser ligado em qualquer faixa. Fora da voz começa com ALLROUND, porque o SINGLE VOCAL só reage às sibilantes de uma voz ([secção 9.5](#k9-5)).
- **NR** está desligado em todas as faixas.

**Mudar a função:** quando uma faixa de reprodução recebe outra função, EQ, CMP e DES assumem no modo Assist a predefinição da nova função. Um botão que tenha sido mudado à mão fica como está. Ao passar de outra função para «Sem função» ou «Pré-mistura IT», EQ, TAME, DES e CMP são sempre desligados. No modo Manual, os botões ficam como estão quando a função muda. Quando uma faixa de reprodução passa a faixa de voz ou o contrário, os módulos começam com a predefinição nos dois modos; {{NR, REV, inserts e sends mantêm-se}{NR, REV e envios mantêm-se}}.

### 8.4 Grupos e saídas

Cada faixa, cada grupo e cada bus AUX tem uma saída. Um grupo reúne as faixas cuja saída aponta para ele. Um bus AUX é alimentado por envios ([secção 8.5](#k8-5)). Os grupos e os buses AUX têm o mesmo channel strip: fader, modo de automação, {{**S** e **M**, cinco posições de insert, envios,}{**S** e **M**, envios,}} saída, o campo **VCA** e uma grelha com **EQ**, **TAME**, **CMP** e **REV**, que só está ativa no modo Manual.

**VOICE e IT:** um projeto novo tem dois grupos. Em VOICE entram as faixas de voz, em IT todas as outras faixas, ou seja, a mistura de som internacional sem locutor. Ambos são grupos normais: podem ser reencaminhados e eliminados como qualquer outro. No modo Assist, o fader de VOICE está fixo (indicação **FIXED**).

**Escolher a saída de uma faixa:** no channel strip, clique no campo por baixo de **SAÍDA** ou escolha **Saída** no menu de contexto do cabeçalho da faixa. É possível escolher:

- **Master**
- qualquer grupo e qualquer bus AUX
- **Novo grupo** e **Novo AUX:** cria o bus e encaminha a faixa para lá
- **Sem saída:** a faixa não entra na mistura.

Os destinos que criariam um ciclo de realimentação ficam bloqueados e têm a indicação «(criaria um ciclo de realimentação)». Se a faixa clicada fizer parte de várias faixas marcadas, a escolha aplica-se a todas as marcadas. Assim, com **Novo grupo**, coloca várias faixas num novo grupo de uma só vez. As saídas só se alteram no modo Manual. No modo Assist, a primeira entrada, **Editar no Manual**, muda para o modo Manual. Cada alteração pode ser desfeita.

**Grupo dentro de grupo:** os grupos e os buses AUX também têm um campo por baixo de **SAÍDA**. Através dele, encaminha um grupo para outro grupo ou para um bus AUX. Um bus com **Sem saída** não soa.

**Função e saída:** uma faixa nova segue o grupo da sua função. Se alterar a função de uma faixa que ia para o grupo da função anterior, a saída passa para o grupo da nova função. Uma saída escolhida de outra forma mantém-se.

**S e M em grupos e buses AUX:** **M** silencia a saída e os envios do bus. **S** coloca o bus em solo. As faixas e os buses que entram nele continuam audíveis.

**Alterar nome e eliminar:** um clique no nome de um channel strip de grupo ou AUX abre um menu com **Alterar nome do grupo...** ou **Alterar nome do AUX...** e **Eliminar grupo** ou **Eliminar AUX**. Eliminar só é possível no modo Manual. O nome de VOICE e IT também pode ser alterado e os dois grupos podem ser eliminados da mesma forma. Se o bus ainda estiver em uso, uma pergunta de confirmação indica as saídas, os envios e os sidechains que apontam para ele. Depois de eliminado, essas saídas ficam em **Sem saída**. As faixas afetadas ficam, portanto, em silêncio até escolher uma nova saída. Os envios e os sidechains para o bus são removidos. Desfazer (Cmd+Z) repõe tudo, também um grupo VOICE ou IT eliminado. As faixas novas de uma função cujo grupo falte vão para o master.

Um projeto pode ter até 32 grupos e buses AUX próprios. VOICE e IT não contam para este limite.

### 8.5 Buses AUX e envios

Um envio desvia uma parte do sinal de uma faixa para um bus AUX, além da saída. Um exemplo típico é uma reverberação comum: várias faixas enviam uma parte para um bus AUX {{onde está a reverberação, como **REV** ou como plug-in.}{onde a reverberação **REV** está ligada.}}

**Criar um envio:** na área **SENDS**, clique numa posição vazia. O menu mostra os buses AUX e os seus próprios grupos, bem como **Novo AUX**. Um bus AUX novo chama-se «AUX 1», «AUX 2», etc., e vai para o master. Depois abre-se a janela do envio. Um envio novo começa em -inf, para que nada mude no som até o subir.

**Utilização na posição:** a posição mostra o destino e o nível. Um P à frente indica pré-fader. Arrastar para cima ou para baixo altera o nível. Abaixo de -60 dB o envio salta para -inf. {{Alt+clique coloca-o em 0 dB; um clique abre a janela do envio.}{Tocar abre a janela do envio.}}

| Elemento              | Função                                                                              |
|-----------------------|-------------------------------------------------------------------------------------|
| Nível                 | -inf a +12 dB, duplo clique coloca 0 dB                                             |
| Pan                   | Posição na imagem estéreo do destino, só se «Pan segue a faixa» estiver desligado   |
| Pré-fader             | Derivação antes do fader da faixa. Desligado na predefinição (depois do fader).     |
| Pan segue a faixa     | O envio adota o pan da faixa. Ligado na predefinição.                                |
| Silenciar envio       | Silencia o envio                                                                     |
| Destino...            | Escolher outro bus                                                                  |
| Remover envio         | Elimina o envio                                                                      |

Também um envio pré-fader fica em silêncio quando a faixa está silenciada. No modo Assist, a janela mostra os valores bloqueados, com o botão **Editar no Manual**. As alterações aos envios podem ser desfeitas.

**Envios em buses:** os grupos e os buses AUX também {{têm cinco posições de envio}{têm posições de envio}}. O destino pode ser qualquer outro grupo e qualquer outro bus AUX, também VOICE e IT.

### 8.6 Sidechain

Através de um sidechain, {{um plug-in ou uma banda de EQ reage}{uma banda de EQ reage}} a um sinal diferente do seu. Um exemplo: a música só recua quando há fala. A fonte é sempre o sinal que entra num bus AUX ou num grupo próprio. Um procedimento típico:

1.  Na faixa de voz, crie um envio com **Novo AUX** e suba-o.
2.  Coloque a saída do novo bus AUX em **Sem saída**. Assim não se ouve na mistura e serve apenas de fonte.
3.  {{No plug-in ou na banda de EQ}{Na banda de EQ}} da faixa de música, escolha este bus AUX como sidechain.

{{**Plug-ins:** na janela de um plug-in numa faixa, em cima, está a linha **Sidechain**. Aí escolhe **Sem sidechain** ou um bus. Se o plug-in não tiver entrada de sidechain, a escolha fica bloqueada. Os buses que criariam um ciclo de realimentação ficam bloqueados e têm a indicação «(criaria um ciclo de realimentação)». A escolha pode ser desfeita.

}{}}**Bandas de EQ:** as bells e as shelves do módulo EQ de uma faixa têm o botão **SC**. Este define o que o detetor da banda ouve: **Sinal próprio da banda** ou um bus. O sidechain atua em conjunto com **DYN** ([secção 9.3](#k9-3)). No menu **ANALYZER**, a entrada **SC** mostra o espetro do sidechain como linha tracejada na cor da banda, na mesma escala que o Threshold. **SC** só se define no modo Manual. Em grupos, buses AUX e master, o botão não existe.

Se um bus for eliminado, {{todos os plug-ins e bandas de EQ que o ouvem perdem o sidechain. Nas bandas de EQ, o **DYN** também se desliga.}{todas as bandas de EQ que o ouvem perdem o sidechain. O **DYN** também se desliga.}}

**Key de voz do AUTO MIX:** com os estilos de mistura **Reportagem / magazine**, **Podcast / conversa** e **Trailer / promo**, o AUTO MIX cria o bus AUX «Key de voz» sem saída se o projeto contiver música ou ambiente. Todas as faixas de voz e de som direto o alimentam através de um envio pré-fader a 0 dB. Nas faixas de música e de ambiente, o AUTO MIX coloca no módulo EQ quatro bells dinâmicas a 500 Hz, 1 kHz, 2 kHz e 4 kHz, que ouvem este bus. As bandas complementam o ducking na automação de volume ([secção 7.1](#k7-1)). Não recebem estas bandas as faixas de efeitos nem as faixas cuja automação conserva com **Manter as minhas**. No modo Assist, vê as bandas com um clique com o botão direito em **EQ** \> **Ver...**; no modo Manual pode alterá-las. Com outro estilo de mistura, o AUTO MIX seguinte remove as bandas. O bus AUX mantém-se até o eliminar.

### 8.7 VCA e links

**VCA:** um fader VCA altera o volume de vários channel strips em conjunto, mas não transporta áudio. O seu nível e a sua automação somam-se ao fader de cada membro. Os membros podem ser faixas, grupos e buses AUX.

- **Atribuir:** no channel strip, clique no campo **VCA** e escolha **Sem VCA**, um VCA existente ou **Novo VCA**. Um VCA novo chama-se «VCA 1», «VCA 2», etc. Um projeto tem até oito VCAs.
- **Channel strip VCA:** fica depois dos buses AUX e tem fader, **S**, **M** e modo de automação. Por cima do fader está o número de membros. **S** e **M** atuam sobre todos os membros. Com um clique com o botão direito escolhe **Alterar nome do VCA...** ou **Eliminar VCA**. Depois de eliminado, os membros soam sem a parte do VCA.
- **Os membros do VCA seguem o VCA:** esta entrada encontra-se no menu de contexto do mixer. Na predefinição está ligada. O fader de um membro mostra então a soma do seu próprio valor com o VCA, e movê-lo altera o seu próprio valor. Se a entrada estiver desligada, o fader fica no seu próprio valor e uma marca mostra a soma. No fim do curso do fader e com um VCA em -inf, isto aplica-se também com a entrada ligada.
- **Timeline:** na visualização Volume de um membro, uma linha azul com a indicação VCA mostra o que atua no fim: curva própria, valor do VCA e curva do VCA. Serve apenas de indicação. O que se edita é a curva própria.
- Se o grupo VOICE for membro de um VCA, o fader deste fica fixo no modo Assist, tal como o fader de VOICE.

**Links:** um link liga faixas para que volume, mute, solo e prontidão para gravação reajam em conjunto. No channel strip de uma faixa, clique no campo **LINK** e escolha **Sem Link**, um link existente ou **Novo Link**. Um link novo chama-se «Link 1», «Link 2», etc. Um projeto tem até 16 links. No submenu **Definições de ...** encontra **Link ativo**, **Associar volume**, **Associar mute**, **Associar solo**, **Associar gravação**, **Alterar nome do Link...** e **Eliminar Link**.

- Os faders movem-se de forma relativa: cada membro muda no mesmo valor em dB.
- {{Mantenha Control premido para suspender o link numa operação individual. }{}}**Suspender todos os Links (embraiagem)** desliga temporariamente todos os links. A embraiagem não é guardada.
- Os links atuam {{no mixer, no cabeçalho da faixa e na superfície MCU.}{no mixer e no cabeçalho da faixa.}} Uma faixa com proteção de gravação também não é armada através de um link.

### 8.8 Master

O master é a soma que é exportada.

- Fader do master com automação.
- **PRE-GAIN** (até 24 dB para cima ou para baixo) antes do fader. É aqui que o AUTO MIX coloca o seu equilíbrio de nível, para que o fader fique em 0 dB depois da mudança para o modo Manual. Arrastar altera o valor, Shift permite passos finos, o duplo clique coloca-o em 0.
- **EQ** e **CMP** (compressor de bus), só no modo Manual.
- **Indicadores de nível:** nível de pico esquerdo e direito e loudness em LUFS como valor momentâneo, de curto prazo e integrado. O valor grande LUFS I aparece a verde quando se desvia no máximo 1 LU do alvo, a laranja até 3 LU e a vermelho acima disso.
- **LRA**: a gama de loudness, ou seja, quanto a loudness varia ao longo do programa.
- Indicação **CLIP**: acende-se depois de uma sobrecarga. Um clique no channel strip repõe-na.
- **MONO** e **DIM** em baixo no channel strip do master: **MONO** reproduz a mistura nos altifalantes em mono (L+R), **DIM** baixa os altifalantes 20 dB. Ambos atuam só nos altifalantes, não na exportação nem nos indicadores de nível, e não são guardados.

{{O channel strip próprio **CUE** alimenta o percurso dos auscultadores (**AUSCULTADORES**) e tem uma posição de insert.

}{}}## 9 Os módulos de som

Cada um dos nove módulos de som tem uma janela própria. Todas as janelas têm a mesma estrutura, para que se oriente de imediato em qualquer módulo. A apresentação baseia-se nos mesmos valores com que a monitorização e a exportação calculam.

**Estrutura das janelas**

- **Cabeçalho:** à esquerda o botão de ligar/desligar, ao lado o nome do módulo e o nome da faixa. Segue-se o estado com um ponto colorido. À direita estão, consoante o módulo, o menu de presets, outros menus e **Voltar ao AUTO MIX**.
- **Gráfico:** mostra o que o módulo faz. A curva efetiva é clara, o que é medido (espetro, evolução do nível) aparece como área azul-violeta, a redução de nível a ciano. As bandas e as secções têm cores próprias. À direita do gráfico, muitos módulos têm indicadores de nível, por exemplo IN, OUT e GR.
- **Barra de chips** por baixo do gráfico: modos de funcionamento, botões de escuta e, em alguns módulos, um botão com um valor em dB que define a gama de visualização do gráfico. Uma linha de informação indica a latência e as propriedades fixas do módulo.
- **Barra de controlos:** os controlos em grupos com título, por exemplo LEVEL, TIME e OUTPUT.

As designações dos controlos, interruptores, separadores e grupos estão em inglês em todas as línguas. O estado, as legendas, as indicações e os menus aparecem na língua da app.

**Estado no cabeçalho**

- «Valores do AUTO MIX» (ponto azul)
- «Editado (difere do AUTO MIX)» (ponto laranja)
- «Ainda sem AUTO MIX - a mostrar a reprodução»
- «Ainda não analisado - grave um take ou execute o AUTO MIX»
- «Assist: só de leitura - edite no Manual»

**Voltar ao AUTO MIX** repõe os valores do automatismo. Este botão existe em EQ, COMP, DE-ESS, TAME e SATURATE.

**Utilização**

- Os controlos ajustam-se arrastando na vertical. Em EQ, COMP, DE-ESS, TAME e SATURATE, um clique sem arrastar abre um campo onde se escreve o valor.
- As janelas ficam à frente da janela principal, também durante a reprodução. O seu tamanho pode ser alterado; só a janela da reverberação tem tamanho fixo.
{{- Cmd+Z, Cmd+Shift+Z, Cmd+S e a barra de espaços também funcionam}{- Com um teclado ligado: Cmd+Z, Cmd+Shift+Z, Cmd+S e a barra de espaços também funcionam}} quando uma janela de módulo está em primeiro plano.

**No modo Assist**, clique com o botão direito no botão do channel strip \> **Ver...** abre o módulo bloqueado. Os controlos ficam escurecidos e mostram os valores com que a monitorização calcula. Por baixo do módulo aparece «Definido pelo **AUTO MIX**» e «Assist: só visualização». O botão **Editar no Manual** muda para o modo Manual e liberta o módulo. Para EQ e COMP em grupos e master, a indicação é «Grupos e master: atua só no modo Manual».

**Presets** (EQ, DE-ESS, TAME, SATURATE, REPAIR e REVERB): o botão mostra o nome do preset a que a definição corresponde. Depois de uma alteração aparece um asterisco a seguir. O menu contém os presets de fábrica por categorias, {{além de «Do utilizador», «Guardar preset...» e «Mostrar pasta de presets». Os presets próprios ficam em `~/Library/Application Support/voyzSESSION/Presets/`.}{além de «Do utilizador» e «Guardar preset...». Aí retira um preset próprio com **Eliminar preset**.}} No modo Assist não é possível carregar presets. O compressor tem um menu de presets próprio (ver [9.6](#k9-6)); NR e DE-BREATH não têm presets.

### 9.1 REPR: Restauro (de-click e de-plosive)

O de-click remove cliques e ruídos de estalos da boca; o de-plosive baixa as plosivas em P e B abaixo de 240 Hz. A janela chama-se REPAIR.

[[IMG:repr.png|O módulo REPAIR com de-click e de-plosive]]

O gráfico mostra em cima a faixa inteira e, por baixo, uma lupa em torno do cursor de reprodução. Os cliques encontrados aparecem como pontos por cima da forma de onda. A legenda distingue «Gravação» e «Removido pelo de-click» (ciano). A linha de informação indica a latência (0 ms) e o número de cliques reparados, também por minuto.

A barra de controlos tem dois grupos, cada um com um botão de ligar/desligar próprio no título: **DE-CLICK** e **DE-PLOSIVE**.

| Controlo       | Intervalo    | Predefinição | Função                                                                       |
|----------------|--------------|--------------|------------------------------------------------------------------------------|
| SENSITIVITY    | 0 a 10       | 4            | Quantos cliques são detetados; mais significa também cliques mais fracos     |
| FREQUENCY SKEW | -10 a +10    | 0            | Desloca a deteção e a reparação para frequências mais graves ou mais agudas  |
| CLICK WIDENING | 0 a 10 ms    | 4 ms         | Prolonga a reparação em torno de cada clique, para cliques com cauda         |

Um duplo clique repõe a predefinição de um controlo{{; com a tecla Shift premida, arrasta com precisão.}{.}} **CLICKS ONLY** reproduz apenas o que o de-click remove. Isto só atua na reprodução e nunca na exportação. O de-plosive trabalha em tempo real e sem latência com definições fixas. Só atua em faixas de voz.

O REPAIR não tem presets de fábrica; é possível guardar presets próprios. No modo Assist, o de-click não trabalha nas faixas de voz. O estado indica aí «Assist: ajuste fixo, ligar/desligar com REPR». No modo Manual, o de-click e o de-plosive ligam-se no módulo.

### 9.2 NR: Redução de ruído

O NR remove ruídos de fundo constantes, como ventoinhas, zumbido ou ruído da sala. Uma rede neuronal separa a voz do ruído.

[[IMG:nr-2.png|O módulo NR com o controlo AMOUNT]]

O botão de ligar/desligar fica, como em todos os módulos, à esquerda no cabeçalho. O estado indica «Ativo em tempo real na reprodução e na exportação», «NR desligado - ligue-o no canto superior esquerdo», «Sem NR ao monitorizar a entrada (faixa armada)» ou «Inicia com a reprodução».

Durante a reprodução, o gráfico mostra o espetro: a entrada como linha, a saída como área e o que foi removido a ciano. Sem reprodução, aparece «Inicie a reprodução para ver os níveis».

O grupo **REDUCTION** tem um único controlo, **AMOUNT** (0 a 100, predefinição 100). Um duplo clique coloca-o em 100{{; com a tecla Shift premida, arrasta com precisão.}{.}} A alteração atua de imediato na monitorização.

O NR está disponível em todas as faixas, nas faixas de voz e em todas as faixas de reprodução. Está desligado na predefinição, e o AUTO MIX também não o liga. No modo Assist, o botão NR apenas liga e desliga; no modo Manual abre o módulo.

### 9.3 EQ: Equalizador

O EQ altera o som de uma faixa, por exemplo para tornar uma voz mais brilhante ou mais quente, ou para baixar frequências ressonantes.

[[IMG:eq.png|O módulo EQ com analisador, bandas e controlos de dinâmica]]

No cabeçalho, além dos elementos habituais, estão o menu de presets e o botão **ANALYZER**. Por baixo do gráfico há nove botões de banda com frequência e ganho: Low cut (passa-alto, 20 Hz a 1 kHz, 12 dB/oct), Bell 1 a Bell 5, High shelf, High cut (passa-baixo, 1 a 20 kHz, 12 dB/oct, desligado na predefinição) e Air (shelf, 8 kHz, desligado na predefinição). Um «D» no botão de banda indica uma banda dinâmica, um «S» uma banda em solo. Os pontos de banda podem ser arrastados no gráfico.{{ A roda do rato sobre um ponto altera o fator de qualidade.}{}} O gráfico desenha cada curva de banda a traço fino e a curva total a claro. À direita, IN e OUT mostram o nível antes e depois do EQ.

A barra de controlos aplica-se à banda escolhida. Grupo **BAND**:

| Controlo  | Intervalo                                                  |
|-----------|------------------------------------------------------------|
| FREQ (Hz) | Frequência em Hz                                           |
| GAIN (dB) | -18 a +18 dB                                               |
| Q         | Bells 0,15 a 14, shelves 0,1 a 10, cortes 0,3 a 4          |

Acrescem o botão de ligar/desligar da banda e **SOLO**. {{SOLO (ou Alt+clique num ponto de banda, enquanto premido) reproduz}{SOLO reproduz}} apenas a gama de frequências dessa banda. Isto também funciona no modo Assist e nunca afeta a exportação.

Grupo **DYNAMICS**: as bells e as shelves podem ser tornadas dinâmicas com **DYN**. A banda reage então ao nível e baixa uma frequência, por exemplo, só quando ela fica demasiado alta. Controlos: **RANGE** (-24 a +24 dB), **THRESHOLD** (-80 a 0 dB), **ATTACK** (0,1 a 500 ms), **RELEASE** (5 ms a 5 s). Com **AUTO**, o tempo de release adapta-se ao material e o controlo RELEASE fica em repouso.

**Sidechain:** com **SC**, a banda dinâmica ouve um bus AUX em vez do seu próprio sinal. O menu oferece «Sinal próprio da banda» e os buses AUX existentes. Um bus que criaria um ciclo de realimentação fica bloqueado e tem a indicação «(criaria um ciclo de realimentação)». Sem bus AUX, aparece «Nenhum bus AUX». O SC atua em conjunto com DYN. A linha ao lado dos controlos indica então, por exemplo, «O detetor ouve ... (sidechain)». No analisador, o nível do sidechain aparece como linha tracejada na cor da banda, com a indicação SC. O sidechain existe nas faixas, não nos grupos nem no master. Como criar um bus AUX {{está explicado no capítulo 8.}{está explicado na [secção 8.5](#k8-5).}}

**Analisador:** mostra níveis de banda em sextos de oitava. O menu **ANALYZER** oferece:

- Visualização: **POST** (depois do EQ), **PRE+POST** (antes do EQ como linha, depois do EQ como área, realce claro, atenuação a ciano), **OFF** e **SC** (linha do sidechain).
- Resolução: Baixa (1024) a Máxima (8192).
- Velocidade: Muito lento a Muito rápido.
- Gama: 60, 90 ou 120 dB.
- Tilt: OFF, 3.0 ou 4.5 dB/oct.
- Freeze (manter picos). Um traço azul no botão indica que o Freeze está ligado.

A legenda em baixo à esquerda no gráfico indica o que está a ser mostrado.

### 9.4 TAME: Ressonância

O TAME deteta tons isolados incómodos, cortantes ou ressonantes e baixa-os apenas no momento em que surgem.

[[IMG:tame.png|O módulo TAME (ressonância)]]

O gráfico mostra o espetro de entrada como área (eixo de frequências em cima). A redução corta a área de cima para baixo como vales, por baixo da linha zero. **MAX CUT** é aí uma linha tracejada que pode ser arrastada pela pega à esquerda. «MAX» indica a redução máxima. No cabeçalho, dois botões de seta à esquerda no campo de presets percorrem os presets.

**Bandas de sensibilidade:** com até oito bandas, determina em que gamas de frequência o TAME trabalha com mais ou menos intensidade. Formas: Low cut, Low shelf, Bell, Band pass, Band reject, Tilt, High shelf, High cut.

- Um duplo clique numa zona livre cria uma banda (na margem esquerda Low cut, na direita High cut, caso contrário Bell). Um duplo clique num ponto de banda liga ou desliga a banda.
- Clique com o botão direito numa zona livre: «Adicionar ...» com a forma. Clique com o botão direito num ponto de banda: escolher a forma, «Bypass da banda» ou «Ativar banda», «Eliminar banda».
- Para a banda escolhida aparece no gráfico um painel de banda: ligar/desligar, as oito formas, **FREQ**, **DEPTH** e, consoante a forma, **Q** ou **SLOPE**, além de um caixote do lixo.{{ A roda do rato sobre um ponto altera Q ou SLOPE.}{}}

| Controlo         | Intervalo        | Função                                                                    |
|------------------|------------------|---------------------------------------------------------------------------|
| DEPTH            | 0 a 10           | Intensidade da redução                                                    |
| DETAIL           | 0 a 10           | Quão finamente os tons isolados são separados                             |
| ATTACK, RELEASE  | 0 a 10           | Tempo de resposta e de recuperação                                        |
| TILT, LO e HI    | 0,1 a 10         | DETAIL, ATTACK e RELEASE separados para frequências graves e agudas       |
| MAX CUT          | OFF a 24 dB      | Redução máxima                                                            |
| WET TRIM         | -18 a +18 dB     | Nível do sinal processado                                                 |
| MIX              | 0 a 100          | Proporção do sinal processado                                             |
| OUT              | -18 a +18 dB     | Nível de saída                                                            |

Os grupos chamam-se AMOUNT (DEPTH, DETAIL), TIME (ATTACK, RELEASE), TILT, SCALE (MAX CUT, WET TRIM) e OUTPUT (MIX, OUT).

Barra de chips: **SOFT** / **HARD** (modo de trabalho suave ou forte), **BYPASS** (como o botão de ligar/desligar), **DELTA** (reproduz apenas o que foi removido), **LOW LATENCY** e a gama de visualização. A linha de informação indica a latência. Sem LOW LATENCY pode aparecer aí a indicação «baixa latência enquanto a faixa é monitorizada».

Há 15 presets de fábrica nas categorias Geral, Fala, Mistura e Música, por exemplo «Voz - ponto de partida».

### 9.5 DES: De-esser

O de-esser suaviza os sons agudos de S, CH e Z sem deixar a voz abafada. A janela chama-se DE-ESS.

[[IMG:deesser.png|O módulo DE-ESS]]

Na barra de chips por baixo do gráfico estão os comutadores **SINGLE VOCAL** / **ALLROUND** (voz única ou material misturado) e **WIDE** / **SPLIT** (baixar o sinal inteiro ou só a gama de frequências agressiva).

O gráfico tem duas partes. À esquerda, **DETECTOR BAND** mostra a gama de frequências a que o de-esser reage (com SPLIT: DETECTOR BAND - SPLIT REDUCTION). Os limites podem ser arrastados aí. À direita está a evolução do nível: nível do detetor como área, entrada como linha, redução a ciano. O Threshold é uma linha que pode ser arrastada. Mais à direita, DET e GR mostram o nível do detetor e a redução.

| Controlo  | Intervalo                  | Função                                |
|-----------|----------------------------|---------------------------------------|
| THRESHOLD | -INF a 0 dB                | Limiar de atuação                     |
| RANGE     | 0 a 24 dB                  | Redução máxima                        |
| HIGH-PASS | 2 a 20 kHz                 | Limite inferior da banda do detetor   |
| LOW-PASS  | 2 a 20 kHz                 | Limite superior da banda do detetor   |
| LOOKAHEAD | 0 a 15 ms, ON ou OFF       | Atua já pouco antes do som de S       |

Os grupos chamam-se LEVEL, DETECTOR e TIME. **TRIGGER** e **REMOVED**, em cima no gráfico da esquerda, reproduzem o sinal a que o de-esser reage ou o que foi removido. Durante a escuta, a indicação correspondente aparece no gráfico. A linha de informação indica a latência em vigor. No modo Assist, o RANGE orienta-se pela voz medida nas faixas de voz e de som direto; em todas as outras faixas, o RANGE está fixo em 2 dB. Por predefinição, o de-esser só está ligado nesse modo nas faixas de voz e de som direto. Há oito presets de fábrica nas categorias Voz e Mistura, por exemplo «Voz masculina - banda larga».

### 9.6 CMP: Compressor

O compressor equilibra as passagens altas e baixas, para que a voz soe uniforme e presente. A janela chama-se COMP.

[[IMG:comp.png|O módulo do compressor com curva característica e histórico de nível]]

Na barra de chips por baixo do gráfico escolhe o modo de trabalho: **SMOOTH** (suave, orientado para a média), **CLEAN** (orientado para picos, para fala) ou **BUS** (orientado para picos, estéreo acoplado, para grupos e master). A linha de informação ao lado descreve o que está fixo no modo escolhido.

O gráfico mostra à esquerda a curva característica (TRANSFER CURVE). À direita corre a evolução do nível: entrada como área, saída como linha, redução de ganho a ciano. O Threshold é uma linha com o seu valor e pode ser arrastado no gráfico. À direita, IN, OUT e GR mostram os níveis.

| Controlo  | Intervalo                  | Função                             |
|-----------|----------------------------|------------------------------------|
| THRESHOLD | -60 a 0 dB                 | Nível a partir do qual há compressão |
| RATIO     | 1:1 a 100:1                | Intensidade da compressão          |
| KNEE      | 0 a 24 dB                  | Atuação suave ou dura              |
| RANGE     | 0 a 60 dB (60 = OFF)       | Redução de ganho máxima            |
| ATTACK    | 0,1 a 250 ms               | Tempo de resposta                  |
| RELEASE   | 5 ms a 2,5 s, AUTO         | Tempo de recuperação               |
| HOLD      | 0 a 500 ms                 | Tempo de retenção antes da recuperação |
| MAKEUP    | -12 a +24 dB, AUTO         | Compensa a redução de ganho        |
| MIX       | 0 a 100 %                  | Proporção do sinal comprimido      |

Os grupos chamam-se LEVEL, TIME e OUTPUT. HOLD e RANGE só atuam em CLEAN e BUS. Em SMOOTH não mostram valor. **AUTO** por baixo de RELEASE adapta o tempo de recuperação ao material. Em SMOOTH varia entre 0,75 e 1,5 vezes o valor definido; as extremidades da escala do controlo mostram esta gama. **AUTO** por baixo de MAKEUP existe em CLEAN e BUS. O botão mostra a compensação em dB.

O botão de presets no cabeçalho indica o preset a que a definição corresponde. Se tiver um asterisco a seguir, o Ratio e o Threshold foram medidos a partir da voz. Um preset define o modo de trabalho, o Ratio, o Knee, os tempos e o Mix, mas não o Threshold nem o Makeup. Presets de fábrica para faixas: Fala - broadcast, Fala - suave, Música - glue de bus, Música - fundo denso, Ambiente - pad, Efeitos - conter picos. Para grupos e master: Master - glue, Master - densidade, Master - controlo de picos, Grupo - diálogo, Grupo - música. «Valores do AUTO MIX» repõe a definição da automação.

### 9.7 BRTH: De-breath

O de-breath baixa os ruídos de respiração entre as frases sem alterar a fala. As respirações são detetadas pelo som, não apenas pelo volume. A janela chama-se DE-BREATH.

[[IMG:debreath-2.png|O módulo DE-BREATH com vista geral e lupa]]

O gráfico mostra em cima a faixa inteira e, por baixo, uma lupa em torno do cursor de reprodução com a forma de onda antes e depois do processamento. A legenda distingue «Gravação», «Atenuado» e «Incerto».

- Um clique numa respiração detetada retira-a do processamento; um novo clique volta a incluí-la.
- Um clique numa respiração incerta baixa-a.
{{- Com a tecla Alt premida, arrasta sobre uma respiração e marca-a à mão.

Quando o rato passa sobre uma respiração, uma indicação mostra o seu estado e o que um clique faz.}{- Com um teclado ligado: mantenha Alt premido e arraste sobre uma respiração para a marcar à mão.}}

Barra de chips: a sensibilidade avança a cada clique: **NORMAL**, **THOROUGH** (apanha também respirações curtas e fracas), **CAREFUL** (só baixa respirações inequívocas). No modo Assist fica fixa em NORMAL. **BREATHS ONLY** reproduz apenas as respirações, só na monitorização e nunca na exportação. A linha de informação indica a latência (0 ms) e, por exemplo, «Respirações encontradas: 12, 2 à mão, 1 incertas».

No grupo **REDUCTION**, **RANGE** define quanto cada respiração detetada é baixada (0 a 24 dB, predefinição 12 dB). Um duplo clique no controlo abre um campo de introdução. O grupo **HELP** resume a utilização.

O de-breath atua onde o BRTH está na cadeia (padrão: depois do compressor). Atua na reprodução e na exportação, mas não durante a gravação. O botão BRTH existe em todas as faixas. No modo Assist, liga e desliga o de-breath; por predefinição, está ligado nas faixas de voz e desligado nas faixas de reprodução.

### 9.8 SAT: Saturate

O Saturate acrescenta uma saturação como a que é produzida por uma válvula ou por uma fita magnética. O módulo só atua no modo Manual e está desligado na predefinição. A janela chama-se SATURATE.

[[IMG:sat-2.png|O módulo SATURATE com curva característica e espetro]]

Na barra de chips por baixo do gráfico escolhe **TUBE** ou **TAPE**, cada um combinável com **WARM**. O gráfico mostra à esquerda a curva característica (TRANSFER CURVE) e à direita o espetro, a entrada (IN) como linha e a saída (OUT) como área. À direita, IN e OUT mostram o nível de pico. Acima de 0 dBFS, a indicação fica vermelha.

| Controlo | Intervalo      | Função                           |
|----------|----------------|----------------------------------|
| DRIVE    | 0 a 100        | Intensidade da saturação         |
| MIX      | 0 a 100        | Proporção do sinal saturado      |
| OUTPUT   | -24 a +24 dB   | Nível de saída                   |

Os grupos chamam-se AMOUNT (DRIVE, MIX) e OUTPUT. Por baixo de DRIVE indica-se quanto o nível muda com um sinal fraco, por exemplo «Nível +1.5 dB». A linha de informação indica a latência. Há nove presets de fábrica nas categorias Geral, Válvula, Fita e Warm, por exemplo «Limpo» ou «Válvula - coloração suave».

### 9.9 REV: Reverberação

A reverberação coloca uma voz numa sala, desde a pequena cabine de locução até ao grande salão. Só atua no modo Manual e é o último elo da cadeia. Uma faixa de voz passa a estéreo a partir da reverberação, e a cauda de reverberação está incluída na exportação. A janela chama-se REVERB.

[[IMG:rev-2.png|O módulo de reverberação (REVERB)]]

No cabeçalho estão o botão de ligar/desligar (como o botão REV no channel strip), o menu de presets e **Guardar**. Guardar grava a definição atual como preset próprio.

O gráfico mostra o espetro da saída e as curvas das bandas. Com os separadores **DECAY TIME** e **POST EQ** escolhe que bandas edita. Um clique no gráfico cria uma banda. Cada separador tem até seis bandas. Uma banda tem ligar/desligar, forma, **FREQ**, **Q** e

- em DECAY TIME, **RATE**: altera o tempo de reverberação nesta gama de frequências (formas Bell, Low Shelf, High Shelf, Notch);
- em POST EQ, **GAIN** e a inclinação: altera o som da reverberação (formas Bell, Low Shelf, Low Cut, High Shelf, High Cut).

| Controlo       | Intervalo      | Predefinição | Função                                    |
|----------------|----------------|--------------|-------------------------------------------|
| DISTANCE       | 0 a 100 %      | 50 %         | Distância percebida da voz                |
| BRIGHTNESS     | 0 a 100 %      | 50 %         | Brilhante ou escuro                       |
| CHARACTER      | 0 a 100 %      | 30 %         | Timbre da sala                            |
| SPACE          | 0,2 a 10 s     | 2,5 s        | Tempo de reverberação, tamanho da sala    |
| DECAY RATE     | 50 a 200 %     | 100 %        | Velocidade do decaimento                  |
| STEREO WIDTH   | 0 a 120 %      | 70 %         | Largura estéreo                           |
| MIX            | 0 a 100 %      | 30 %         | Proporção da reverberação                 |
| PREDELAY       | 0 a 500 ms     | 0 ms         | Intervalo entre a voz e a reverberação    |

Os grupos chamam-se ROOM (DISTANCE, BRIGHTNESS, CHARACTER), DECAY (SPACE, DECAY RATE) e OUTPUT (STEREO WIDTH, MIX). Em baixo estão INPUT e OUTPUT (-60 a +12 dB), cada um com um PAN. Há 29 presets de fábrica nos grupos Ambience, Small, Medium, Large, Very Large e Voice, por exemplo Vocal Booth, Narrator Polish e Radio Studio.

{{## 10 Plug-ins e slots de insert

Nos slots de insert carrega plug-ins de outros fabricantes nos formatos Audio Unit (AU, também AUv3) e VST3. Os instrumentos não são apresentados. Os plug-ins só estão ativos no modo Manual. No modo Assist, os slots são visíveis, mas não têm efeito.

Cada faixa, cada grupo, cada bus AUX e o master têm cinco slots cada; o channel strip CUE tem um. Os plug-ins trabalham pela ordem de cima para baixo e vêm a seguir aos módulos integrados.

### 10.1 Inserir um plug-in

1.  Clique num slot vazio. A seleção abre-se, ordenada por fabricante.
2.  Escolha o plug-in. A janela do plug-in abre-se de imediato.

### 10.2 Operação no slot

| Operação                              | Função                                                                    |
|---------------------------------------|---------------------------------------------------------------------------|
| Clique no nome                        | Abrir a janela do plug-in                                                 |
| Símbolo lig./desl. ou Cmd+clique      | Bypass (contornar o plug-in)                                              |
| x ao passar com o rato                | Remover o plug-in (Cmd+Z repõe-no)                                        |
| Clique com o botão direito            | Menu com Abrir editor, Bypass, Remover e Voltar a analisar plug-ins...     |

O botão **BYP**, à direita no título **INSERTS** do channel strip de uma faixa, contorna todos os plug-ins de uma vez ([secção 8.2](#k8-2)). Os plug-ins nas faixas podem ouvir um sidechain ([secção 8.6](#k8-6)).

Quando uma janela de plug-in está em primeiro plano, a app continua a passar a barra de espaços (Play/Stop), a tecla R (gravação) e Home ao transporte.

### 10.3 Lista de plug-ins e nova análise

No arranque, a app verifica os plug-ins instalados. Cada plug-in é testado num processo auxiliar próprio. Se um plug-in falhar, vai para uma lista de bloqueio e não põe a app em risco. Depois de instalar novos plug-ins ou de uma atualização de plug-ins, escolha no menu do slot **Voltar a analisar plug-ins...**. Nesse processo, a lista de bloqueio também é esvaziada, e os plug-ins que já não existem desaparecem da lista.

O atraso (latência) dos plug-ins é compensado automaticamente, também nos grupos, nos buses AUX e no master e em todos os caminhos formados pelas saídas e pelos envios.

}{}}## 11 Automação

A automação grava os movimentos dos controlos e reprodu-los em cada reprodução. Assim, por exemplo, um ponto fica automaticamente mais baixo e outro mais alto. A automação está disponível no modo Manual. No modo Assist, o botão AUTO aparece a cinzento.

### 11.1 Parâmetros automatizáveis

- Volume (fader) em faixas, grupos, buses AUX, VCAs e master
- Pan
- Mute
{{- **Parâmetros de plug-ins:** qualquer controlo de um plug-in que mova durante a gravação da automação, tanto em faixas como em grupos, buses AUX e master

O channel strip CUE não tem automação.
}{}}
### 11.2 Modos de automação

O modo escolhe-se através do botão de automação no channel strip. Os nomes e o comportamento correspondem aos das DAWs habituais:

| Modo             | Cor           | Comportamento                                                                                                                              |
|------------------|---------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| READ             | cinzento      | Reproduz a curva. O fader pode mesmo assim ser movido; uma marca mostra o valor da automação.                                              |
| TOUCH            | azul-claro    | Só escreve enquanto o controlo é tocado. Depois de o largar, regressa à curva existente em 0,25 segundos.                                 |
| LATCH            | azul-escuro   | Escreve a partir do primeiro toque e mantém o último valor até STOP.                                                                       |
| WRITE            | vermelho      | Escreve continuamente a partir de PLAY, mesmo sem toque. Depois de uma passagem, a faixa muda automaticamente para TOUCH.                   |
| TRIM (adicional) | amarelo       | Não escreve valores absolutos, mas uma correção da curva existente, por exemplo um ducking inteiro 2 dB mais baixo.                         |

Automação de mute: em **TOUCH**, o botão Mute funciona como um botão momentâneo e silencia enquanto estiver premido. Em **WRITE** escreve-se a partir do início, em **LATCH** até STOP.

### 11.3 Automação na timeline

No cabeçalho da faixa alterna a visualização entre Forma de onda e Volume.{{ Alt+clique alterna todas as faixas.}{}} Na visualização Volume vê a curva e pode {{criar, deslocar e eliminar pontos (selecionar e premir Delete).}{criar e deslocar pontos e eliminá-los com um duplo toque.}} O ducking do AUTO MIX também está visível aqui como curva.

Os grupos, os buses AUX e o master podem mostrar, por baixo das faixas, uma pista própria cada um. Por predefinição, estas pistas estão ocultas. O botão **BUS**, por cima dos cabeçalhos das faixas, abre um menu onde mostra ou oculta cada pista individualmente. A escolha é guardada no projeto. No modo Manual, {{edita na pista a curva de volume ou, através de **Escolher parâmetro ...**, um parâmetro de um plug-in no bus.}{edita na pista a curva de volume.}} No modo Assist, a pista mostra apenas a curva de volume. Um asterisco a seguir ao nome indica que o bus tem automação. Uma pista oculta continua a atuar. **Mostrar tudo** mostra todas.

Os modos de automação são guardados com o projeto.

## 12 Exportação

Com **EXPORT** na barra de transporte, cria os ficheiros de entrega: {{a mistura final, se quiser a voz como ficheiro próprio, o vídeo com o som novo ou um MXF para emissão.}{a mistura final e, se quiser, a voz como ficheiro próprio ou o vídeo com o som novo.}} Todos os ficheiros vão para uma pasta de entrega própria; os ficheiros existentes não são substituídos.

### 12.1 Processo

1.  No modo Assist, executar o **AUTO MIX** ([capítulo 7](#k7)); no modo Manual, concluir a mistura.
{{2.  Premir **EXPORT**. A janela de exportação abre-se.}{2.  Tocar em **EXPORT**. A janela de exportação abre-se. Sem subscrição, abre-se a página **Subscrição**; aí exporta as faixas editadas sem processamento ([secção 1.4](#k1-4)).}}
3.  No campo **Nome**, introduzir um nome para a entrega. Se ficar vazio, é usado o nome do projeto. Por baixo, a linha «Pasta e ficheiros:» mostra como se vão chamar a pasta de entrega e os ficheiros.
4.  Escolher que ficheiros devem ser criados ([secções 12.2](#k12-2), [12.4](#k12-4) e [12.8](#k12-8)). Se só uma parte do projeto deve ser entregue, assinale a caixa no grupo **INTERVALO** ([secção 12.7](#k12-7)).
5.  {{Clicar em **EXPORT** ou premir Return.}{Tocar em **EXPORT**.}} Se **Destino** estiver em «Perguntar em cada exportação», escolhe agora a pasta de destino; caso contrário, a app grava diretamente no destino escolhido.

Em vez de exportar de imediato, pode juntar várias exportações com **Adicionar à fila** e executá-las umas a seguir às outras ([secção 12.9](#k12-9)).

A janela de exportação está organizada em grupos: **NOME E DESTINO**, **INTERVALO**, **VÍDEO**, **ÁUDIO**, **PARA OUTROS PROGRAMAS** e **LOUDNESS**. Se uma caixa estiver bloqueada, o motivo aparece ao lado, por exemplo {{«Sem vídeo no projeto», «Intervalo definido - apenas áudio» ou «Apenas com uma fonte MXF».}{«Sem vídeo no projeto» ou «Intervalo definido - apenas áudio».}}

{{**Destino:** na linha **Destino** da janela de exportação, escolhe «Perguntar em cada exportação», um dos destinos usados recentemente ou **Escolher pasta...**, por exemplo uma pasta num servidor. O destino é guardado no projeto e, por isso, também nos modelos. Se não estiver acessível na exportação, por exemplo porque a unidade do servidor não está ligada, ou se faltarem permissões de escrita, a exportação é cancelada com uma mensagem, em vez de guardar os ficheiros noutro local. A janela mostra então «Destino inacessível - o servidor está ligado?».

}{**Destino:** na linha **Destino** da janela de exportação, escolhe «Perguntar em cada exportação» ou **Escolher pasta...**, por exemplo uma pasta na iCloud Drive, numa pen USB ou na pasta da app. A app memoriza a pasta mesmo depois de reiniciada. Se já não estiver acessível, por exemplo porque falta a pen USB, a janela indica-o; ligue-a ou volte a escolher a pasta. O destino é guardado no projeto.

}}Na pasta de destino é criada uma subpasta com o nome da entrega. Os ficheiros chamam-se, por exemplo, `Beitrag_2026-11-19_v1_mix.wav` e `Beitrag_2026-11-19_v1_voice.wav`. A cada nova exportação, o número de versão aumenta (v2, v3, etc.).

### 12.2 Áudio

| Linha                                           | Conteúdo                                                                                                       | Predefinição       |
|-------------------------------------------------|----------------------------------------------------------------------------------------------------------------|--------------------|
| Mistura de áudio                                | Mistura final (estéreo ou mono)                                                                                        | ligado, WAV 24 bits |
| Stem de voz                                     | Só a voz ou as vozes, por exemplo para uma nova mistura posterior                                              | desligado          |
| Cada faixa em separado (um ficheiro por faixa, antes de grupos e master) | Um ficheiro por faixa com o fader, o pan e a automação da faixa, mas sem grupos, master e normalização. Formato como no stem de voz | desligado |

{{Formatos disponíveis: WAV, AIFF, AAC (.m4a), MP3, MP2 (.mp2), MP2 (.wav), FLAC e Opus.}{Formatos disponíveis: WAV, AIFF, AAC (.m4a) e FLAC. MP3, MP2 e Opus só são escritos pela versão para Mac; para isso, passe o projeto para o Mac ([secção 15.9](#k15-9)).}}

| Definição                          | Opções                                          | Restrição                                             |
|------------------------------------|-------------------------------------------------|-------------------------------------------------------|
| Frequência de amostragem           | Projeto, 44,1, 48, 88,2 ou 96 kHz               | {{MP2 e MP3 no máximo 48 kHz, Opus sempre 48 kHz}{}}        |
| Profundidade de bits (WAV, AIFF, FLAC) | 16 bits com dither, 24 bits, 32 bits float  | FLAC no máximo 24 bits                                |
{{| Taxa de bits (MP3, AAC, MP2, Opus) }{| Taxa de bits (AAC)                 }}| 128, 192, 256 ou 320 kbit/s                     | {{384 kbit/s só em MP2}{Mono no máximo 256 kbit/s}}                                  |

**Mono:** na linha **Mistura de áudio**, escolhe-se **Stereo** ou **Mono** à direita do formato. O ficheiro mono tem um só canal e contém a média dos canais esquerdo e direito da mistura final. O que está ao centro, como a voz, soa tão alto em duas colunas como na mistura estéreo. Um medidor que meça só o ficheiro indica menos 3 LU do que o alvo. A mensagem após a exportação refere-o. As partes estéreo largas perdem nível em mono. A partir de uma diferença de 1 LU, a app indica quanto mais baixa é a mistura mono do que a estéreo.{{ Em mono as taxas de bits são menores: MP2 no máximo 192 kbit/s, AAC e Opus no máximo 256 kbit/s. Segundo os seus próprios requisitos, o Apple Podcasts só aceita ficheiros mono em MP3.}{}}

Os ficheiros WAV recebem uma marca temporal conforme a norma BWF, a partir do timecode inicial do projeto.

**Cada faixa em separado:** os ficheiros ficam na mesma pasta de entrega e têm o número e o nome da faixa, por exemplo `Beitrag_2026-12-04_v1_01_Sprecher.wav`. Todos os ficheiros têm a mesma duração e começam no início da timeline. Por isso podem ser alinhados uns por baixo dos outros diretamente noutro programa. Os ficheiros das faixas não são limitados. Se uma faixa passar de 0 dBFS, a app indica, depois da exportação, que há ficheiros de faixa com clipping. Nesse caso, escolha no stem de voz WAV com 32 bits float.

{{A lista de edição para outras DAWs está no grupo **PARA OUTROS PROGRAMAS** ([secção 12.8](#k12-8)).}{O relatório de música está no grupo **PARA OUTROS PROGRAMAS** ([secção 12.8](#k12-8)).}}

### 12.3 Normalizar

A opção «Normalizar para -23 LUFS (...)» leva o ficheiro até à loudness alvo do perfil e limita os picos com um limitador de true peak. O valor na legenda depende do perfil. Com o perfil Studio 0 dB, normaliza-se em vez disso para um nível de pico de 0 dBTP.

- No modo Assist, o AUTO MIX já normaliza. A exportação produz a mistura final.
- No modo Manual, só se normaliza quando a opção está assinalada. Uma linha na janela indica quanto o ficheiro se desvia então da sua monitorização.
- A opção vale apenas para a exportação atual.
- Além disso, pode escolher «Limitar a gama de loudness (LRA em 6 LU, multibanda)». Esta opção reduz grandes variações de volume.

{{### 12.4 Vídeo e MXF

No grupo **VÍDEO** escolhe **Vídeo (MOV/MP4)** ou **MXF (broadcast)**. Está ativa a opção que corresponde ao vídeo carregado. A imagem é mantida sem alterações e o som novo é inserido. Se estiver escolhido um intervalo ([secção 12.7](#k12-7)), as duas opções ficam bloqueadas. A incorporação do vídeo pode ser interrompida com **Cancelar** na janela de progresso: o ficheiro de vídeo iniciado é removido e os ficheiros de áudio já escritos mantêm-se.

No MXF há definições adicionais:

- **Perfil de entrega:** EBU R128, US ATSC - IT 8, Stereo, DE ARD/ZDF - HDF01a, JP ARIB - RDD9, FR CST - AS-10. Se a normalização estiver ligada ([secção 12.3](#k12-3)), na exportação MXF o perfil de loudness segue o perfil de entrega. A janela mostra então «O perfil de loudness segue o perfil de entrega: ...», e a linha da normalização já indica o novo alvo. A app altera o perfil de loudness do projeto na exportação em conformidade e menciona a alteração no aviso após a exportação. Com Desfazer, reverte a alteração. O nível dos takes, as linhas do AUTO MIX e o nível das regiões não se alteram.
- **Número de faixas:** 8 ou 16 faixas de áudio. Os perfis de entrega JP ARIB - RDD9 e FR CST - AS-10 só permitem 8 faixas de áudio. Com eles, a app muda para 8 e avisa.
- Predefinição para as faixas de áudio, por exemplo «Mistura 1+2, voz 7+8». Em «Os meus presets» ficam as atribuições que guardou.
- **Atribuição de faixas:** para cada faixa (T1 a T8 ou T16) define o que está nela (mistura L ou R, voz, silêncio ou um canal da fonte). O rótulo de uma faixa é apenas um nome e não altera o seu conteúdo.

Com **Guardar atribuição como preset...** na lista de predefinições, guarda a atribuição atual com um nome. São guardados o número de faixas e o conteúdo e o rótulo de cada faixa.

Ao lado do MXF é criada automaticamente uma folha de atribuição (`<Nome>_tracks.txt`) que descreve a atribuição real das faixas.

}{### 12.4 Vídeo

No grupo **VÍDEO** escolhe **Vídeo (MOV/MP4)**. A imagem é mantida sem alterações e o som novo é inserido. Se estiver escolhido um intervalo ([secção 12.7](#k12-7)), a opção fica bloqueada. A incorporação do vídeo pode ser interrompida com **Cancelar** na janela de progresso: o ficheiro de vídeo iniciado é removido e os ficheiros de áudio já escritos mantêm-se. Só a versão para Mac escreve um MXF para emissão.

}}### 12.5 Podcast: capítulos e dados do episódio

Para começar um novo podcast, escolha **FICHEIRO** \> **Novo a partir de modelo** \> **Podcast (4 faixas, -16 LUFS)**. O projeto fica com quatro faixas, uma para voz, uma para som direto, uma para ambiente e uma para música, além do perfil de loudness Podcast e do estilo de mistura Podcast / conversa. O editor de guião está visível; o vídeo e o prompter estão ocultos.

1.  Colocar o cursor de reprodução no início do capítulo e escolher **Definir capítulo no cursor de reprodução** no menu **MARKER**, por baixo da timeline{{ (Cmd+Shift+Return)}{}}. Também funciona durante a reprodução.
2.  Introduzir o título: o capítulo aparece como um marcador de página violeta na régua. Um clique no texto abre o campo do título, arrastar o marcador de página desloca o capítulo e um duplo clique nele elimina-o. Os capítulos sem título não são exportados. A imagem e a ligação adicionam-se na janela Capítulos {{(**MARKER** \> **Editar capítulos...**, Cmd+Shift+K)}{(**MARKER** \> **Editar capítulos...**)}}.
3.  Em **PROJETO...** \> EPISÓDIO, introduzir o título, o autor, o programa, um comentário e a imagem de capa. A imagem de capa tem de ser quadrada e ter 1400 a 3000 píxeis; as imagens dos capítulos, pelo menos 600 píxeis.

Em EPISÓDIO, a janela de exportação mostra o título e o número de capítulos e indica onde são escritos.{{ Só o formato MP3 leva título, capa e capítulos.}{}} Enquanto o projeto não estiver guardado, a janela propõe o título do episódio como nome do ficheiro. {{Na exportação, a mistura recebe etiquetas ID3 e capítulos. Além disso, é criado um ficheiro de capítulos}{No próprio ficheiro de áudio, o título, a capa e os capítulos só existem no formato MP3, que é escrito pela versão para Mac. Na exportação é, no entanto, criado um ficheiro de capítulos}} `<Nome>-chapters.json` conforme a norma Podcasting 2.0, incluindo as imagens dos capítulos. A partir de três capítulos é criado também `<Nome>-youtube-chapters.txt` com marcas de tempo e títulos para colar na descrição do vídeo no YouTube. O primeiro capítulo aparece em 00:00. O YouTube exige pelo menos três capítulos de pelo menos 10 segundos cada. Se um capítulo for mais curto, o ficheiro não é criado e a mensagem após a exportação indica o motivo. Os capítulos, o ficheiro de capítulos e a lista do YouTube só são criados quando a **Mistura de áudio** é exportada.

**Capítulos de um MP3:** se importar um MP3 com capítulos como primeiro material num projeto vazio, a aplicação importa os capítulos com título, imagem e ligação, além de título, autor e programa. Assim pode continuar a trabalhar num episódio concluído. Se o projeto já contiver material, os capítulos passam a marcadores.

### 12.6 Legendas e transcrição

As legendas exportam-se no editor de guião (botão **GUIÃO**), com **TEXT EXPORT**. Estão disponíveis SubRip (.srt), WebVTT (.vtt), texto simples (.txt) e JSON (Podcast 2.0). No mesmo menu há duas opções. **Nomes dos oradores** (ligado de origem) escreve os nomes dos oradores no texto simples e nas legendas: em SubRip antes do texto sempre que começa outro orador, em WebVTT como etiqueta de orador em cada legenda. As legendas só indicam nomes se houver mais de um orador. **Marcas de tempo no texto** (desligado de origem) coloca a hora antes de cada parágrafo do texto simples, por exemplo `[00:01:35]`. Os parágrafos são os mesmos do editor de guião. O texto de takes e faixas silenciados não entra no ficheiro, mesmo quando uma faixa fica muda devido ao solo de outra. O menu indica as faixas em causa antes da exportação.

### 12.7 Exportar só um intervalo

Em vez do projeto inteiro, pode exportar o intervalo da régua ([secção 4.3](#k4-3)):

1.  Definir um intervalo na régua.
2.  Na janela de exportação, no grupo **INTERVALO**, assinalar a caixa «Apenas o intervalo na régua: ...». A seguir aparecem o início e o fim do intervalo como tempo a partir do timecode inicial. Se **LOOP** estiver ligado, a caixa já está assinalada.
3.  Clicar em **EXPORT**.

Se não houver intervalo definido, a caixa diz «Apenas um intervalo (primeiro, defina um intervalo na régua)» e não pode ser escolhida.

- Um intervalo fornece apenas áudio. {{Vídeo, MXF, lista de edição e AAF ficam então bloqueados, porque descrevem o projeto inteiro.}{O vídeo fica então bloqueado, porque precisa do projeto inteiro.}}
- É cortada a mistura final, ou seja, exatamente o que ouve nesse ponto, incluindo uma cauda de reverberação que comece antes do intervalo. Para lá do fim do intervalo nada se prolonga.
- A loudness e a normalização referem-se ao programa inteiro, não ao excerto. O aviso após a exportação chama a atenção para isso.
- O nome da mistura e do stem de voz contém o intervalo, por exemplo `_range-10h00m05s-10h00m35s`. Assim, uma entrega parcial nunca parece a completa.
- **Cada faixa em separado** e o relatório de música consideram apenas o intervalo.

{{Uma exportação através do Stream Deck ou de OSC fornece sempre o projeto inteiro, mesmo que haja um intervalo definido na régua.

}{}}{{### 12.8 Para outros programas: lista de edição, AAF e relatório de música}{### 12.8 Para outros programas: relatório de música e dados cart}}

No grupo **PARA OUTROS PROGRAMAS** escolhe anexos para a entrega.

| Caixa                                           | Resultado                                                                                   | Requisito                             |
|-------------------------------------------------|---------------------------------------------------------------------------------------------|---------------------------------------|
{{| Lista de edição para outras DAWs (AES31, .adl)  | Lista de edição para abrir o projeto noutra DAW                                             | Projeto guardado, sem intervalo       |
| Relatório de música (CSV e PDF)                 | Lista de todos os trechos musicais como tabela (CSV) e como PDF                             | Pelo menos um trecho musical          |
}{| Relatório de música (CSV)                       | Lista de todos os trechos musicais como tabela (CSV)                                        | Pelo menos um trecho musical          |
}}{{| Projeto para outras DAW com ficheiros multimédia (AAF, .aaf) | Ficheiro AAF com todas as faixas e regiões, com uma pasta com cópias dos ficheiros de áudio   | Projeto guardado, sem intervalo       |
}{}}| Dados cart para a automação de rádio (no WAV da mistura) | Dados cart no ficheiro WAV da mistura | {{**Mistura de áudio** como WAV ou MP2 (.wav)}{**Mistura de áudio** como WAV}} |

{{**Projeto com ficheiros multimédia (AAF):** são criados o ficheiro `<Nome>.aaf` e, ao lado, a pasta `<Nome>_AAF_Media` com cópias dos ficheiros de áudio utilizados. O AAF aponta para estas cópias, pelo que a pasta de entrega fica completa.

O AAF contém:

- cada faixa com as suas regiões: posição, ponto de entrada no ficheiro de origem e duração;
- o nível das regiões com a linha de clip gain;
- fades e crossfades;
- o timecode inicial e a taxa de fotogramas do projeto.

As faixas estéreo são escritas como duas faixas mono (esquerda e direita). As formas de fade que o AAF não conhece saem como fade linear.

O AAF não contém fader, pan, automação, plug-ins nem o processamento integrado (módulos de som). A mistura é feita no programa que recebe. Faltam as regiões silenciadas e as regiões com uma frequência de amostragem diferente da do projeto. O que foi omitido ou adaptado é indicado no aviso após a exportação, por exemplo «AAF escrito - 2 regiões omitidas (mudas, não guardadas ou com outra frequência de amostragem)». Se o projeto ainda não estiver guardado, aparece «Guarde primeiro o projeto - o AAF aponta para os seus ficheiros de áudio.»

}{}}**Relatório de música:** lista cada trecho musical por ordem cronológica, por exemplo para a declaração a uma sociedade de gestão de direitos. Conta cada região numa faixa com a função Música. As faixas silenciadas ou desativadas e as regiões silenciadas ficam de fora. Os silenciamentos por automação, o solo de outras faixas e os trechos cobertos por outras regiões não são tidos em conta. Por isso, em caso de dúvida, a lista pode conter um trecho a mais do que se ouve.

| Coluna                                                              | Conteúdo                                                                         |
|---------------------------------------------------------------------|----------------------------------------------------------------------------------|
| N.º                                                                 | Número sequencial                                                                |
| Título, Intérprete, Compositor, Editora, Álbum, ISRC, Copyright     | Dados do ficheiro de música. Se faltar o título, aparece o nome do ficheiro      |
| Ficheiro de origem                                                  | Nome do ficheiro importado                                                       |
| Faixa                                                               | Nome da faixa                                                                    |
| Entrada, Saída                                                      | Timecode a partir do timecode inicial do projeto                                 |
| Duração                                                             | Minutos:segundos                                                                 |

A app lê os dados do ficheiro {{ao importar um ficheiro de áudio e na importação AAF,}{ao importar um ficheiro de áudio,}} por exemplo das etiquetas ID3 de um MP3 ou dos dados de um ficheiro M4A, AIFF ou WAV. Ficam associados à região, mesmo que o ficheiro tenha sido convertido noutro formato no projeto. Alterações posteriores ao ficheiro original não chegam ao projeto.

{{São criados `<Nome>_music_report.csv` e `<Nome>_music_report.pdf`. O ficheiro CSV usa ponto e vírgula e abre nos programas de folha de cálculo habituais com os acentos corretos. O PDF, em A4 horizontal, indica em cima o número de trechos musicais e a sua duração total, por exemplo «Trechos musicais: 4, total 3:12». }{É criado `<Nome>_music_report.csv`. O ficheiro usa ponto e vírgula e abre nos programas de folha de cálculo habituais com os acentos corretos. A versão em PDF é escrita pela app para Mac. }}O relatório de música não precisa de um projeto guardado. Com um intervalo ([secção 12.7](#k12-7)) contém apenas os trechos do intervalo, encurtados ao intervalo. Se o projeto não tiver música, não é escrito nenhum ficheiro, e o aviso após a exportação indica-o.

**Dados cart para a automação de rádio:** muitos sistemas de automação de rádio leem o título, o identificador e o período de emissão diretamente do ficheiro WAV (cart chunk segundo a AES46). Introduza os dados em **PROJETO...** \> AUTOMAÇÃO DE RÁDIO (CART) ([secção 15.3](#k15-3)). Com a caixa ligada, são escritos no ficheiro da mistura, não nos stems. Os marcadores com um identificador cart ([secção 4.5](#k4-5)) seguem como marcas de tempo, no máximo oito. A mensagem após a exportação indica-os.

### 12.9 Fila de exportação

Com a fila cria várias exportações com definições diferentes e executa-as umas a seguir às outras, {{por exemplo uma mistura WAV, uma mistura MP3 e um MXF.}{por exemplo uma mistura WAV e uma mistura AAC.}}

1.  Na janela de exportação, escolher as definições para a primeira exportação e clicar em **Adicionar à fila**. Abre-se a janela **Fila de exportação**; a janela de exportação continua aberta.
2.  Alterar as definições para a exportação seguinte e clicar de novo em **Adicionar à fila**.
3.  Na janela **Fila de exportação**, clicar em **Iniciar fila**.

A janela abre-se a qualquer momento em Ficheiro \> **Fila de exportação...**. Cada tarefa mostra o nome, as saídas e a pasta de destino, bem como o seu estado: em espera, em curso, concluído, concluído com avisos, falhou ou cancelado. **Remover** elimina a tarefa escolhida, **Remover concluídos** todas as que já não estão em espera. No fim, a app indica «Fila de exportação concluída: ... feitas, ... por fazer.»

- São guardadas as definições da janela de exportação: saídas e formatos, nome, destino, normalização, gama de loudness e um intervalo escolhido. Ao processar, cada tarefa é calculada com o estado atual do projeto. Cada tarefa fornece os mesmos ficheiros que a mesma exportação através de **EXPORT**.
- Se **Destino** estiver em «Perguntar em cada exportação», a tarefa usa a última pasta de exportação utilizada. Não é feita nenhuma pergunta.
- Se a pasta de destino de uma tarefa não estiver acessível, a tarefa é ignorada com «falhou: destino inacessível», e as restantes continuam.

### 12.10 Exportar região como ficheiro

{{Um clique com o botão direito numa região e **Exportar região como ficheiro...** guarda o som dessa região como ficheiro próprio. O nome do ficheiro e a pasta escolhem-se na caixa de diálogo seguinte. São propostos o nome da região e a última pasta de exportação utilizada.}{Com um toque longo numa região, escolha **Exportar região como ficheiro...**. A app guarda o som dessa região como ficheiro próprio. A pasta escolhe-se na caixa de diálogo seguinte e o ficheiro recebe o nome da região. Isto também funciona sem subscrição.}}

- É exportado o som que se ouve na região, ou seja, dentro dos seus limites na timeline.
- Formato: WAV 24 bits na frequência de amostragem da região. Uma região mono continua mono.
- O clip gain, os fades e o processamento da faixa não são incluídos. Quem precisar do resultado sonoro exporta com **Cada faixa em separado** e um intervalo ([secção 12.7](#k12-7)) ou usa Renderizar no lugar ([secção 12.11](#k12-11)).
- O ficheiro tem um carimbo temporal BWF com a posição da região na timeline, a partir do timecode inicial do projeto.

### 12.11 Renderizar no lugar

{{Renderizar no lugar calcula uma faixa com o channel strip e os inserts numa nova faixa de áudio.}{Renderizar no lugar calcula uma faixa com os módulos de som numa nova faixa de áudio. A função faz parte da subscrição ([secção 1.4](#k1-4)).}} Assim poupa capacidade de processamento ou fixa um estado do som. A função só existe no modo Manual.

1.  Clicar com o botão direito no cabeçalho da faixa e escolher **Renderizar no lugar...**.
2.  Na janela **Renderizar no lugar**, definir:
    - **Nome da nova faixa:** por predefinição, o nome da faixa com a terminação `.rnd`.
    - **Renderizar:** **Channel strip e inserts** ou **Saída da faixa com fader e pan**.
    - **Faixa de origem:** **Desativar** (predefinição), **Silenciar** ou **Manter**.
3.  Clicar em **Renderizar**.

A nova faixa é criada logo abaixo da faixa de origem. {{Não tem função, inserts nem módulos de som,}{Não tem função nem módulos de som,}} porque o som já está no ficheiro. A operação é um único passo de desfazer.

| Renderizar                        | O que é calculado                                  | Nova faixa                                                                                                       |
|-----------------------------------|----------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| Channel strip e inserts           | Sinal antes do fader                               | Adota o fader, o pan, a automação, os envios, a saída, o VCA e o link da faixa de origem e soa, por isso, como ela |
| Saída da faixa com fader e pan    | Saída da faixa com fader, pan e automação          | Fader em 0 dB, pan ao centro, sem automação. Saída e envios como na faixa de origem                              |

Se tiver selecionado um intervalo de tempo na faixa ([secção 6.3](#k6-3)), só esse intervalo é renderizado. A janela indica-o, e a linha **Faixa de origem** passa a chamar-se **Regiões do intervalo na faixa de origem**: só as regiões do intervalo são desativadas ou silenciadas.

A faixa tem de estar ativa e audível, ou seja, não pode estar silenciada, e o solo noutras faixas tem de estar desligado. Se uma faixa mono passar a estéreo através do seu channel strip e o seu pan não estiver ao centro, renderize a saída da faixa. A app avisa nesse caso.

### 12.12 Curva de loudness

A curva de loudness mostra, como pista própria «LOUDNESS» por baixo das faixas e das pistas de bus, o volume da mistura renderizada ao longo do tempo. Liga-se e desliga-se em Visualização \> **Curva de loudness**; por predefinição está visível. A definição mantém-se depois de reiniciar.

- É medida a mistura que a exportação escreve, não a monitorização em curso. Antes do primeiro **AUTO MIX** ou exportação e depois de cada alteração que torne a mistura desatualizada, a pista fica cinzenta e mostra «Execute o AUTO MIX ou exporte para medir a mistura».
- A linha azul é a loudness momentânea (Momentary, 400 ms), a branca a loudness de curto prazo (Short-Term, 3 s), medidas a cada 100 ms segundo a EBU R128.
- À esquerda estão a loudness integrada do programa inteiro e o valor-alvo do perfil de loudness.
- A linha verde mostra o valor-alvo, a faixa verde a tolerância de 1 LU acima e abaixo. A linha vermelha fica 5 LU acima do alvo. Os trechos em que a loudness de curto prazo está acima dela têm fundo vermelho.

{{## 13 Gravação remota, câmara virtual e cue

Na gravação remota, o locutor está noutro local e está ligado através de um serviço de browser ou de videoconferência. Para isso, o voyzSESSION PRO traz um dispositivo de áudio virtual e uma câmara virtual próprios. O locutor vê a sua imagem, ouve o vídeo e a realização e fala diretamente para a sua faixa de gravação.

### 13.1 Configuração única

1.  **Instalar o controlador de áudio:** Definições \> Áudio/vídeo..., aí, no dispositivo de áudio virtual, clicar em **Instalar**. Depois, reiniciar a app. São criados dois dispositivos: voyzSESSION Send (saída da app) e voyzSESSION Return (entrada na app). Para o remover, clicar em **Remover** no mesmo sítio.
2.  **Instalar a câmara:** no menu da app, escolher **Instalar câmara virtual...**. Para isso, a app tem de estar na pasta Aplicações. O macOS exige uma autorização em Definições do Sistema \> Geral \> Início de sessão e extensões \> Extensões de câmara. Em certos casos é necessário reiniciar. **Estado da câmara virtual...** mostra se a câmara está ativa. Para a remover: **Remover câmara virtual...** no menu da app.
3.  Nas definições A/V, ligar **Câmara virtual (vídeo para browsers)**.


### 13.2 Realizar uma sessão

1.  No serviço de videoconferência ou de browser (por exemplo SessionLink PRO, Zoom ou Teams), definir: microfone = voyzSESSION Send, altifalante = voyzSESSION Return, câmara = voyzSESSION.
2.  No voyzSESSION PRO, atribuir à faixa de voz a entrada voyzSESSION Return L (ou R).
3.  No mixer, no channel strip **CUE**, medir a latência com **MEDIR**. A app envia um sinal de teste baixo para o locutor e procura-o no percurso de retorno. O resultado é apresentado em milissegundos.
4.  Gravar como habitualmente ([capítulo 4](#k4)).
5.  **Depois da gravação:** clique com o botão direito no take \> **Alinhar pela latência remota**. O take é deslocado para a frente pelo atraso medido e fica de novo em sincronia com a imagem.

### 13.3 Cue: o que o locutor ouve

O percurso de cue para o locutor contém o som do vídeo e das faixas de reprodução, os takes anteriores e o talkback. A própria voz ao vivo não é devolvida, para que o locutor não se ouça com atraso.

- **TALK** no channel strip **CUE** liga o microfone de talkback, só com o transporte parado. O talkback nunca se ouve nos altifalantes próprios.
- O fader de cue regula o volume para o locutor (-48 a +6 dB). O envio é feito a -23 LUFS.
- Na reprodução normal, o retorno só é audível se o botão I (monitorizar a entrada) estiver ativo na faixa. Durante a gravação é sempre audível.

### 13.4 Janela da cabine e janela de vídeo

Para um locutor na própria cabine existe a janela da cabine (Janela \> Janela da cabine, Cmd+Shift+B). É apresentada num monitor ligado por HDMI e, por isso, sem atraso. À esquerda fica o prompter, à direita a imagem com timecode; durante a gravação aparece uma moldura vermelha. A janela de vídeo (Janela \> Janela de vídeo, Cmd+9) mostra apenas o vídeo sem moldura. Em Janela \> Vídeo em escolhe onde aparece (automaticamente, num ecrã externo ou como janela) e mostra o timecode. A imagem ou a vista da cabine também pode ser enviada para um dispositivo de vídeo ([secção 13.5](#k13-5)).

### 13.5 Enviar a imagem para um dispositivo de vídeo

O voyzSESSION PRO pode enviar a imagem através de um dispositivo de vídeo da Blackmagic Design, por exemplo para um monitor de controlo ou para o monitor na cabine do locutor. A saída foi testada com o UltraStudio Express Monitor 3G. O som continua a passar pela sua interface.

**Configuração**

1.  Transfira o «Desktop Video» na versão 16 ou mais recente a partir da página de suporte da Blackmagic Design e instale-o. Verifique que versão do macOS o controlador exige: pode ser mais recente do que a necessária para o voyzSESSION PRO.
2.  Em seguida, o macOS avisa que há novas extensões. Abra Definições do Sistema \> Geral \> Início de sessão e extensões, escolha em «Extensões» o separador «Por categoria» e ative as entradas da Blackmagic. São várias, e a seguinte pode só aparecer depois de a anterior estar ativada.
3.  Ligue o dispositivo com um cabo Thunderbolt. Um simples cabo de carregamento USB-C entra na tomada, mas não chega: a app não encontra o dispositivo.

**Ativação:** abra Definições \> Áudio/vídeo... e escolha na secção **HARDWARE DE VÍDEO**, em **CONTEÚDO**, o que o dispositivo mostra. A mesma escolha está no menu Janela \> Vídeo em \> Hardware de vídeo.

- **Só imagem:** o vídeo a preencher o ecrã, sem sobreposições. No pre-roll, o streamer também aparece, se estiver ligado ([secção 4.2](#k4-2)).
- **Imagem e timecode:** o vídeo em grande, com uma tira por baixo que mostra o timecode. Fica vermelho durante o pre-roll e a gravação.
- **Cabina (prompter, imagem, timecode):** a vista da janela da cabine, com o prompter à esquerda, a imagem com timecode à direita e uma moldura vermelha durante a gravação.
- **FORMATO:** o formato que o seu monitor aceita. 1080p50 serve para material com 25 e com 50 fotogramas por segundo. Com material de 23,976 ou 24 fotogramas, escolha o formato com a mesma taxa; caso contrário, os fotogramas repetem-se de forma irregular.
- **DESFASAMENTO DA IMAGEM:** muitos monitores mostram a imagem com atraso. Escolha um valor com a indicação «mais cedo» até a imagem e o som coincidirem.

As definições aplicam-se ao Mac, não ao projeto, e mantêm-se depois de reiniciar. Se desligar o dispositivo, a app continua a funcionar; quando o voltar a ligar, a imagem regressa.

**A entrada está a cinzento:** o motivo está indicado ao lado. Ou falta o controlador, ou é demasiado antigo (é necessário o Desktop Video 16 ou mais recente), ou não há nenhum dispositivo ligado. Se a app indicar «O dispositivo de vídeo está a ser utilizado por outra aplicação.», pare aí a saída de vídeo.

}{}}{{## 14 Controlo externo: Stream Deck, superfícies de controlo, OSC

O voyzSESSION PRO pode ser controlado com um Elgato Stream Deck, uma superfície Mackie Control ou por OSC. Isso é útil, por exemplo, quando um locutor trabalha sozinho na cabine.

### 14.1 Stream Deck

1.  No menu da app, escolher **Stream Deck: instalar plug-in...**. O software da Elgato assume o plug-in.
2.  Em **Stream Deck: carregar layout**, escolher o modelo adequado: Stream Deck (15 teclas), Stream Deck MK.2 (15 teclas), Stream Deck Mini (6 teclas), Stream Deck XL (32 teclas) ou Stream Deck + (controlos rotativos).
3.  Nas definições A/V, ligar **Controlo remoto OSC**. O plug-in comunica com a app por OSC.

As teclas mostram o estado da app, por exemplo ligado/desligado ou valores atuais. As teclas do channel strip estão na mesma ordem que no mixer e também comutam as faixas de reprodução.

### 14.2 Superfície Mackie Control (MCU)

Nas definições A/V, em **CONTROLADOR DE FADERS MCU (MIDI)**, escolha a ligação MIDI da sua superfície. A indicação **A RECEBER** mostra que estão a chegar dados da superfície.

| Elemento na superfície            | Função                                                           |
|-----------------------------------|------------------------------------------------------------------|
| 8 faders (sensíveis ao toque)     | Volume dos canais, como o fader no ecrã                          |
| V-Pot, premir o V-Pot             | Pan, pan ao centro                                               |
| REC, SOLO, MUTE, SELECT           | Por canal (REC em faixas, não em buses)                              |
| PLAY, STOP, RECORD                | Transporte (STOP com o transporte parado salta para o início)    |
| CYCLE                             | Loop                                                             |
| Recuar, avançar                   | Bobinar                                                          |
| BANK, CHANNEL                     | Deslocar o banco de faders 8 ou 1 canal                          |

O banco de faders contém primeiro as faixas, depois os seus grupos e buses AUX, os faders VCA, os grupos VOICE e IT, se existirem, e por fim o master. O indicador de timecode da superfície acompanha.

### 14.3 OSC e ecrãs no browser

- **OSC:** com **Controlo remoto OSC**, a app recebe na porta 8000. Na predefinição só aceita comandos de programas no mesmo computador, por exemplo do Stream Deck. Para uma superfície de controlo ou um script noutro computador, ligue **Aceitar OSC de outros computadores**. Nesse caso, qualquer aparelho na rede pode controlar a app, porque o OSC não tem palavra-passe. O interruptor atua de imediato e só pode ser usado com o controlo remoto OSC ligado. Se o OSC já estava ligado antes da atualização para a versão 2.1, a receção a partir da rede mantém-se ligada.
- **Respostas:** a app devolve estados, na predefinição para 127.0.0.1:9000 (alterável em **RESPOSTA OSC PARA**, por exemplo `192.168.1.42:9000` para outro computador).
- Por OSC são acessíveis o transporte, as funções de faixa (Arm, Solo, Mute, modo de automação, polaridade), a edição, os marcadores, as visualizações, Mono e Dim da monitorização, o **AUTO MIX**, guardar, a exportação e o talkback. Uma exportação por OSC fornece sempre o projeto inteiro ([secção 12.7](#k12-7)). Numa consola OSC com banco de faders, os faders VCA ficam a seguir aos buses AUX, com fader, mute, solo e nome.
- **Ecrãs da superfície de controlo no browser:** ligar **Ecrãs da superfície de controlo (web)**, copiar os endereços com **COPIAR URL** e abri-los num tablet ou num segundo computador na mesma rede (porta 8422, com chave de acesso no endereço). A ligação não é cifrada: quem conseguir ler o tráfego da rede vê a chave de acesso e pode também abrir os ecrãs. O projeto e a mistura não podem ser alterados assim, apenas vistos; o painel tátil pode ainda deslocar e ampliar a vista da timeline.

}{}}## 15 Definições, projetos, guardar e recuperar

### 15.1 Definições > Geral{{ (Cmd+,)}{}}

| Linha                          | Função                                                                                                                                              |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| Idioma                         | Automático (idioma do sistema), Deutsch, English, Français, Español, Italiano, Português. A alteração tem efeito no próximo arranque.                |
| Idioma do prompter             | Idioma em que o reconhecimento de fala segue o texto                                                                                                |
| Verificação de nível           | «Verificação de nível no arranque» ligada ou desligada. Desligada na predefinição.                                                                  |
| Transcrição                    | «Transcrever gravações automaticamente» ligado ou desligado. {{Desligado na predefinição: a app}{Precisa do modelo de voz. Desligado na predefinição: a app}} transcreve então assim que o editor de guião está visível ou uma função precisa do texto ([secção 5.2](#k5-2)). |
| Idioma da transcrição | **Automático (detetar)** ou um idioma fixo. Aplica-se às gravações transcritas depois. |
| Dicas                          | «Voltar a mostrar as dicas» volta a mostrar as indicações que só aparecem uma vez                                                                    |
| Cópias de segurança do projeto | Quantas versões anteriores do ficheiro de projeto são guardadas: Desligado, 3, 5, 10, 20 ou 50. Na predefinição 10 ([secção 15.4](#k15-4))          |

Diretamente no menu Definições está o comutador **Crossfade na sobreposição** (ligado na predefinição, ver [capítulo 6](#k6)).

### 15.2 Definições > Áudio/vídeo (botão A/V...)

A janela está organizada nos grupos {{**DISPOSITIVO DE ÁUDIO**, **HARDWARE DE VÍDEO**, **ENCAMINHAMENTO**, **MONITORIZAÇÃO E GRAVAÇÃO** e **CONTROLO**.}{**DISPOSITIVO DE ÁUDIO**, **ENCAMINHAMENTO** e **MONITORIZAÇÃO E GRAVAÇÃO**.}}

{{- **SAÍDA e ENTRADA:** dispositivo de saída e de entrada, escolhidos independentemente um do outro, por exemplo um microfone USB juntamente com uma interface.
}{- **SAÍDA e ENTRADA:** é o iPadOS que determina o dispositivo. Uma interface, um microfone USB ou uns auscultadores ligados são usados automaticamente.
}}- **FREQUÊNCIA DE AMOSTRAGEM e TAMANHO DO BUFFER:** tamanho do buffer de 32 a 1024 amostras. Um buffer pequeno reduz o atraso nos auscultadores, mas aumenta a carga de processamento. Por baixo surge o atraso total medido («Ida e volta ... ms»).
{{- **HARDWARE DE VÍDEO:** saída da imagem através de um dispositivo de vídeo da Blackmagic Design, com **DISPOSITIVO**, **CONTEÚDO**, **FORMATO** e **DESFASAMENTO DA IMAGEM** ([secção 13.5](#k13-5)). Se faltar o controlador, surge aqui apenas o respetivo aviso.
}{}}- **Monitorização direta por hardware (silencia o monitor de software):** deixar ligado se se ouve através da interface (predefinição). A monitorização por software fica então muda, para que não se ouça a dobrar.
- **ATRASO DE GRAVAÇÃO:** desloca os takes novos algumas amostras, caso a interface os grave desfasados.
{{- **Monitorização de baixa latência - em faixas armadas / monitorizadas:** reduz o atraso na escuta durante a gravação. Nas faixas armadas e monitorizadas, os plug-ins são contornados assim que o seu atraso conjunto ultrapassa o valor **Limite** (0 a 30 ms, predefinição 5 ms). Esses plug-ins são assinalados a cor de laranja. Além disso, estas faixas saem da compensação de latência dos grupos e dos buses AUX, para que a sua entrada se ouça sem atraso adicional. A exportação não é afetada. Depois de cada arranque, o interruptor está desligado. A app memoriza o valor **Limite**.
- **Além disso:** superfície MCU, dispositivo de áudio virtual, ecrãs da superfície de controlo no browser, OSC e câmara virtual ([capítulo 13](#k13) e 14).

}{- **Monitorização de baixa latência - em faixas armadas / monitorizadas:** reduz o atraso na escuta durante a gravação. As faixas armadas e monitorizadas saem então da compensação de latência dos grupos e dos buses AUX. A exportação não é afetada. Depois de cada arranque, o interruptor está desligado.

}}### 15.3 Definições do projeto (botão PROJETO...)

As alterações têm efeito imediato.

- **ÁUDIO, frequência de amostragem:** a frequência de amostragem é determinada pelo projeto, não pela interface. Num projeto vazio, defina-a diretamente. Se o projeto já contiver material, escolha **Guardar cópia com outra frequência de amostragem**. A app converte então uma cópia, e o original fica inalterado.
- **TEMPO E IMAGEM:** taxa de fotogramas (23,976 a 60 fps, também drop-frame), timecode inicial (escolha rápida 00:00:00:00 ou 10:00:00:00) e **Copiar do vídeo**. Se a taxa de fotogramas do vídeo for diferente, é apresentada a vermelho.
- **LOUDNESS:** perfil de loudness e estilo de mistura ([secção 7.1](#k7-1)).
- **EPISÓDIO:** dados para podcasts ([secção 12.5](#k12-5)).
- **AUTOMAÇÃO DE RÁDIO (CART):** Cut ID, categoria, classificação, ID do cliente, deixa final, endereço web e período de emissão. Sem data, a peça é válida de imediato e não expira. O título, o autor e o comentário vêm do episódio. Os dados só são escritos no ficheiro se a caixa **Dados cart** estiver ligada na exportação ([secção 12.8](#k12-8)).

### 15.4 Guardar, modelos, recuperar

- {{Guardar com Cmd+S, Guardar como com Cmd+Shift+S ou através do botão **FICHEIRO**. Um projeto é uma pasta com a extensão `.voyz`.}{Guardar e Guardar como estão no menu **FICHEIRO**. Um projeto tem a extensão `.voyz` e fica na pasta `Projects` da app. Na app Ficheiros encontra-a em **No meu iPad** \> **voyzSESSION**. Os projetos que aí colocar aparecem em **FICHEIRO** \> **Abrir projeto...**.}} Os projetos de versões até à 2.2.0 terminam em `.satkproj`; a app continua a abri-los e mantém a extensão ao guardar. Essas versões mais antigas não conseguem abrir `.voyz`. As gravações são guardadas diretamente na subpasta `audio` do projeto guardado. Por isso, um projeto novo deve ser guardado antes da primeira gravação. O projeto memoriza também a posição do cursor de reprodução; da próxima vez que o abrir, o cursor está no mesmo sítio.
- **Cópias de segurança do projeto:** cada vez que guarda, a app coloca o ficheiro de projeto guardado anteriormente na subpasta `Backups` do projeto. Trata-se apenas do ficheiro de projeto, sem som. Quantas cópias de segurança se mantêm define-se em Definições \> **Geral...** (predefinição 10). Quando o número é atingido, a cópia mais antiga é eliminada.
- **Voltar a uma versão anterior:** no botão **FICHEIRO**, **Reverter para a versão guardada** abre o projeto tal como foi guardado pela última vez. Todas as alterações feitas desde a última vez que guardou perdem-se, e isso não pode ser desfeito. Em **Reverter para uma cópia de segurança** estão as cópias de segurança com data e hora, a mais recente primeiro. A cópia escolhida é aberta; o projeto guardado mantém-se inalterado até guardar. Depois disso passa ele próprio a cópia de segurança. Ambos os comandos pedem confirmação antes e só estão disponíveis num projeto guardado.
{{- Cmd+S durante um **AUTO MIX** fica em espera e é executado a seguir.}{- Se guardar durante um **AUTO MIX**, o comando fica em espera e é executado a seguir.}}
- **Modelos:** **FICHEIRO** \> **Guardar atual como modelo...** guarda as faixas, {{as definições, os inserts, o perfil}{as definições, o perfil}} e o texto do prompter, mas nenhuma gravação, nenhum vídeo, nenhum capítulo e nenhum marcador. Os valores dos módulos de som ajustados à mão são incluídos, também os do EQ. O que o AUTO MIX calculou a partir do áudio fica de fora, tal como a velocidade de reprodução e o modo Shuffle. Os projetos novos criam-se então com **FICHEIRO** \> **Novo a partir de modelo**. As faixas de reprodução mantêm no modelo a sua função e a sua atribuição às faixas de áudio do vídeo. Na importação de vídeo seguinte, a app preenche estas faixas ([secção 3.4](#k3-4)). O destino da exportação também é guardado no modelo.{{}{ Um modelo próprio retira-o com **FICHEIRO** \> **Eliminar modelo**.}}
- **Cópia de segurança automática:** quando há alterações, a app guarda a cada 30 segundos um estado de recuperação. Depois de uma falha, propõe-no no arranque seguinte. **Restaurar** abre esse estado, {{**Descartar** move-o para o lixo. **Mais tarde** ou Esc deixa-o}{**Descartar** elimina-o. **Mais tarde** deixa-o}} onde está, e a app volta a perguntar no arranque seguinte. Se houver vários estados, uma única janela mostra todos com o nome do projeto e a hora; o mais recente está selecionado.
- **Gravação interrompida:** se uma gravação em curso tiver sido interrompida por uma falha, a app indica na abertura seguinte «Gravação interrompida encontrada». **Restaurar** cria-a como take, {{**Descartar** põe os ficheiros no Lixo. **Mais tarde**, Esc ou fechar a janela deixam-na}{**Descartar** remove os ficheiros. **Mais tarde** ou fechar a janela deixam-na}} como está, e a app pergunta de novo na abertura seguinte.
{{- **Sair:** se houver alterações não guardadas, a app pergunta se devem ser guardadas, descartadas ou se a ação deve ser cancelada. A mesma pergunta aparece em Novo e Abrir.}{- **Sair da app:** se mudar para outra app, o voyzSESSION PRO guarda o estado automaticamente. Mesmo que entretanto o iPadOS tenha encerrado a app, ela abre o mesmo projeto no arranque seguinte, incluindo as alterações não guardadas. A gravação e a reprodução continuam em segundo plano. Em Novo e Abrir, a app pergunta se as alterações não guardadas devem ser guardadas ou descartadas.}}
- **Sessões:** {{o campo com o nome do projeto na barra superior}{o símbolo de lista na barra superior}} abre a lista das suas sessões. Cada projeto aberto é acrescentado automaticamente, até 100 projetos. Um clique noutro projeto guarda o que está aberto e muda{{; com Ctrl+Tab e Ctrl+Shift+Tab passa à sessão seguinte e à anterior.}{.}} Ao lado de cada projeto vê-se se está exportado, alterado desde a exportação ou ainda não exportado. **Adicionar projeto às sessões...** acrescenta um projeto, **Remover das sessões** retira-o apenas da lista; os ficheiros ficam.

{{}{### 15.9 Passar para o Mac

Um projeto do iPad pode continuar a ser trabalhado no voyzSESSION PRO no Mac, com todas as faixas, todos os cortes e todas as definições. Para isso não precisa de subscrição no iPad.

1.  Escolha **FICHEIRO** \> **Passar para o Mac...**. A app guarda o projeto e abre a janela de partilha.
2.  Escolha o meio, por exemplo AirDrop ou **Guardar em Ficheiros** (iCloud Drive, pen USB).
3.  Abra o projeto no Mac com o voyzSESSION PRO.

Se o projeto contiver um vídeo, este segue como segundo ficheiro. No Mac, deixe o projeto e o vídeo na mesma pasta, para que a app encontre o vídeo. O projeto no iPad fica como está.

No Mac tem de estar instalada uma versão atual do voyzSESSION PRO.

}}### 15.5 Definições > Comandos de teclado (Alt+K)

Em Definições \> **Comandos de teclado...** atribui as teclas da app como pretender. A janela **Comandos de teclado** lista os comandos ordenados por áreas, por exemplo Transporte, Editar, Ficheiro e Visualização. Ao lado de cada comando estão as suas teclas.

- **Adicionar uma tecla:** clicar no sinal de mais ao lado do comando e premir a tecla ou combinação de teclas pretendida.
- **Alterar ou remover uma tecla:** clicar na tecla e escolher **Alterar esta tecla** ou **Remover esta tecla**.
- **Conflitos:** se a tecla já estiver atribuída a outro comando, a app pergunta se deve ser atribuída antes ao novo comando (**Reatribuir**).
- **Valores de fábrica** repõe, após confirmação, todas as teclas na atribuição de origem ([anexo A](#anhang-a)).

A atribuição é guardada de imediato e aplica-se a todos os projetos. Uma tecla que retire a um comando deixa de executar esse comando.

## Anexo

### A Atalhos de teclado

{{A tabela mostra os valores de fábrica.}{As teclas funcionam com um teclado ligado. A tabela mostra os valores de fábrica.}} Em Definições \> **Comandos de teclado...** (Alt+K) pode alterar as teclas ([secção 15.5](#k15-5)). As teclas sem Cmd, Alt ou Control não têm efeito enquanto um campo de texto estiver ativo.

| Área       | Tecla                                 | Função                                                                     |
|------------|---------------------------------------|----------------------------------------------------------------------------|
| Transporte | Barra de espaços                      | Reprodução, paragem                                                        |
| Transporte | Alt+Espaço | Pré-escutar o corte ([secção 6.15](#k6-15)) |
| Transporte | R                                     | Iniciar ou terminar a gravação                                             |
| Transporte | L                                     | Loop ligado ou desligado                                                   |
| Transporte | Return, End, Home                     | Para o início, para o fim, para a posição 0                                |
| Transporte | Vírgula, ponto                        | 1 segundo para trás ou para a frente                                       |
| Marcadores | Alt+M                                 | Definir marcador                                                           |
| Marcadores | Cmd+Shift+Return | Definir um capítulo no cursor de reprodução |
| Marcadores | 1 a 9, Shift+1 a 9                    | Definir marcador, saltar para o marcador                                     |
| Marcadores | Alt+vírgula, Alt+ponto                | Marcador anterior ou seguinte                                              |
| Edição     | Cmd+Z, Cmd+Shift+Z                    | Desfazer, refazer                                                          |
| Edição     | Cmd+E                                 | Dividir                                                                    |
| Edição     | Cmd+G, Cmd+Shift+G | Agrupar regiões, desagrupar |
| Edição     | Cmd+X                                 | Cortar                                                                     |
| Edição     | Cmd+C, Cmd+V, Cmd+D                   | Copiar, colar, duplicar                                                    |
| Edição     | Cmd+A                                 | Selecionar todos os takes                                                  |
| Edição     | Delete ou Retrocesso                  | Eliminar a seleção (intervalo de tempo, takes ou faixas selecionadas)      |
| Edição     | M                                     | Silenciar o take                                                           |
| Edição     | S                                     | AutoCut                                                                    |
| Edição | Q, W | Encurtar o início até ao cursor de reprodução, Encurtar o fim a partir do cursor de reprodução |
| Edição | Cmd+Alt+1 a 9 | Guardar a seleção no bin 1 a 9 ([secção 6.11](#k6-11)) |
| Edição     | F                                     | Fade ou crossfade                                                          |
| Edição     | I                                     | Importar áudio no cursor de reprodução                                    |
| Edição     | Cmd+seta para cima/baixo              | Deslocar o take para a faixa vizinha, com Shift copiar                     |
| Edição     | Seta para a esquerda/direita          | Deslocar a seleção 1 fotograma, com Shift 1 segundo                        |
| Visualização      | Cmd+=, Cmd+Menos                      | Zoom                                                                       |
| Visualização      | 0, Z                                  | Projeto inteiro, seleção                                                   |
| Visualização      | Control+Alt+seta para cima/baixo      | Altura das faixas                                                          |
| Visualização      | Cmd+1, Cmd+2, Cmd+3                   | Vídeo, prompter, editor de guião lig./desl.                                  |
| Visualização      | Cmd+Alt+seta para cima/baixo          | Altura da forma de onda                                                    |
| Mistura    | Cmd+M                                 | AUTO MIX                                                                   |
| Projeto | Cmd+N, Cmd+O | Novo projeto vazio, abrir projeto |
| Projeto    | Cmd+S, Cmd+Shift+S                    | Guardar, Guardar como                                                      |
| Janela     | Cmd+,                                 | Definições \> Geral                                                        |
| Janela     | Alt+K                                 | Definições \> Comandos de teclado                                          |
{{| Janela     | Cmd+9                                 | Janela de vídeo                                                            |
| Janela     | Cmd+Shift+B                           | Janela da cabine                                                           |
}{}}| Janela     | Cmd+Shift+K                           | Capítulos                                                                  |
| Prompter   | Cmd+Mais, Cmd+Menos, Cmd+0            | Tamanho da letra                                                           |
| Ajuda      | Cmd+Shift+/                           | Manual                                                                     |

### B Glossário

| Termo                                  | Significado                                                                                 |
|----------------------------------------|---------------------------------------------------------------------------------------------|
| AUTO MIX                               | Mistura automática no modo Assist                                                           |
| Bus AUX                                | Canal coletor alimentado por envios, por exemplo para uma reverberação comum                 |
| Bounce                                 | Gravar a mistura num ficheiro tal como se ouve                                              |
| Clip gain                              | Volume diretamente no take, antes do channel strip                                          |
| Crossfade                              | Transição entre dois takes                                                                  |
| Ducking                                | Redução automática da música ou do ambiente enquanto se fala                                |
| Fader                                  | Controlo deslizante para o volume                                                           |
| Grupo                                  | Canal coletor para onde as faixas vão através da sua saída, por exemplo VOICE e IT          |
{{| Insert                                 | Posição para um plug-in no channel strip                                                    |
}{}}| IT (mistura de som internacional)      | Todos os componentes exceto o locutor: som direto, música, ambiente, efeitos                |
| Link                                   | Ligação de faixas cujos fader, mute, solo e prontidão para gravação reagem em conjunto      |
| LRA                                    | Gama de loudness, ou seja, quanto a loudness varia ao longo do programa                     |
| LUFS, LU                               | Unidades de medida da loudness percebida. -23 LUFS é a norma de televisão na Europa.        |
| Som direto                             | Som original do vídeo, por exemplo uma entrevista                                           |
| Polaridade                             | Orientação da oscilação. Invertida, anula-se com o original.                                |
| Pré-fader, pós-fader                   | Derivação de um envio antes ou depois do fader                                               |
| Pre-roll, post-roll                    | Avanço antes e continuação depois de uma gravação                                           |
| Punch                                  | Gravação só num intervalo definido, para substituir um trecho                               |
| Reconform                              | Adaptação do projeto a uma montagem de imagem alterada                                      |
| Função                                 | Tipo de conteúdo de uma faixa (voz, música, etc.), controla o automatismo                     |
| Armar                                  | Preparar uma faixa para a gravação                                                          |
| Envio (send)                           | Derivação de um sinal para um bus AUX, além da saída                                        |
| Sidechain                              | Sinal externo a que {{um plug-in ou uma banda de EQ reage}{uma banda de EQ reage}}                                     |
| Stem                                   | Componente individual da mistura como ficheiro próprio, por exemplo só a voz                |
| Ponto de sincronização                 | Ponto marcado num take, determinante ao deslocar e ao posicionar                            |
| Take, região                           | Excerto de áudio gravado ou importado numa faixa                                            |
| Grupo de regiões | Regiões que são selecionadas e editadas em conjunto{{ (Cmd+G)}{}} |
| True peak (dBTP)                       | Valor de pico máximo real do sinal                                                          |
| VCA                                    | Fader sem áudio próprio que altera em conjunto o volume dos seus membros                    |

### C Resolução de problemas

| Problema                                                       | Solução                                                                                                                                                                                         |
|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A Verificação de nível mostra «Sem sinal»                      | {{Verificar o microfone na Verificação de nível e em A/V... \> ENTRADA. Verificar também se o macOS permite o acesso ao microfone (Definições do Sistema \> Privacidade e segurança \> Microfone).}{Verificar a ligação do microfone e a entrada no cabeçalho da faixa. Verificar também se o iPadOS permite o acesso ao microfone (Definições \> Privacidade e segurança \> Microfone).}}  |
| O REC não inicia nenhuma gravação                              | Tem de haver uma faixa armada (R). Sem faixa armada, a app indica «Nenhuma faixa armada». Um projeto novo tem de ser guardado primeiro.                                                          |
| A própria voz ouve-se a dobrar ou com eco                      | A voz chega ao mesmo tempo pela interface e pelo software. Em A/V..., ligar Monitorização direta por hardware ou desligar o Direct Monitor na interface.                                         |
| O AUTO MIX não arranca                                         | Desligar o Solo, terminar a gravação em curso, mudar para o modo Assist. Tem de existir pelo menos um take.                                                                                     |
| O AUTO MIX acende-se a azul                                    | A mistura guardada já não corresponde ao projeto. Executar de novo o AUTO MIX.                                                                                                                  |
| Mensagem de que a exportação teria clipping (modo Manual)      | Baixar o fader do master ou ativar «Normalizar» na exportação.                                                                                                                                  |
{{| Falta um plug-in na lista                                      | No menu do slot, escolher Voltar a analisar plug-ins... Os instrumentos nunca são apresentados.                                                                                                  |
| Um plug-in faz a app falhar                                    | O plug-in vai para a lista de bloqueio no arranque seguinte. Depois de uma atualização do plug-in, voltar a analisar.                                                                           |
}{}}| O prompter não segue a voz                                     | {{Permitir o reconhecimento de fala no macOS e ligar a função de ditado.}{Permitir o reconhecimento da fala (Definições \> Privacidade e segurança \> Reconhecimento da fala) e ligar a função de ditado.}} Com LANG, definir o idioma do texto.                                                                                     |
| O editor de guião fica vazio                                     | Verificar a função da faixa: só as faixas de voz e de som direto são transcritas. Um ficheiro importado tem muitas vezes «Sem função»; nesse caso, escolher **Som direto**. Depois premir Transcrever, se o botão aparecer ([secção 5.2](#k5-2)).                                                                                                                                   |
{{| A câmara virtual não aparece                                   | A app tem de estar na pasta Aplicações. Autorizar a extensão nas Definições do Sistema, se necessário reiniciar o Mac e, em A/V..., ligar a câmara.                                               |
| Falta o voyzSESSION Send ou o voyzSESSION Return               | Instalar o controlador em A/V... e reiniciar a app.                                                                                                                                             |
| O hardware de vídeo está a cinzento ou não mostra imagem | O motivo está indicado: instalar ou atualizar o Desktop Video (versão 16 ou mais recente), ativar as suas extensões nas Definições do Sistema, ligar o dispositivo com um cabo Thunderbolt. Se outra aplicação estiver a utilizar o dispositivo, parar aí a saída de vídeo ([secção 13.5](#k13-5)). |
}{| Não é possível carregar o modelo de voz | Verificar a ligação à Internet. O iPad precisa de cerca de 720 MB livres. Depois, tocar de novo em Transcrever. |
| Uma subscrição não é reconhecida | Abrir Definições \> Subscrição... e tocar em Restaurar compras. O iPad tem de ter a sessão iniciada com a conta Apple que comprou a subscrição. |
}}| A taxa de fotogramas é apresentada a vermelho                  | O vídeo e o projeto têm taxas de fotogramas diferentes. Em PROJETO..., escolher «Copiar do vídeo».                                                                                              |
| A exportação é cancelada: destino inacessível                 | {{Ligar a unidade do servidor ou, na janela de exportação, escolher outra pasta em Destino.}{Na janela de exportação, voltar a escolher a pasta em Destino ou definir «Perguntar em cada exportação».}} |
{{| Importação AAF: ficheiros multimédia não encontrados           | Clicar em **Escolher pasta...** e indicar a pasta com os ficheiros multimédia da edição. A app também procura nas subpastas. |
}{}}| Um take não pode ser deslocado | A sua posição está bloqueada (cadeado antes do nome). Com um clique com o botão direito, desligar Bloquear posição. |
| Inserir tempo ou Eliminar e deslocar não faz nada | Primeiro, arrastar um intervalo de tempo sobre as faixas. Se a app indicar regiões bloqueadas, desbloqueá-las. |
| Colar não insere tudo | Faltam faixas abaixo da faixa de destino para um conteúdo de várias faixas. Criar faixas ou colar mais acima. |
| Mover para o carimbo temporal original falta ou está cinzento | O ficheiro não tem carimbo temporal BWF, ou o carimbo é anterior ao timecode inicial do projeto. Verificar o timecode inicial em PROJETO... |
| Reconform: os tempos não correspondem ao timecode inicial | Ajustar o timecode inicial e a taxa de fotogramas em PROJETO... à sequência e executar de novo o Reconform. |
| Uma faixa desapareceu depois de abrir | Está oculta. Uma linha azul por baixo da faixa anterior mostra o local. Clique com o botão direito num cabeçalho de faixa, Mostrar todas as faixas. |
| Uma faixa ficou em silêncio depois de eliminar um grupo | A sua saída está em Sem saída. No channel strip, em SAÍDA, escolher um novo destino ou {{desfazer a eliminação com Cmd+Z.}{anular a eliminação com Desfazer.}} |
| A app falhou                                                   | No arranque seguinte, escolher a recuperação. A app guarda a cada 30 segundos quando há alterações.                                                                                             |
{{| O suporte pede o registo | No menu da app voyzSESSION PRO, escolha Mostrar o registo no Finder. O Finder seleciona o ficheiro `voyzSESSION.log`. |
}{}}| Várias regiões movem-se juntas | Estão agrupadas (elos à frente do nome). {{Cmd+Shift+G desfaz o grupo.}{Separar com Editar \> Desagrupar.}} |
| Idioma errado na interface                                     | Escolher Definições \> Geral \> Idioma e reiniciar a app.                                                                                                                                       |

### D Marcas

Todos os nomes de produtos e empresas mencionados neste manual são marcas ou marcas registadas dos respetivos proprietários. São mencionados apenas para indicar com que o voyzSESSION PRO funciona. A sua menção não implica qualquer ligação a estas empresas nem o seu aval.
