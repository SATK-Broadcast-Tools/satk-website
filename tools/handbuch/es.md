## 1 Introducción

voyzSESSION PRO es un software de grabación y mezcla (DAW) para producciones de voz: locución y comentario en off sobre imagen, doblaje, reportajes de radio, podcasts y audiolibros.

En las producciones sobre imagen cargas un vídeo, grabas el texto sincronizado con él y exportas la mezcla terminada como archivo de audio o directamente en el vídeo{{ o en el MXF}{}}. Las producciones solo de audio, como un podcast, un audiolibro o un reportaje de radio, no necesitan vídeo. Para ellas están el editor de guion, perfiles de sonoridad para radio, podcast y audiolibro, y formatos de exportación como {{MP2, MP3, FLAC y Opus.}{WAV, AAC y FLAC. Un proyecto que hayas empezado en el iPad lo puedes pasar a voyzSESSION PRO en el Mac ([sección 15.9](#k15-9)).}}

### 1.1 Modo Assist y modo Manual

| | Modo Assist | Modo Manual |
|---|---|---|
| Pensado para | Locutores, redactores y montadores sin conocimientos de técnica de sonido | Técnicos e ingenieros de sonido |
| Quién mezcla | El automatismo (AUTO MIX) | Tú mismo, con todas las funciones de una DAW profesional |
| Uso típico | Grabación y entrega rápida | Edición y mezcla fina |
| Resultado | Mezcla según la norma de sonoridad elegida con solo pulsar un botón | Control total sobre controles, {{plug-ins}{módulos de sonido}} y automatización |

Lo que AUTO MIX calcula en el modo Assist, el modo Manual lo adopta como punto de partida. Puedes grabar en ambos modos.

### 1.2 Requisitos del sistema

{{| | Recomendado | Mínimo |
|---|---|---|
| Mac | Procesador de Apple (M1 o posterior) | Mac con Intel con AVX2 y FMA (funciona, no se recomienda) |
| Sistema operativo | macOS 14 Sonoma o posterior | macOS 14 Sonoma |
| Memoria | 32 GB en proyectos de más de 30 minutos con vídeo 4K | 16 GB |
| Almacenamiento | SSD | 5 GB libres, más espacio para el material del proyecto |
| Audio | Interfaz de audio con micrófono y auriculares | Micrófono integrado o micrófono USB |

En los Mac con Intel y con menos de 16 GB de memoria, la app muestra una sola vez, en el primer inicio, un aviso sobre el hardware. El controlador de audio para la grabación remota necesita macOS 13, y la cámara virtual, macOS 12.3. Con macOS 14 se cumplen ambos requisitos. En los Mac con Intel, la app necesita un procesador con AVX2 y FMA. Todos los Mac con Intel para los que Apple ofrece macOS 14 los tienen; con otros procesadores la app muestra un aviso y no se inicia. La transcripción en el editor de guion tarda bastante más en los Mac con Intel que en los Mac con procesador de Apple.

}{| | Recomendado | Mínimo |
|---|---|---|
| iPad | iPad con chip M | cualquier iPad compatible con iPadOS 26 |
| Sistema operativo | iPadOS 26 o posterior | iPadOS 26 |
| Almacenamiento | 5 GB libres | Espacio para el material del proyecto, más unos 720 MB para el modelo de voz |
| Audio | Interfaz de audio con micrófono y auriculares | Micrófono integrado o micrófono USB |

El modelo de voz solo lo necesitas para transcribir ([sección 5.2](#k5-2)). La app funciona a pantalla completa y en horizontal. Si tu iPadOS permite una ventana más pequeña, toda la interfaz se reduce con ella.

}}{{### 1.3 Instalación

1.  Descarga la versión actual (`voyzsession-<versión>.dmg`) de pegelwerk.com.
2.  Abre el DMG y arrastra voyzSESSION PRO a la carpeta Aplicaciones. La cámara virtual solo funciona si la app está allí.
3.  Inicia la app. macOS pide acceso al micrófono. Permítelo; de lo contrario no es posible grabar.
4.  La primera vez que abras el prompter, macOS pide permiso para el reconocimiento de voz. Permítelo también, para que el texto pueda seguir tu voz.

La app avisa de las nuevas versiones con la etiqueta UPDATE en la barra superior.

}{### 1.3 Instalación

1.  Descarga voyzSESSION PRO en el App Store.
2.  Abre la app. iPadOS pide acceso al micrófono. Permítelo; de lo contrario no es posible grabar.
3.  La primera vez que abras el prompter, iPadOS pide permiso para el reconocimiento de voz. Permítelo también, para que el texto pueda seguir tu voz.

Las nuevas versiones llegan a través del App Store.

}}{{### 1.4 Licencia y periodo de prueba

En el primer inicio se abre la ventana "voyzSESSION PRO - Licencia". Muestra dos caminos uno al lado del otro: a la izquierda **Prueba gratis 7 días**, a la derecha **¿Ya tienes una licencia?** para iniciar sesión. Debajo está la casilla del contrato de licencia. La vuelves a abrir en cualquier momento con **Licencia...** en el menú de la app o con la etiqueta de licencia de la barra superior.

Marca primero **Acepto el contrato de licencia**. Sin esa casilla no se inician ni la prueba ni el inicio de sesión; la app resalta entonces la línea de la casilla. **Leer el contrato de licencia** muestra el contrato en la app; más tarde lo encuentras en **Contrato de licencia...** en el menú de la app. Una vez aceptado, la casilla desaparece y la ventana indica la versión del contrato que has aceptado.

**Prueba:** **Iniciar prueba** desbloquea todas las funciones durante 7 días, sin dirección de correo y una vez por Mac. Una dirección para novedades es opcional y necesita su propia casilla. Una etiqueta en la barra superior muestra los días restantes.

**Iniciar sesión** después de la compra, sin contraseña:

1.  Escribe la dirección de correo de tu compra y haz clic en **Enviar código**.
2.  Escribe el código de 6 dígitos del correo y haz clic en **Iniciar sesión**. También puedes hacer clic en el enlace del correo.

Si tienes una clave de licencia, en el primer inicio haz clic en **O pega la clave de licencia del correo de compra...** bajo **¿Ya tienes una licencia?** (el enlace del correo de compra abre el campo solo), pégala en **Clave de licencia** o arrastra el archivo `license.lic` a la ventana y haz clic en **Activar**.

El Mac comprueba la licencia automáticamente en línea y para ello necesita una conexión a Internet al menos una vez cada 90 días. Con una suscripción, además debe conectarse una vez después de cada renovación, es decir, aproximadamente una vez al mes con la suscripción mensual; sin conexión, la app sigue funcionando tres días más y después solo se bloquea la exportación. Grabar, editar y mezclar no requieren Internet. **Comprobar en línea** lanza la comprobación al momento. **Cerrar sesión en este Mac** libera la licencia para otro Mac. Para ello, el Mac necesita conexión a Internet; si no se puede contactar con el servidor de licencias, la sesión sigue iniciada. **Comprar licencia** lleva a la tienda; con una suscripción, el botón se llama **Gestionar suscripción**.

**Mac sin Internet:** con una licencia perpetua o una suscripción anual puedes activar un Mac que nunca está conectado.

1.  En la ventana de licencia, haz clic en **Activar sin Internet...** y después en **Guardar solicitud...**.
2.  Pasa el archivo a un ordenador con Internet, abre [pegelwerk.com/offline](https://pegelwerk.com/offline), elige el archivo y confirma con el código que recibes por correo. Después guarda el archivo de licencia.
3.  En el Mac sin Internet, abre el archivo de licencia con **Abrir licencia...** o arrástralo a la ventana de licencia.

Con una licencia perpetua, el archivo de licencia no caduca. Con una suscripción anual es válido hasta el final del periodo pagado; después de cada renovación, obtén uno nuevo de la misma forma, la app te lo recuerda. **Liberar este Mac...** libera la licencia para otro Mac: sin Internet, la app guarda un archivo de liberación que subes a la misma página web. La suscripción mensual y el periodo de prueba necesitan Internet.

Al terminar el periodo de prueba, la app sigue abriendo proyectos, reproduciendo y grabando; guardar y exportar quedan bloqueados hasta que inicies sesión o actives una licencia. Lo mismo ocurre si el Mac no pudo comprobar la licencia en línea a tiempo. Si una suscripción ha caducado, solo se bloquea la exportación; guardar sigue siendo posible. La copia de recuperación sigue funcionando en todos los casos, así que no pierdes tu trabajo.

}{### 1.4 Suscripción y funciones gratuitas

Puedes grabar y editar sin suscripción y sin límite de tiempo. Para la mezcla y su exportación necesitas una suscripción.

| Sin suscripción | Con suscripción |
|---|---|
| Grabar, también en varias pistas y con interfaz | **AUTO MIX** |
| Cargar un vídeo, prompter | **MIXER** con todos los módulos de sonido, también la reducción de ruido |
| Reproducir y escuchar | Exportar la mezcla como archivo de audio o vídeo |
| Todas las funciones de edición, también el editor de guion con transcripción | Exportar stems y pistas procesadas |
| Pistas editadas y regiones sueltas como archivo, sin procesamiento del sonido | |
| Pasar el proyecto al Mac | |

Los botones **AUTO MIX**, **MIXER** y **EXPORT** están siempre a la vista. Sin suscripción se abre la página **Suscripción**; después continúa lo que habías tocado. Allí eliges una suscripción anual o mensual. El pago se hace con tu cuenta de Apple. Si el App Store ofrece un periodo de prueba, aparece en esa página.

- **Exportar sin suscripción:** toca **EXPORT** y después **Exportar las pistas editadas sin procesar**. Obtienes un archivo WAV por pista con tus cortes, tus fundidos y tu corrección de clip gain.
- **Gestionar la suscripción:** Ajustes \> **Suscripción...** muestra el estado de tu suscripción y lleva a su gestión. **Restaurar compras** recupera una suscripción existente en un iPad nuevo.
- **Si la suscripción termina,** se conservan todos los proyectos. Puedes seguir abriéndolos, reproduciéndolos y editándolos, también los proyectos con la mezcla terminada.

}}## 2 La interfaz

La ventana principal consta de tres zonas fijas: arriba, la barra superior; en el centro, el área de trabajo; y abajo, la barra de transporte con los botones de reproducción y grabación. El área de trabajo muestra siempre la línea de tiempo; encima muestras el vídeo, el prompter y el editor de guion según lo necesites. Entre el área de trabajo y la barra de transporte puede mostrarse la barra de navegación.

{{}{### 2.9 Manejo con los dedos

| Gesto | Efecto |
|---|---|
| Tocar | Seleccionar, pulsar un botón, colocar el cursor de reproducción |
| Pulsación larga (alrededor de medio segundo) | Abre el menú contextual, por ejemplo en regiones, cabeceras de pista, marcadores, módulos de sonido y botones como **REC** y **PRE** |
| Doble toque | Introducir o restablecer un valor, eliminar un marcador |
| Arrastrar con un dedo | Mover una región, abrir un rango de tiempo, mover un control |
| Arrastrar con dos dedos | Desplazar la línea de tiempo |
| Separar o juntar dos dedos | Zoom: en horizontal el tiempo, en vertical la altura de las pistas |

Un botón bloqueado indica el motivo al tocarlo.

**Regiones en la línea de tiempo:** arrastrar mueve una región, da igual por dónde la agarres. Si tocas una región, aparecen sus tiradores ([sección 6.1](#k6-1)).

**Con teclado, ratón o trackpad:** si conectas un teclado, se aplican los atajos de teclado de este manual ([apéndice A](#anhang-a)). Con ratón o trackpad, el clic derecho equivale a la pulsación larga.

}}### 2.1 Barra superior

Los elementos, de izquierda a derecha:

| Elemento | Función |
|---|---|
{{| ARCHIVO | Proyecto nuevo, abrir, usados recientemente, guardar, guardar como, plantillas ([capítulo 15](#k15)) |
}{| Tres líneas | Menú principal con Edición, Vista, Ajustes y la información sobre la app ([sección 2.5](#k2-5)) |
| ARCHIVO | Proyecto nuevo, abrir, usados recientemente, guardar, guardar como, plantillas, pasar al Mac ([capítulo 15](#k15)) |
}}| PROYECTO... | Ajustes del proyecto: frecuencia de muestreo, velocidad de fotogramas, código de tiempo inicial, perfil, estilo de mezcla |
| {{Nombre del proyecto con flecha | Sus}{Símbolo de lista con flecha | Tus}} **sesiones**: cambiar entre varios proyectos ([sección 15.4](#k15-4)) |
| VÍDEO, PROMPTER, GUION | Mostrar u ocultar el vídeo, el prompter y el editor de guion sobre la línea de tiempo ([sección 2.2](#k2-2)) |
| MIXER | Superponer el mezclador a la ventana principal ([sección 2.2](#k2-2)) |
| MEDIOS | Mostrar y ocultar la bandeja de medios |
| ABRIR VÍDEO | Abrir un vídeo. Con un vídeo cargado aparece al lado una x para quitarlo. Quitarlo se puede deshacer. |
| NIVEL | Control de nivel del micrófono |
| A/V... | Ajustes de audio y vídeo (interfaz, entrada y salida) |

{{El manual de usuario lo abres desde el menú de la app: voyzSESSION PRO \> Manual (Cmd+Shift+/). Viene incluido en la app y funciona sin conexión a internet.

Durante el periodo de prueba, una etiqueta con el rótulo PRUEBA muestra los días restantes. Si hay una versión nueva, aparece una etiqueta UPDATE que lleva a la página de descarga.

}{Este manual lo abres en el menú principal con **Manual**. Viene incluido en la app y funciona sin conexión a Internet.

}}### 2.2 Vídeo, prompter y editor de guion

Sobre la línea de tiempo hay hasta tres áreas. Muestras u ocultas cada una por separado: con **VÍDEO**, **PROMPTER** y **GUION** en la barra superior o en el menú Vista (Cmd+1, Cmd+2, Cmd+3). Un botón azul indica que el área está visible. La línea de tiempo siempre está visible.

| Visible | Disposición |
|---|---|
| Nada | Solo la línea de tiempo, a toda la altura |
| Un área | A todo el ancho |
| Prompter o editor de guion y vídeo | Texto a la izquierda, vídeo a la derecha |
| Prompter y editor de guion | Uno sobre otro, el prompter arriba. Con vídeo, ambos a la izquierda |

- Arrastra el separador sobre la línea de tiempo hacia arriba para tener más línea de tiempo y hacia abajo para tener más espacio encima.
- Arrastra el separador entre el texto y el vídeo hacia la derecha para tener más texto y hacia la izquierda para un vídeo más grande. El vídeo nunca es más ancho que la imagen a esa altura; para una imagen más grande, dale más altura.
- Un doble clic en un separador restablece el reparto automático.
- El proyecto guarda qué áreas están visibles y dónde están los separadores. Un proyecto nuevo muestra el vídeo y el prompter.

**MIXER** superpone el mezclador a la ventana principal. Otro clic en **MIXER** o un clic en **VÍDEO**, **PROMPTER** o **GUION** lo cierra.

### 2.3 Barra de transporte

{{- **Izquierda:** deshacer y rehacer, un conmutador basculante para el zoom del eje de tiempo y otro para la altura de las pistas.
- **Centro:** }{La barra de transporte tiene dos filas. La superior es para grabar y reproducir; la inferior, para editar y exportar.

- **Arriba a la izquierda:** }}\|\<\< (al principio), retroceso, **PLAY/STOP**, **REC**, **LOOP**, avance, \>\>\| (al final). Una pulsación breve de una tecla de bobinado salta 1 segundo; si la mantienes pulsada, bobina a velocidad creciente hasta 32 veces la normal.
- **{{Contador de posición:}{Arriba en el centro, contador de posición:}}** muestra la posición actual, en rojo al grabar y en verde al reproducir. Tras un clic puedes introducir un tiempo. Con un clic derecho eliges la visualización en código de tiempo, minutos:segundos o muestras.
- **{{Grupo de grabación:}{Arriba a la derecha, grupo de grabación:}}** **V-PUNCH** (punch mediante reconocimiento de voz), **PRE** (pre-roll antes de la grabación, 0 a 10 segundos) y **POST** (post-roll tras el punch-out).
{{- **Derecha:** }{- **Abajo a la izquierda:** deshacer y rehacer, la cuadrícula ([sección 6.5](#k6-5)), **SHUFFLE** ([sección 6.3](#k6-3)) y la velocidad de reproducción.
- **Abajo a la derecha:** }}el conmutador **ASSIST \| MANUAL**, el botón del estilo de mezcla (muestra el activo, por ejemplo **REPORTAJE** o **TRÁILER**, [sección 7.1](#k7-1)), el botón **AUTO MIX** (solo en el modo Assist) y **EXPORT**.

{{Debajo de los botones hay}{En la fila inferior, entre los botones, hay}} una línea de avisos en la que la app informa del proceso en curso, por ejemplo "Renderizando mezcla...". Los mensajes de éxito aparecen en verde. Si **AUTO MIX** se ilumina en azul, la mezcla guardada ya no corresponde al proyecto y conviene volver a calcularla.

**Velocidad de reproducción:** el botón a la derecha de **SHUFFLE** muestra la velocidad de reproducción, **1x** de fábrica. Un clic abre los pasos de **0.5x** a **3x**; los mismos están en Vista \> **Velocidad de reproducción**. El tono no cambia. Así escuchas entrevistas largas más rápido o revisas un pasaje más despacio. La velocidad solo afecta a la reproducción: la exportación, el bounce y la grabación van siempre a velocidad normal. Durante una grabación, con una pista armada, al monitorizar una entrada y cuando {{el ordenador}{el iPad}} no puede seguir (entonces hasta que la detengas, con un aviso), la reproducción va a 1x; el botón se pone gris. La reducción de ruido sigue la velocidad elegida. El contador, el cursor de reproducción y la imagen muestran el punto que estás oyendo. La velocidad se guarda con el proyecto.

### 2.4 Barra de navegación

La barra de navegación se muestra y se oculta con Vista \> Barra de navegación. Muestra todo el proyecto como forma de onda. Un clic salta a la posición elegida. Un marco señala la sección visible de la línea de tiempo, que puedes desplazar {{con el ratón}{con el dedo}}.

A la izquierda introduces **START**, **FIN** y **DURACIÓN** del rango. A la derecha están los botones de marcadores: **MK +** pone un marcador, los botones **MK** con flecha saltan al marcador anterior o siguiente y **MARKER** muestra todos los marcadores y capítulos para saltar a ellos y pone un capítulo en el cursor de reproducción ([sección 12.5](#k12-5)). Un proyecto puede contener hasta 999 marcadores.

### 2.5 {{Barra de menús}{Menú principal y menú Archivo

El menú principal (tres líneas arriba a la izquierda) contiene los menús Edición, Vista y Ajustes. El menú Archivo lo abres con **ARCHIVO**. Los atajos de teclado funcionan con un teclado conectado.}}

| Menú | Opción | Atajo de teclado |
|---|---|---|
{{| voyzSESSION PRO | Acerca de pegelWERK voyzSESSION PRO..., Stream Deck: instalar plug-in..., Stream Deck: cargar disposición | |
| voyzSESSION PRO | Manual | Cmd+Shift+/ |
| voyzSESSION PRO | Mostrar el registro en el Finder                                                             |                     |
| voyzSESSION PRO | Salir de pegelWERK voyzSESSION PRO | Cmd+Q |
}{| Menú principal | Manual | Cmd+Shift+/ |
| Menú principal | Acerca de pegelWERK voyzSESSION PRO... | |
}}| Archivo | Nuevo proyecto vacío | Cmd+N |
| Archivo | Nuevo proyecto con pista de voz, Nuevo desde plantilla ([capítulo 15](#k15)) |  |
| Archivo | Abrir proyecto... | Cmd+O |
| Archivo | Recientes |  |
| Archivo | Guardar | Cmd+S |
| Archivo | Guardar como... | Cmd+Shift+S |
| Archivo | Volver a la versión guardada, Volver a una copia de seguridad ([capítulo 15](#k15)) |  |
| Archivo | Guardar el actual como plantilla... ([capítulo 15](#k15)) |  |
{{| Archivo | Importar AAF... ([sección 3.5](#k3-5)) | |
}{| Archivo | Pasar al Mac... ([sección 15.9](#k15-9)) | |
}}| Archivo | Importar proyecto Hindenburg... ([sección 3.5](#k3-5)) | |
| Archivo | Reconform... ([sección 6.13](#k6-13)) | |
| Archivo | Cola de exportación... ([sección 12.9](#k12-9)) | |
| Edición | Deshacer, Rehacer | Cmd+Z, Cmd+Shift+Z |
| Edición | Historial de deshacer | |
| Edición | Cortar, Copiar, Pegar | Cmd+X, Cmd+C, Cmd+V |
| Edición | Eliminar | Supr o Retroceso |
| Edición | Eliminar y desplazar, Insertar tiempo | |
| Edición | Seleccionar todo | Cmd+A |
| Edición | Posicionar..., Bloquear posición, Poner el punto de sincronía en el cursor de reproducción | |
| Edición | Ajustar a la cuadrícula (activar/desactivar) | |
| Edición         | Tapar con pitido, Distorsionar voz, Tapar palabras con pitido... ([sección 6.14](#k6-14))                   |                     |
| Vista   | Vídeo, Prompter, Editor de guion (activar/desactivar) ([sección 2.2](#k2-2)) | Cmd+1, Cmd+2, Cmd+3 |
| Vista   | Barra de navegación (activar/desactivar) ([sección 2.4](#k2-4))| |
| Vista   | Curva de sonoridad (activar/desactivar) ([sección 12.12](#k12-12)) | |
{{}{| Vista | Capítulos ([sección 12.5](#k12-5)) | Cmd+Shift+K |
}}| Vista   | Zoom: Acercar, Alejar                    | Cmd+=, Cmd+Menos|
| Vista   | Zoom: Zoom a la selección, Ajustar todo el proyecto| Z, 0|
| Vista | Velocidad de reproducción: 0.5x a 3x ([sección 2.3](#k2-3)) | |
| Ajustes | General... | Cmd+, |
| Ajustes | Audio/vídeo... | |
| Ajustes | Comandos de teclado... ([sección 15.5](#k15-5)) | Alt+K |
| Ajustes | Fundido cruzado al solapar (activar/desactivar) | |
{{| Ventana | Ventana de cabina | Cmd+Shift+B |
| Ventana | Capítulos | Cmd+Shift+K |
| Ventana | Ventana de vídeo | Cmd+9 |
| Ventana | Vídeo en: Automático, una pantalla externa, Como ventana, Mostrar código de tiempo ([sección 13.4](#k13-4)), Hardware de vídeo ([sección 13.5](#k13-5)) | |
}{| Ajustes | Suscripción... ([sección 1.4](#k1-4)) | |
}}
El menú Edición se describe en la [sección 6.4](#k6-4).

Proyecto nuevo, abrir, guardar, volver a la versión guardada, copias de seguridad y plantillas están {{en el botón **ARCHIVO** de la barra superior y en el menú Archivo.}{en el menú **ARCHIVO** de la barra superior.}}

## 3 Primeros pasos

Este capítulo te lleva del proyecto vacío a la primera grabación.

### 3.1 Crear y guardar un proyecto

1.  Elige **ARCHIVO** \> **Nuevo proyecto vacío** (Cmd+N). Para grabar solo una voz está **Nuevo proyecto con pista de voz**; para un podcast, **Nuevo desde plantilla** \> **Podcast (4 pistas, -16 LUFS)**. Cmd+O abre un proyecto existente.
2.  Guarda el proyecto enseguida con **ARCHIVO** \> **Guardar...** (Cmd+S){{, preferiblemente en un SSD con espacio suficiente.}{. Ponle un nombre. En el iPad, los proyectos están siempre en la carpeta `Projects` de la app; en la app Archivos la encuentras en **En mi iPad** \> **voyzSESSION**.}}

La app escribe las grabaciones directamente en la carpeta del proyecto. Si el proyecto aún no se ha guardado, la primera vez que pulses **REC** aparece el mensaje "La grabación necesita una carpeta de proyecto".

Si trabajas a menudo con la misma distribución de pistas, crea los proyectos nuevos con **ARCHIVO** \> **Nuevo desde plantilla** ([capítulo 15](#k15)).

### 3.2 Configurar el dispositivo de audio

1.  Haz clic en **A/V...** en la barra superior.
2.  {{En **SALIDA**, elige tu salida de auriculares o tu interfaz y, en **ENTRADA**, tu micrófono.}{El dispositivo lo determina iPadOS: si conectas una interfaz o un micrófono USB, la app lo usa automáticamente. Si la interfaz tiene varias entradas, eliges la entrada en la cabecera de pista ([sección 4.1](#k4-1)).}}
3.  Si te escuchas directamente a través de la interfaz (Direct Monitor en el aparato), deja activada la opción **Monitorización directa por hardware (silencia el monitor de software)**. Si no dispones de esa posibilidad, desactívala. Entonces te escuchas {{a través del software.}{a través de la app. Para ello necesitas auriculares, mejor con cable, porque Bluetooth retrasa el sonido. Por el altavoz del iPad se produciría un acople, así que ahí la app deja el micrófono en silencio.}}

Graba siempre con auriculares. Si reproduces por altavoces, el sonido del vídeo entra en el micrófono.

### 3.3 Ajustar el nivel del micrófono (control de nivel)

El control de nivel lo abres con **NIVEL** en la barra superior. Con el ajuste por defecto no aparece por sí solo al iniciar.

1.  {{Elige el micrófono arriba.}{Comprueba la entrada arriba.}}
2.  Di algunas frases con el volumen con el que vas a grabar después.
3.  Ajusta la preamplificación (gain) de la interfaz de modo que el indicador muestre "Nivel óptimo".

| Indicación | Nivel de pico | Qué hacer |
|---|---|---|
| Sin señal | por debajo de -50 dBFS | Comprobar el cable, la selección de micrófono y la alimentación phantom |
| Demasiado bajo | por debajo de -18 dBFS | Subir el gain en la interfaz |
| Nivel óptimo | -18 a -3 dBFS | Mantener el ajuste |
| Demasiado alto | por encima de -3 dBFS | Bajar el gain; de lo contrario la grabación se distorsiona |

En la misma ventana eliges el perfil de sonoridad, es decir, la norma para la que entregas, por ejemplo EBU/ARD-ZDF o Podcast. La casilla "No mostrar en el próximo inicio" viene marcada de fábrica. Si quieres que el control de nivel aparezca en cada inicio, desmarca la casilla o actívalo en Ajustes \> General.

### 3.4 Cargar un vídeo

{{1.  Haz clic en **ABRIR VÍDEO** o arrastra el archivo a la ventana.
2.  Se admiten MP4, MOV, M4V y MXF. WebM no se admite.
3.  Con un MXF, la app crea primero una copia de reproducción (proxy). Una barra de progreso muestra el proceso. La próxima vez que lo abras se reutiliza la copia.
}{1.  Toca **ABRIR VÍDEO** y elige el archivo, por ejemplo de iCloud Drive o de una memoria USB.
2.  Se admiten MP4, MOV y M4V. Los archivos MXF solo los abre la versión para Mac.
3.  La app copia el vídeo en su propia carpeta. Con archivos grandes, esto tarda un momento. La copia está en la app Archivos, en la carpeta `Videos` de la app; si ya no la necesitas, elimínala allí.
}}
Si el vídeo tiene más de dos pistas de audio{{, algo frecuente en MXF,}{,}} aparece la ventana "¿Qué pistas de audio quieres?":

- Marca cada pista que necesites. Por defecto no hay ninguna pista seleccionada.
- Con el corchete junto a una pareja (1+2, 3+4, etc.) creas dos pistas mono como una pista estéreo.
- **Elige el rol de cada fila:** Premezcla IT, Voz, Sonido directo, Música, Ambiente, Estadio o Efectos. El rol controla después AUTO MIX ([capítulo 7](#k7)).
- **Importar** adopta la selección. Si en cambio cierras la ventana, se cancela toda la importación.

Los vídeos con una o dos pistas de audio se adoptan sin preguntar y sin rol.

**Con una plantilla:** si el proyecto contiene pistas de reproducción vacías procedentes de una plantilla ([sección 15.4](#k15-4)), el sonido del vídeo va a esas pistas. La ventana aparece entonces ya rellenada, con las casillas y los roles como en la plantilla. Un aviso indica cuántas pistas van a las pistas existentes de la plantilla. Confirmas con **Importar**; así ves un número de pistas distinto en el material nuevo antes de que se aplique. Con vídeos de una o dos pistas de audio, la app asigna sin preguntar. Solo se rellena de antemano si el número de pista y el formato (mono o estéreo) coinciden con la plantilla; si no, se crean pistas nuevas como hasta ahora.

{{Una secuencia del montaje de vídeo la adoptas mediante un archivo AAF ([sección 3.5](#k3-5)).

}{}}{{### 3.5 Importar una secuencia del montaje (AAF)

Con Archivo \> **Importar AAF...** traes al proyecto abierto las pistas de audio de una secuencia del montaje de vídeo, por ejemplo de Avid Media Composer, Adobe Premiere Pro o DaVinci Resolve. Las pistas se añaden y cada clip queda en su posición de código de tiempo.

1.  Elige Archivo \> **Importar AAF...** y abre el archivo AAF.
2.  En la ventana "Importar AAF", decide si se aplica **Adoptar los niveles de clip del montaje**. Por defecto el conmutador está desactivado: el volumen de clip y los keyframes de nivel del montaje se ignoran, y AUTO MIX trabaja con el material en bruto. Si lo activas, actúan además de la nivelación de AUTO MIX, como línea de clip gain en la toma.
3.  Haz clic en **Importar**. La app lee la secuencia y decodifica los medios. Una barra de progreso muestra el proceso.
4.  Si los archivos multimedia no están en la ruta que figura en el AAF, aparece "Archivos multimedia no encontrados". Con **Elegir carpeta...** la app los busca en una carpeta y sus subcarpetas; con **Importar sin ellos** faltan los clips afectados.
5.  Comprueba los roles (ver más abajo) y confirma.

Los medios pueden estar incrustados en el AAF o vinculados como archivos aparte, también como MXF OP-Atom de Avid. Se adoptan los clips, los nombres de los clips, los fundidos, el pan de pista y la automatización de pan. Las parejas mono que forman una pista estéreo en el montaje se combinan en pistas estéreo. En un proyecto vacío, la app adopta el código de tiempo inicial de la secuencia. Si el proyecto ya contiene material, los clips se colocan según el código de tiempo del proyecto.

**Roles:** para que AUTO MIX trate las pistas correctamente, cada pista recibe un rol ([sección 7.1](#k7-1)).

- **Según los nombres de pista:** si una pista mono se llama, por ejemplo, "Voice", "Voiceover", "Narrator", "Sprecher" o "Kommentar", se convierte en pista de voz. Nombres como "Music", "Musik", "Atmo" o "FX" dan el rol correspondiente.
- **Según el contenido:** para las pistas sin rol en el nombre, la app escucha el audio y propone un rol en la ventana "Roles según el contenido": sonido directo, música, efectos o ambiente. El habla se propone siempre como sonido directo, porque la pista de voz para el texto en off suele crearse después, al grabar. Revisa las propuestas y cámbialas si es necesario. **Sin roles del contenido** importa estas pistas sin rol.
- **Clips sin voz en pistas de voz:** si en una pista de sonido directo o de voz hay un clip sin voz, por ejemplo un ruido o un tono de sala, AUTO MIX lo nivelaría como si fuera voz. La app enumera esos clips. Los clips marcados van a una pista propia con el rol adecuado. **Dejar los clips en sus pistas** lo adopta todo sin cambios.

Tras la importación, un informe resume lo que se ha adoptado y lo que no. No se adoptan, entre otras cosas, los efectos de clip y de pista, las alteraciones de tiempo (los clips se reproducen a velocidad original), el pan en clips sueltos ni las formas de fundido especiales, que se sustituyen por la forma estándar. En los clips con más de dos canales se adoptan los canales 1 y 2. La importación no es posible durante una grabación ni mientras se guarda.

}{### 3.5 Importar un proyecto Hindenburg

}}{{**Importar un proyecto Hindenburg:** Archivo \> **Importar proyecto Hindenburg...** añade del mismo modo un proyecto Hindenburg (archivo `.nhsx`) al proyecto abierto. También puedes arrastrar el archivo a la ventana.}{Archivo \> **Importar proyecto Hindenburg...** añade un proyecto Hindenburg (archivo `.nhsx`) al proyecto abierto.}}

- Se incorporan las pistas, las regiones con posición, duración y nombre, los fundidos, las regiones y pistas silenciadas, el panorama, los grupos de regiones, el texto existente con los hablantes y la bandeja.
- **Adoptar los niveles de las regiones y el volumen de las pistas** está desactivado de forma predeterminada{{, como con AAF}{}}. Si se activa, se incorporan los niveles de las regiones, las curvas de nivel y el volumen de las pistas.
- En un proyecto vacío se incorporan también los capítulos, los marcadores y los datos del episodio. Si el proyecto ya contiene material, los capítulos se convierten en marcadores.
- Las pistas Speak, Interview, Ambience y Music reciben su rol a partir del nombre.
- Los efectos y el solo no se incorporan. El informe tras la importación los indica.
- Los archivos de audio del proyecto deben estar disponibles. Si no, la aplicación pregunta por la carpeta.

### 3.6 Primera grabación

1.  En la cabecera de la pista de voz, haz clic en **R** para armar la pista. La tecla se ilumina en rojo.
2.  Pulsa **REC**{{ o la tecla R}{}}. Tras el pre-roll (**PRE**, por defecto 4 segundos) empieza la grabación.
{{3.  Detén la grabación y la reproducción con la barra espaciadora. **STOP REC** o la tecla R termina solo la grabación; la reproducción continúa.
4.  Con la barra espaciadora reproduces la grabación.}{3.  Detén la grabación y la reproducción con **PLAY/STOP**. **STOP REC** termina solo la grabación; la reproducción continúa.
4.  Con **PLAY/STOP** reproduces la grabación.

La grabación continúa si cambias a otra app o bloqueas el iPad. Mientras la app graba o reproduce, la pantalla no se apaga por sí sola. Una llamada termina la grabación; lo grabado hasta ese momento se conserva.}}

El [capítulo 4](#k4) describe la grabación en detalle, el [capítulo 7](#k7) la mezcla automática y el [capítulo 12](#k12) la exportación.

## 4 Grabar

Se graba en cada pista que esté armada. Puede haber varias pistas armadas a la vez, y cada una de ellas se oye, como en otras DAW.

### 4.1 Cabecera de pista

| Tecla | Nombre | Función |
|---|---|---|
| R | Armar | REC graba en esta pista.{{ Alt+clic actúa sobre todas las pistas.}{}} |
| I | Escuchar la entrada (INPUT ONLY) | Activado: la entrada se oye siempre, también durante la reproducción y sin R. Desactivado (Auto Input): con la pista armada, la entrada solo se oye con el transporte parado y durante la grabación. Solo se graba con R. |
| M | Silencio | Silenciar la pista |
| S | Solo | Oír solo esta pista |
| AC | AutoCut | Corta automáticamente la siguiente grabación en las pausas |
| MM      | Mic Mix | Mezcla automática de varios micrófonos: la pista que está hablando se mantiene, las demás se atenúan. Cada clic avanza un nivel (MM1 a MM3, luego desactivado) |
| IMPORT | Importar | Traer un archivo de audio a esta pista |
| Entrada | Selección de entrada | Entrada de la interfaz que va a la pista |

La tecla I aparece cuando la monitorización por hardware está desactivada{{, y siempre en las pistas cuya entrada es voyzSESSION Return.}{ ([sección 15.2](#k15-2)).}} También puedes activar y desactivar **R** e **I** durante la reproducción; el sonido sigue sin interrupción.

La tecla MM aparece en las pistas de voz y de sonido directo. Todas las pistas con MM forman un solo grupo, voz y sonido directo juntos. Actúa a partir de dos pistas, igual en la escucha que en la exportación. MM2 y MM3 dan a una pista prioridad sobre las pistas con MM1. En una pista estéreo cuentan los dos canales.{{ El cue hacia el locutor recibe las pistas sin esta atenuación.}{}} Si MM no se puede activar, el sidechain de la pista dependería de su propio grupo ([sección 8.6](#k8-6)); la aplicación lo indica.

Las pistas nuevas se crean con **+ Pistas**, encima de las cabeceras de pista. En la ventana **Pistas nuevas** eliges **Número** (1 a 16), **Formato** (mono o estéreo), **Rol** y **Salida** y haces clic en **Crear**. Las pistas de voz son siempre mono. Por defecto, la salida está en **Grupo del rol**: las pistas de voz van al grupo VOICE y las pistas con cualquier otro rol, al grupo IT. Si falta ese grupo, la pista nueva va al máster. Aquí solo eliges otra salida en el modo Manual ([sección 8.4](#k8-4)). Cada pista nueva recibe la siguiente entrada libre de la interfaz. Un proyecto tiene como máximo 32 pistas.

Con un clic derecho en la cabecera de pista o con la rueda dentada accedes a más comandos:

- **Renombrar ...**, **Salida** ([sección 8.4](#k8-4)), **Subir**, **Bajar**
- **Voz de referencia** (solo pistas de voz), combinar o separar en estéreo, **Vista**
- **Rol:** cambia el rol de la pista, también el de una pista de voz. Si una pista de voz recibe otro rol, se convierte en pista de reproducción. Esto no es posible con la pista de audio de un vídeo. Solo una pista mono puede convertirse en pista de voz.
- **Duplicar pista**, **Desactivar** o **Activar**, **Ocultar pista**, **Mostrar todas las pistas**, **Altura de pista** ([sección 6.9](#k6-9))
- **Renderizar en el sitio...** (solo en el modo Manual, [sección 12.11](#k12-11))
- **Eliminar pista**

Las pistas también se pueden mover arrastrando la cabecera de pista. {{Con Cmd+clic o Shift+clic seleccionas varias pistas.}{Para seleccionar varias pistas necesitas un teclado conectado: mantén pulsada la tecla Cmd o Shift y toca las cabeceras de pista.}} La última pista de voz no se puede eliminar. El color de una pista se cambia en el mezclador con un doble clic en el nombre de la pista.

### 4.2 Pre-roll, cuenta atrás y post-roll

- **PRE** (pre-roll) determina cuánto tiempo arranca el vídeo antes del punto de grabación. Se puede ajustar de 0 a 10 segundos; el valor por defecto es 4 segundos. Con un doble clic en el número introduces un valor.
- **POST** (post-roll) determina cuánto tiempo sigue la reproducción tras el final de una grabación en rango.
- Durante el pre-roll el botón hace una cuenta atrás (por ejemplo "**PRE** 3.2s") y después muestra **STOP REC**. Si lo pulsas durante el pre-roll, se cancela. Durante la grabación termina solo la grabación y la reproducción continúa: así puedes entrar y salir varias veces en una misma pasada. {{La barra espaciadora detiene ambas.}{**PLAY/STOP** detiene ambas.}}
- **REC durante la reproducción** graba de inmediato en el cursor de reproducción, sin salto y sin pre-roll (punch-in en marcha). El pre-roll solo se aplica al arrancar desde parado.
- Si se graba sobre una toma existente, la nueva grabación sustituye la parte solapada. Lo que queda antes y después se conserva. Una toma que la nueva grabación cubre por completo no se descarta. Pasa a la lista de tomas ([sección 4.6](#k4-6)).

**Cuenta atrás y streamer:** con un clic derecho en **PRE** eliges cómo se anuncia la entrada.

| Opción | Efecto |
|---|---|
| Clic cada segundo | Un clic en cada segundo del pre-roll (ajuste por defecto) |
| Tres pitidos (ADR) | Pitidos de 1 kHz a 3, 2 y 1 segundos antes de la entrada; el cuarto tono queda en silencio. Con un pre-roll más corto solo suenan los tonos restantes. |
| Sin cuenta atrás | Ningún sonido en el pre-roll |
| Streamer en la imagen | Una barra blanca recorre la imagen de izquierda a derecha durante el pre-roll y llega al borde derecho justo en la entrada |

{{La cuenta atrás también se oye en el cue, es decir, en la cabina y en el otro extremo de la grabación remota. El streamer aparece sobre la imagen en la ventana de cabina y en la ventana de vídeo. En la ventana principal recorre la franja de código de tiempo bajo el vídeo.}{El streamer recorre la franja de código de tiempo bajo el vídeo.}} La elección vale para todos los proyectos, igual que la duración del pre-roll.

### 4.3 Rango, loop y punch

Arriba, en la regla, hay una franja para un rango. Este rango sirve tanto para el loop como para la grabación en rango.

- **Crear un rango:** arrastra en la franja vacía. Arrastrar un borde cambia la longitud, arrastrar en el centro desplaza el rango y un doble clic lo elimina. El inicio, el final y la duración también se pueden introducir en la barra de navegación.
- **LOOP**{{ o la tecla L}{}} repite el rango. Si no hay ningún rango, la app usa la sección visible.
- **Grabar solo en el rango (punch):** un clic derecho en **REC** alterna entre "Grabar hasta STOP" y "Grabar en rango". En el segundo caso el rango se muestra en naranja, y la grabación empieza y termina exactamente en sus bordes. Si pulsas REC durante la reproducción antes del rango, la grabación espera a su inicio. Hasta entonces el botón muestra el tiempo de espera (por ejemplo "**PUNCH** 2.5s"). Dentro del rango la grabación empieza de inmediato. Si el cursor de reproducción está detrás del rango o justo antes de su final, la reproducción se detiene y la grabación arranca como desde parado, con pre-roll.

### 4.4 Voice Punch

Con **V-PUNCH** fijas mediante la voz el punto de entrada tras una equivocación:

1.  Pulsa **V-PUNCH**.
2.  Di las últimas palabras correctas antes de la equivocación.
3.  La app busca ese punto, coloca la entrada en la pausa siguiente, reproduce el pre-roll e inicia la grabación. A partir de ahí vuelves a locutar.

{{Con Shift+clic en **V-PUNCH** dices además}{Si mantienes pulsado **V-PUNCH**, puedes elegir en el menú **Reemplazar solo el error (di después cómo sigue)**. Entonces dices además}} las primeras palabras después del error. Entonces solo se sustituye la parte errónea, y el original continúa a continuación.

Requisitos: el proyecto está guardado, el prompter está visible, el transporte está parado, hay una pista de voz armada, el reconocimiento de voz de {{macOS}{iPadOS}} está permitido y la toma ya está transcrita.

### 4.5 Marcadores

| Manejo | Función |
|---|---|
| {{Alt+M o MK +}{MK + (teclado: Alt+M)}} | Poner un marcador en el cursor de reproducción |
{{| 1 a 9 |}{| Teclado: 1 a 9 |}} Poner un marcador en el puesto 1 a 9 |
{{| Shift+1 a 9 |}{| Teclado: Shift+1 a 9 |}} Saltar al marcador 1 a 9 |
| {{Alt+coma, Alt+punto}{MK con flecha (teclado: Alt+coma, Alt+punto)}} | Al marcador anterior o siguiente |
| Arrastrar la banderita | Mover el marcador |
| Clic en el rótulo | Nombrar el marcador |
| Doble clic en la banderita | Eliminar el marcador (se puede deshacer) |

**Marcadores de un archivo:** si un archivo WAV importado contiene marcadores, por ejemplo de una grabadora, la aplicación los coloca en su sitio e indica cuántos son. Deshacer quita primero solo los marcadores, la importación se mantiene.

**Marcas de tiempo para la automatización radiofónica:** un clic derecho en la banderita abre un menú. En **Marca de tiempo para la automatización radiofónica (cart)** eliges qué ocurre en ese punto, por ejemplo «Termina la intro, empieza la voz» o «Iniciar el siguiente elemento». El marcador lleva entonces el identificador como nombre, por ejemplo `INTe`. **Sin marca de tiempo** la retira. La [sección 12.8](#k12-8) explica cómo llegan las marcas de tiempo al archivo.

### 4.6 Tomas por zona de grabación (lista de tomas)

Si grabas el mismo punto varias veces, no se pierde ninguna pasada. Una toma que una grabación nueva cubre por completo pasa a la lista de tomas. Las tomas cubiertas solo en parte se recortan como hasta ahora. En la línea de tiempo suena siempre solo la última toma elegida.

Con un clic derecho en la toma abres el submenú **Tomas**. Detrás del nombre aparece el número de tomas, por ejemplo "Tomas (3)".

- Arriba del todo, con una marca, está la toma que suena en ese momento. Debajo siguen las demás tomas de esa zona de grabación.
- Un clic en otra toma la intercambia por la que suena. La toma elegida pasa a su posición de grabación y la anterior va a la lista. Siempre se intercambia una toma entera.
- **Valoración** da a la toma que suena de 1 a 5 puntos o **Sin valoración**. Los puntos aparecen en la lista como estrellas detrás del nombre.
- **Eliminar las demás tomas** elimina de la lista las demás tomas de esa zona de grabación. Sus archivos pasan a considerarse sin usar (bandeja de medios, grupo SIN USAR).

Todas estas acciones se pueden deshacer. La lista de tomas se guarda con el proyecto. Insertar tiempo y Eliminar y desplazar arrastran también las tomas de la lista. Duplicar pista solo copia la toma que suena. Mientras una pista tenga una lista de tomas, no se puede combinar en una pista estéreo ni separar. Para ello, elimina antes las demás tomas.

Si una toma más corta se intercambió por otra más larga, puede quedar un hueco detrás de ella, porque la toma más larga ya había recortado allí la grabación anterior.

## 5 Prompter{{, editor de guion y ventana de cabina}{ y editor de guion}}

El prompter muestra el texto durante la grabación y sigue la voz. El editor de guion muestra lo dicho como texto. Allí puedes editar el audio marcando palabras y eliminándolas.

### 5.1 Prompter

Con **CARGAR GUION** abres un archivo de texto en formato .txt, .rtf o .pdf (PDF solo con capa de texto). {{También puedes arrastrar el archivo a la ventana o pegar el texto con Cmd+V.}{También puedes tocar **EDIT** y pegar el texto.}}

Mientras hablas, {{el reconocimiento de voz de macOS}{el reconocimiento de voz de iPadOS}} escucha y hace avanzar la línea actual. {{Si te desplazas con la rueda del ratón,}{Si desplazas el texto con dos dedos,}} el seguimiento se detiene durante 8 segundos. Si el prompter no puede seguir la voz, por ejemplo porque falta la función de dictado, muestra un aviso. Si el dictado está desactivado {{en macOS, macOS envía}{en iPadOS, iPadOS envía}} el audio del micrófono a los servidores de Apple para reconocerlo, y el prompter sigue con retraso. Si está activado, {{el propio Mac}{el propio iPad}} reconoce la voz.

| Manejo | Función |
|---|---|
| LANG | Idioma del reconocimiento de voz, independiente del idioma de la app |
| EDIT / LISTO | Editar el texto directamente. Mientras tanto, el reconocimiento de voz se pausa. |
| A- / A+, Cmd+Menos / Cmd+Más / Cmd+0 | Tamaño de letra |
| Teclas de flecha | Una palabra adelante o atrás |
| Re Pág, Av Pág | 20 palabras adelante o atrás |
| Inicio | Al principio del texto |
| Clic en una palabra | La palabra pasa a ser la línea actual. Si el texto está vinculado a una grabación, la línea de tiempo también salta. |
| DE LA TOMA | Crea un texto de prompter a partir de la transcripción de una grabación |

### 5.2 Editor de guion

El editor de guion muestra la transcripción de todas las pistas de voz y de sonido directo, cada pista en su color. La transcripción se realiza {{en el propio Mac.}{en el propio iPad; tus grabaciones no se envían a ningún sitio.}} Empieza en cuanto el editor de guion está visible y abarca entonces también cada grabación nueva. Mientras está oculto, la app solo transcribe cuando una función necesita el texto (Voice Punch, **DE LA TOMA** en el prompter) o cuando está activado "Transcribir grabaciones automáticamente" en Ajustes \> General. Si un proyecto importado ya contiene una transcripción ([sección 3.5](#k3-5)), el editor de guion se abre solo.

{{}{**Cargar el modelo de voz:** para transcribir, la app necesita un modelo de voz. La primera vez pregunta "¿Cargar el modelo de voz?". **Cargar** descarga unos 720 MB de Internet, una sola vez y preferiblemente por wifi. Mientras tanto puedes seguir trabajando, y la descarga continúa aunque cambies de app. Después, la transcripción funciona sin Internet.

}}**Entrevistas importadas:** un archivo de audio importado tiene al principio "Sin rol", salvo que su nombre contenga una abreviatura como "OT" o "DX". Sin rol no se transcribe. Elige **Sonido directo** con el botón de rol de la cabecera de pista y la pista se transcribe ([sección 7.1](#k7-1)). Las pistas con otros roles, como música, efectos o ambiente, no se transcriben.

- **Transcribir** aparece mientras todavía no haya texto. Si solo falta el texto de algunas tomas, el botón se llama **Transcribir faltantes**.
- Un clic en una palabra coloca el cursor de reproducción en la pausa anterior a ella.
- **Editar el audio:** {{marca palabras arrastrando y pulsa Supr.}{marca palabras arrastrando, haz una pulsación larga en la selección y elige **Eliminar**.}} La app recorta el audio, coloca los cortes en las pausas más cercanas y cierra el hueco. La operación se puede deshacer en un solo paso. Solo se cortan las pistas de voz (Voz, Sonido directo), también con **Quitar muletillas**. La música, el ambiente y los efectos siguen sin corte; su automatización con los ducks del AUTO MIX, las curvas de grupo y AUX, los marcadores y los capítulos se desplazan con el habla. En un proyecto con vídeo el hueco se mantiene, para que el sonido siga con la imagen.
- **Mover frases:** {{marca palabras y pulsa Cmd+X (Cmd+C solo copia). Luego haz clic en la palabra delante de la que deben ir y pulsa Cmd+V.}{marca palabras, haz una pulsación larga en la selección y elige **Cortar** (**Copiar** las deja en su sitio). Luego haz una pulsación larga en la palabra delante de la que deben ir y elige **Pegar**.}} El texto y el sonido se mueven juntos, las pistas de voz abren espacio en ese punto y la música y el ambiente siguen sin corte. Con la frase se mueven también la atenuación de la música, la automatización y los marcadores y capítulos que haya en ese punto. En un proyecto con vídeo no se puede pegar en el texto; pega en la línea de tiempo.
- **Corregir una palabra:** doble clic en la palabra, cambia el texto y pulsa Return. Solo cambia el texto, no el audio.
- **Detectar hablantes:** si en una pista se oye a varias personas, haz clic en **Hablantes** y elige **Detectar hablantes** y después el número, de 2 a 6, o **Número desconocido**. Si hay varias pistas con texto, elige primero la pista. La detección se realiza {{en el propio Mac}{en el propio iPad}}. Después, el texto indica quién habla, por ejemplo "Hablante 1". Si dos voces se parecen, indica el número exacto.
- **Cambiar un nombre:** haz clic en el nombre, escribe el nuevo y pulsa Return. El nombre cambia en todo el proyecto. Dos hablantes con el mismo nombre cuentan como una sola persona.
- **Asignar hablante:** marca palabras, haz clic derecho y elige **Asignar hablante** y después un nombre o **Nuevo hablante**. Así corriges los pasajes en los que la detección se equivocó.
- **Poner cada hablante en su propia pista** (botón **Hablantes**) reparte la pista por personas. Las pistas nuevas llevan el nombre de los hablantes y adoptan los ajustes de la pista original. Las posiciones en la línea de tiempo no cambian. **Quitar los nombres de los hablantes** retira los nombres de esa pista.
- Cuando el editor de guion es estrecho, el botón **Hablantes** está oculto. En ese caso, abre el menú con un clic derecho en el texto.
- **Quitar muletillas** busca muletillas como "eh"; **Buscar texto** encuentra pasajes en la transcripción.
- **TEXT EXPORT** guarda la transcripción o subtítulos (SRT, VTT, TXT, JSON).
- **Tapar con pitido** y **Distorsionar voz:** marca palabras y elige el comando con el clic derecho ([sección 6.14](#k6-14)).

Los tiempos de las palabras sirven como orientación. Para cortes muy precisos conviene escuchar el resultado.

{{### 5.3 Ventana de cabina

La ventana de cabina (Ventana \> Ventana de cabina, Cmd+Shift+B) está pensada para un monitor en la cabina del locutor, conectado por HDMI. Muestra a la izquierda el prompter y a la derecha la imagen con código de tiempo. Durante la grabación aparece un marco rojo; durante el pre-roll el código de tiempo se pone rojo. El prompter de la ventana de cabina va sincronizado con el prompter de la ventana principal. Si hay una segunda pantalla conectada, la ventana se abre allí a pantalla completa.

}{}}## 6 Edición en la línea de tiempo

La línea de tiempo muestra todas las pistas y siempre está visible en la ventana principal. Gana espacio si ocultas las áreas de encima o arrastras el separador hacia arriba ([sección 2.2](#k2-2)). Aquí cortas, desplazas y aplicas fundidos a las tomas.

### 6.1 Editar tomas

{{La mitad superior y la mitad inferior de una toma reaccionan de forma distinta:

| Zona | Al arrastrar |
|---|---|
| Mitad inferior | Mover la toma |
| Mitad superior | Marcar un rango de selección amarillo dentro de la toma |
| Borde izquierdo o derecho | Acortar o alargar la toma (recortar) |
| Tirador de fundido en la esquina | Ajustar el fundido de entrada o de salida |
| Superficie libre de una pista | Abrir un rango de tiempo sobre varias pistas ([sección 6.3](#k6-3)) |

- Cmd+clic añade tomas a la selección; Cmd+A selecciona todas las tomas.
}{**Arrastrar** mueve una toma, da igual por dónde la agarres, también a otra pista. **Tocar** la selecciona y muestra sus tiradores:

| Tirador de la toma seleccionada | Efecto |
|---|---|
| Arrastrar la barra del borde izquierdo o derecho | Acortar o alargar la toma (recortar) |
| Arrastrar el punto redondo junto al borde | Ajustar el fundido de entrada o de salida |
| Tocar el botón con el valor en dB | Ajustar el clip gain ([sección 6.8](#k6-8)) |
| Tocar **M** | Silenciar la toma |
| Tocar **X** | Eliminar la toma |
| Arrastrar en la mitad superior | Marcar un rango de selección amarillo dentro de la toma |

Si una toma es muy baja o muy estrecha, no caben todos los botones. Amplía entonces la vista con dos dedos o haz una pulsación larga en la toma: el menú contiene todos los comandos. Arrastrar en la superficie libre de una pista abre un rango de tiempo ([sección 6.3](#k6-3)).

- Para seleccionar varias tomas necesitas un teclado conectado: mantén pulsada la tecla Cmd y toca las tomas. Edición \> **Seleccionar todo** selecciona todas las tomas.
}}- Con la tecla Control o Shift pulsada, una toma arrastrada solo cambia de pista y su posición temporal no varía. En la regla aparece entonces "TIEMPO BLOQUEADO".
- Al arrastrar, la toma se ajusta a la cuadrícula ([sección 6.5](#k6-5)). Con la tecla Alt pulsada no se ajusta.
- Cmd+flecha arriba o abajo mueve la toma a la pista vecina; con Shift se crea una copia.
- Flecha izquierda o derecha desplaza la selección un fotograma; con Shift, un segundo.
- Una toma con la posición bloqueada no se puede mover ([sección 6.6](#k6-6)).

### 6.2 Cortar, eliminar, copiar

{{}{Con el dedo, haz una pulsación larga en una toma: **Dividir aquí** la divide en ese punto; en el mismo menú están Eliminar, Silenciar y los demás comandos. Cortar, Copiar, Pegar y Eliminar están también en el menú principal, en **Edición**. Con un teclado conectado se aplican estos atajos:

}}| Comando | Atajo de teclado |
|---|---|
| Dividir en el cursor de reproducción o recortar el rango de selección | Cmd+E |
| Cortar | Cmd+X |
| Copiar, pegar | Cmd+C, Cmd+V |
| Eliminar | Supr o Retroceso |
| Duplicar | Cmd+D |
| Silenciar la toma | M |
| AutoCut (quitar silencios) | S |
| Recortar el inicio hasta el cursor de reproducción, Recortar el final desde el cursor de reproducción | Q, W |
| Guardar la selección en la bandeja 1 a 9 ([sección 6.11](#k6-11)) | Cmd+Alt+1 a 9 |
| Deshacer, rehacer | Cmd+Z, Cmd+Shift+Z |

- **Copiar** y **Cortar** actúan sobre un rango de tiempo, si hay uno elegido; si no, sobre todas las tomas seleccionadas. De un rango de tiempo solo se toma el fragmento que está dentro del rango. Varias tomas conservan su posición relativa, también entre varias pistas.
- **Cortar** y **Eliminar** quitan el fragmento del rango de tiempo. El hueco se queda, nada se desplaza. Si no hay ningún rango de tiempo elegido, {{Supr elimina}{el comando elimina}} las tomas seleccionadas.
- **Pegar** inserta el contenido al principio del rango de tiempo elegido; si no hay ninguno, en el cursor de reproducción. La pista de destino es la pista superior del rango de tiempo; si no, la pista seleccionada; si no, la pista de la toma seleccionada. Los contenidos de varias pistas ocupan las pistas visibles de debajo en el mismo orden. Lo pegado sobrescribe lo que hay debajo. Si no hay pistas suficientes, la app avisa "No hay suficientes pistas bajo la pista de destino para pegar".
- **Q** recorta la toma desde su inicio hasta el cursor de reproducción, **W** desde el cursor de reproducción hasta su final. Ambas actúan sobre las tomas seleccionadas bajo el cursor de reproducción; si no, sobre la toma bajo el cursor de reproducción en cada pista seleccionada. Sin Shuffle el hueco se mantiene, con Shuffle la pista se desplaza ([sección 6.3](#k6-3)).

Los fragmentos divididos reciben nombres consecutivos, por ejemplo "Take 3-01" y "Take 3-02".

El clic derecho en una toma ofrece, entre otras cosas: **Renombrar ...**, **Reemplazar audio...**, **Exportar región como archivo...** ([sección 12.10](#k12-10)), **Silenciar**, **Eliminar silencios (AutoCut)**, **Quitar selección**, **Conservar solo la selección**, **Fundido / Fundido cruzado (F)**, **Dividir aquí**, **Activar estiramiento - luego arrastra el borde**, los comandos de clip gain ([sección 6.8](#k6-8)), **Tapar con pitido** y **Distorsionar voz** ([sección 6.14](#k6-14)), **Tomas** ([sección 4.6](#k4-6)), **Posicionar...**, **Mover a la marca de tiempo original**, **Buscar canales de la grabadora de campo...**, **Bloquear posición**, **Poner el punto de sincronía aquí**, las formas de fundido, **Mover toma**, **Copiar toma** y **Eliminar**. Un clic derecho en un lugar vacío ofrece "Insertar audio aquí...".

### 6.3 Rango de tiempo sobre varias pistas

Si arrastras en un lugar libre de una pista, se crea un rango de tiempo. Si al hacerlo arrastras hacia arriba o hacia abajo sobre otras pistas, el rango vale para todas esas pistas. El rango de selección amarillo dentro de una toma también se puede arrastrar sobre otras pistas. Entonces se convierte en un rango de tiempo sobre varias pistas. El rango aparece en amarillo en toda la altura de la pista.

- Un clic corto sin arrastrar solo fija el cursor de reproducción.
{{- Shift+clic amplía el rango hasta el punto y la pista en que haces clic.
}{}}- Cualquier otro clic anula el rango.
- Las pistas ocultas no forman parte del rango.
- El inicio y el final se ajustan a la cuadrícula; con Alt, no.

Un clic derecho dentro del rango abre un menú con **Cortar**, **Copiar**, **Eliminar**, **Eliminar y desplazar** e **Insertar tiempo**. Los mismos comandos están en el menú Edición.

**Eliminar y desplazar** quita el rango de tiempo de todo el proyecto. Todo lo que hay detrás se desplaza hacia delante, en todas las pistas, aunque el rango solo se haya arrastrado sobre algunas pistas. Se desplazan también las tomas, las curvas de automatización de pistas, grupos, buses AUX, máster y VCA{{, la automatización de plug-ins}{}}, los marcadores y los capítulos. Un marcador dentro del rango eliminado pasa a su inicio.

**Insertar tiempo** es lo contrario. En el borde inicial del rango se inserta silencio con la duración del rango, también para todo el proyecto. Las tomas que pasan por el borde inicial se dividen allí y la parte derecha se desplaza hacia atrás. La automatización, los marcadores, los capítulos y las tomas de la lista de tomas se desplazan con ellas.

Cada uno de los dos comandos es un solo paso de deshacer. El vídeo no se desplaza; la app lo indica. Si detrás del borde inicial hay tomas con la posición bloqueada, la app no ejecuta el comando y avisa "... regiones bloqueadas se moverían - desbloquéalas primero". Si no hay ningún rango elegido, avisa "Selecciona primero un rango - arrastra sobre las pistas". Un rango de selección amarillo dentro de una toma también cuenta como rango de tiempo.

**Shuffle:** el botón **SHUFFLE** de la barra de transporte, junto al botón de la cuadrícula, activa y desactiva el modo de edición Shuffle, igual que Edición \> **Shuffle**. Cuando está activo, su texto es azul. En modo Shuffle, **Eliminar** y **Cortar** cierran el hueco, **Pegar** abre espacio, y **Q** y **W** recortan sin dejar hueco. A diferencia de **Eliminar y desplazar**, solo se desplazan las pistas afectadas: en un rango de tiempo, sus pistas; con tomas seleccionadas, las pistas de esas tomas. Las demás pistas, los marcadores, los capítulos, los grupos y los buses AUX no se mueven. Al pegar, todas las pistas de destino se desplazan la longitud de lo copiado para seguir sincronizadas. Una toma bloqueada detrás de la edición impide que su pista se desplace. En un proyecto con vídeo, la imagen no se mueve y la app lo indica. Cada comando es un paso de deshacer. El ajuste se guarda con el proyecto.

### 6.4 Menú Edición e historial de deshacer

{{El menú **Edición** de la barra de menús contiene los mismos comandos que las teclas. Menú y teclas activan la misma función.}{El menú **Edición** lo abres en el menú principal (tres líneas arriba a la izquierda).}}

- **Deshacer** y **Rehacer** nombran el paso del que se trata, por ejemplo "Deshacer: Mover región". Los pasos sin nombre propio se llaman "Edición".
- **Historial de deshacer** muestra los pasos numerados, el más reciente arriba. Un clic en una entrada deshace todos los pasos hasta ella incluida. Debajo, bajo "{{Deshecho - haz clic para rehacer}{Deshecho - toca para rehacer}}", están los pasos deshechos. Un clic los rehace hasta esa entrada.
- **Cortar**, **Copiar**, **Pegar** y **Eliminar** actúan como se describe en la [sección 6.2](#k6-2). **Pegar** está en gris mientras no se haya copiado nada.
- **Eliminar y desplazar** e **Insertar tiempo** solo están activos con un rango de tiempo elegido ([sección 6.3](#k6-3)).
- **Seleccionar todo** selecciona todas las tomas.
- **Posicionar...**, **Bloquear posición** y **Poner el punto de sincronía en el cursor de reproducción** actúan sobre la toma seleccionada ([sección 6.6](#k6-6)).
- **Ajustar a la cuadrícula** activa y desactiva la cuadrícula ([sección 6.5](#k6-5)).
- **Tapar con pitido**, **Distorsionar voz** y **Tapar palabras con pitido...** sustituyen pasajes por un pitido o por una voz distorsionada ([sección 6.14](#k6-14)).
- **Shuffle** activa y desactiva el modo de edición Shuffle ([sección 6.3](#k6-3)).
- **Preescuchar el corte** reproduce hasta el rango seleccionado, lo salta y sigue ([sección 6.15](#k6-15)).
- **Agrupar regiones** y **Desagrupar** unen las regiones seleccionadas o las vuelven a separar ([sección 6.15](#k6-15)).

### 6.5 Cuadrícula y ajuste

{{En la barra de transporte, detrás de los conmutadores basculantes del zoom,}{En la fila inferior de la barra de transporte}} está el botón de cuadrícula. Muestra el valor de cuadrícula: **FRM** para un fotograma, **SEC** para un segundo, **10 S** para diez segundos, **MIN** para un minuto. Si la cuadrícula está activada, el texto es azul; si no, gris. Un clic abre el menú:

| Entrada                                           | Efecto |
|---------------------------------------------------|--------|
| Ajustar                                           | Cuadrícula activada o desactivada |
| 1 fotograma (25), 1 segundo, 10 segundos, 1 minuto | Valor de cuadrícula. Mover, recortar, rangos de tiempo, cursor de reproducción, marcadores, fundidos y puntos de curva se ajustan a este valor. El número tras "fotograma" es la velocidad de fotogramas del proyecto. Elegir un valor activa a la vez la cuadrícula. |
| Ajustar a regiones y marcadores                   | El imán: los bordes de región, los marcadores, los límites de rango y el cursor de reproducción atraen cuando están cerca, también con la cuadrícula desactivada. |
| Cuadrícula relativa (mantener el desfase respecto a la cuadrícula) | Al mover una región, esta salta en pasos de cuadrícula y mantiene su desfase respecto a la cuadrícula. |

De fábrica, la cuadrícula está desactivada y el imán activado. Con la tecla Alt pulsada arrastras libremente. Al estirar es al revés: el borde se mueve libremente y con Alt se ajusta. Si una toma tiene un punto de sincronía, al moverla se ajusta el punto de sincronía y no el inicio de la toma. El ajuste se guarda con el proyecto; los proyectos de versiones anteriores se comportan como antes.

### 6.6 Posicionar, bloquear posición, punto de sincronía y hora original

**Posicionar:** con un clic derecho en la toma y **Posicionar...**, o con Edición \> **Posicionar...**, abres la ventana "Posicionar región". En **Inicio** introduce la nueva posición en el formato del contador de posición y confirma con **Aceptar**. Si la toma tiene un punto de sincronía, aparece además el campo **Punto de sincronía**. Si cambias este campo, el punto de sincronía queda después en el tiempo introducido. La toma posicionada sobrescribe lo que hay debajo en el nuevo lugar.

**Hora original (marca de tiempo BWF):** un archivo WAV o BWF importado con marca de tiempo recuerda la hora del día en que se grabó su primera muestra. El archivo se coloca como hasta ahora en el cursor de reproducción.

- La ventana "Posicionar región" muestra entonces "Marca de tiempo original:" con la hora. El botón **Hora original** lleva la toma allí.
- En el menú del clic derecho de la toma aparece **Mover a la marca de tiempo original**.
- La posición se calcula a partir del código de tiempo inicial del proyecto (botón **PROYECTO...**, [sección 15.3](#k15-3)). Si la marca de tiempo está antes del inicio del proyecto, la app avisa "La marca de tiempo original está antes del inicio del proyecto." y la opción aparece en gris.

**Bloquear posición:** **Bloquear posición** en el menú del clic derecho o en el menú Edición bloquea la posición temporal de la toma. Delante del nombre aparece un candado. Una toma bloqueada no se puede arrastrar, ni mover con las flechas, ni posicionar, ni mover a la hora original. Eliminar y desplazar, Insertar tiempo y Reconform no se ejecutan mientras haya tomas bloqueadas que tendrían que moverse. Otro clic en **Bloquear posición** quita el bloqueo. Si hay varias tomas seleccionadas y una de ellas está libre, el comando del menú Edición las bloquea todas. Si todas están bloqueadas, las libera todas.

**Punto de sincronía:** el punto de sincronía marca un punto concreto de la toma, por ejemplo el arranque de una palabra. Ponlo con un clic derecho en el lugar deseado y **Poner el punto de sincronía aquí** o con Edición \> **Poner el punto de sincronía en el cursor de reproducción**. En el segundo caso, el cursor de reproducción tiene que estar dentro de la toma. El punto de sincronía aparece como una línea vertical con un triángulo en el borde superior. Se queda en su lugar del audio aunque recortes la toma. Puedes quitarlo con un clic derecho y **Quitar el punto de sincronía**.

Posicionar, bloquear y el punto de sincronía se pueden deshacer y se guardan con el proyecto.

### 6.7 Fundidos y fundidos cruzados

{{- **Tecla F:** marca un rango al principio o al final de una toma y pulsa F. Se crea un fundido. Si la marca abarca el límite entre dos tomas, se crea un fundido cruzado.}{- **En la toma:** toca la toma y arrastra hacia dentro el punto redondo junto al borde. Se crea un fundido.
- **A partir de una selección:** marca un rango al principio o al final de una toma, haz una pulsación larga en él y elige **Fundido / Fundido cruzado (F)**. Si la selección abarca el límite entre dos tomas, se crea un fundido cruzado.}}
- **Solapar:** si una toma se arrastra sobre otra, se crea automáticamente un fundido cruzado sobre el solapamiento. Si queda completamente dentro de otra toma, ambos bordes reciben un fundido cruzado de 50 ms. Esta función se desactiva en Ajustes \> Fundido cruzado al solapar. La toma arrastrada sobrescribe entonces la que está debajo.
- La duración de un fundido cruzado {{se cambia arrastrando}{se cambia tocando una de las dos tomas y arrastrando después}} los bordes de la casilla del fundido cruzado.
- **Forma del fundido:** si una toma tiene un fundido, con un clic derecho eliges la curva en **Forma del fundido de entrada** o **Forma del fundido de salida**: **Estándar**, **Lineal**, **Potencia constante**, **Exponencial** o **Logarítmica**. En un fundido cruzado, la forma vale para ambos lados. La reproducción y la exportación usan la misma forma, y la línea de tiempo la dibuja así.

### 6.8 Clip gain

{{Abajo a la izquierda de cada toma hay un pequeño control. Arrastrarlo hacia arriba o hacia abajo sube o baja el volumen de toda la toma; con Shift, en pasos finos. Un doble clic restablece la corrección.}{Toca la toma y después el botón con el valor en dB. En la ventana que se abre subes o bajas el volumen de toda la toma, o restableces la corrección.}}

{{En la línea de clip gain de la toma pones puntos con un clic,}{Con **Editar la línea**, en la misma ventana, desbloqueas la línea de clip gain: pones puntos con un toque,}} los arrastras al nivel deseado y los eliminas con un doble clic. Así se pueden subir o bajar palabras sueltas. La línea de AUTO MIX y tu propia corrección se superponen como dos capas. Con un clic derecho en la toma, **Restablecer corrección de clip gain** restablece tu propia corrección y **Quitar clip gain de AUTO MIX** quita la capa de AUTO MIX.

**Normalizar clip gain:** con un clic derecho y **Normalizar clip gain...** llevas una toma a un valor objetivo.

1.  Elige el **Método**: **Pico (dBFS)** o **Sonoridad (LUFS)**.
2.  En **Objetivo**, introduce el valor entre -60 y 0. Se proponen -1 dBFS o -23 LUFS. Después, la ventana propone el último valor usado.
3.  Si la toma {{en la que has hecho clic}{que has tocado}} forma parte de una selección de varias tomas, el comando actúa sobre todas. En **Modo** eliges entonces **Cada región por separado** o **Todas las regiones juntas**. Juntas cambia todas las tomas en la misma cantidad y se conserva su relación de volumen.
4.  Confirma con **Aceptar**.

La toma se mide tal como suena antes del channel strip y del fader, es decir, con la línea de clip gain. Los fundidos no cuentan. El resultado se escribe como corrección propia, aparece después en el control y se puede deshacer o quitar con **Restablecer corrección de clip gain**. El AUTO MIX la respeta. Las tomas en silencio o demasiado cortas para una medición de sonoridad se omiten. Si el margen de la línea de clip gain no alcanza, la app avisa "limitado por el rango de clip gain".

El menú solo aparece en la vista de forma de onda de la pista. En la vista Volumen, el clic derecho solo ofrece restablecer la automatización.

### 6.9 Duplicar, ocultar y desactivar pistas, altura de pista

Los siguientes comandos están en el menú del clic derecho de la cabecera de pista.

- **Duplicar pista** crea justo debajo de la pista una copia con todos los ajustes y todas las tomas. La copia se llama como el original con ".dup" al final. La lista de tomas no se copia.
- **Desactivar** silencia la pista en la reproducción, en la exportación y en el AUTO MIX. La pista se oscurece y lleva el rótulo "DESACTIVADA". Una pista desactivada no se puede armar. **Activar** lo deshace. Ambos se pueden deshacer también {{con Cmd+Z}{con Deshacer}}.
- **Ocultar pista** quita la pista de la línea de tiempo. Sigue sonando. Bajo la pista anterior, una línea azul indica que allí hay una pista oculta. **Mostrar todas las pistas** las vuelve a mostrar. Entre paréntesis aparece cuántas pistas están ocultas.
- **Altura de pista** ajusta la altura de esa pista: **Pequeña**, **Medio**, **Grande** o **Muy grande**. **Altura común** vuelve a seguir la altura de todas las pistas ([sección 6.10](#k6-10)).

Ocultar y la altura de pista solo cambian la vista y no son pasos de deshacer. Los cuatro ajustes se guardan con el proyecto.

### 6.10 Zoom y vista

| Función | Manejo |
|---|---|
{{| Zoom del eje de tiempo | Conmutador basculante a la izquierda de la barra de transporte, Cmd+= y Cmd+Menos, Cmd+rueda del ratón |
| Mostrar todo el proyecto | Tecla 0 |
| Zoom a la selección | Tecla Z |
| Altura de todas las pistas | Segundo conmutador basculante, Control+Alt+flecha arriba/abajo, Alt+rueda del ratón |
| Altura de una pista | Clic derecho en la cabecera de pista, Altura de pista |
| Ampliar la forma de onda | Cmd+Alt+flecha arriba/abajo, Shift+Alt+rueda del ratón |
| Al principio, al final | Return, Fin |
| Bobinar | Coma, punto (1 segundo cada vez) |

}{| Zoom del eje de tiempo | Separar o juntar dos dedos en horizontal (teclado: Cmd+= y Cmd+Menos) |
| Mostrar todo el proyecto | Vista \> Ajustar todo el proyecto (teclado: 0) |
| Zoom a la selección | Vista \> Zoom a la selección (teclado: Z) |
| Altura de todas las pistas | Separar o juntar dos dedos en vertical |
| Altura de una pista | Pulsación larga en la cabecera de pista, Altura de pista |
| Desplazarse | Arrastrar con dos dedos |
| Al principio, al final | Botones \|\<\< y \>\>\| de la barra de transporte |

**Más pistas de un vistazo:** si arrastras hasta abajo del todo el separador que hay sobre la línea de tiempo, las pistas se hacen más bajas en lugar de salirse de la pantalla.

}}Bajo las pistas aparece de fábrica el carril **Curva de sonoridad**, que muestra lo fuerte que suena la mezcla terminada a lo largo del tiempo ([sección 12.12](#k12-12)).

### 6.11 Bandeja de medios

**MEDIOS** en la barra superior abre la bandeja de medios (lista de medios). Contiene todo el material del proyecto en los grupos IMPORTADO, SONIDO DEL VÍDEO, GRABACIONES y SIN USAR.

- **IMPORT** {{trae archivos}{trae un archivo}} a la bandeja, pero todavía no a una pista. Los formatos posibles son WAV, BWF, AIFF, FLAC, OGG, MP3, M4A, AAC y CAF. Los archivos importados conservan su nombre original.
{{- **Preescucha:** deja el puntero del ratón un momento sobre una fila o usa las teclas de flecha. La barra espaciadora inicia y detiene; Esc termina.}{- **Preescucha:** toca una fila. Otro toque la detiene.}}
- **Colocar:** un doble clic coloca el archivo en el cursor de reproducción de la pista seleccionada. {{También puedes arrastrar el archivo a la línea de tiempo.}{O arrastra el archivo con el dedo hacia un lado y después a una pista. Al deslizar en vertical se desplaza la lista.}}
- Las regiones aparecen sangradas debajo de su archivo. Un clic muestra la región en la línea de tiempo; al arrastrar se coloca solo esa región.
- **Con clic derecho:** Importar a la pista seleccionada,{{ Mostrar en el Finder,}{}} Quitar de la lista de medios, Quitar material sin usar.

**Bandeja 1 a 9 y favoritos:** {{Cmd+Alt+1 a 9 (también Edición \> **Guardar la selección en la bandeja**) guarda}{Edición \> **Guardar la selección en la bandeja** (teclado: Cmd+Alt+1 a 9) guarda}} la selección de la línea de tiempo como copia en la bandeja 1 a 9, igual que copiar: una región, varias regiones o un rango en varias pistas. El original se mantiene, y el portapapeles también. Las bandejas están arriba en la bandeja de medios. Un doble clic inserta la entrada en el cursor de reproducción a partir de la pista seleccionada y sigue el botón **SHUFFLE** como pegar; deshacer la retira en un paso. Clic derecho: Insertar en el cursor de reproducción, Renombrar, Añadir a favoritos, Quitar de la bandeja. Un clic derecho en el encabezado cambia el nombre del grupo. Solo se guarda el fragmento, con nombre, nivel, fundidos, corrección de clip gain y texto, dentro del proyecto. Los **FAVORITOS** están disponibles en todos los proyectos; un favorito eliminado se lleva sus archivos. Las entradas de la bandeja no se pueden arrastrar a la línea de tiempo.

Sin la bandeja también es posible: {{selecciona una pista y pulsa la tecla I. El archivo elegido se inserta en el cursor de reproducción.}{toca **IMPORT** en la cabecera de pista. El archivo elegido se inserta en esa pista, en el cursor de reproducción.}}

### 6.12 Buscar canales de la grabadora de campo

En reportajes y documentales, a menudo una grabadora de campo graba junto a la cámara, por ejemplo micrófonos de solapa y pértiga como BWF multicanal. voyzSESSION PRO encuentra los canales correspondientes a una toma mediante la marca de tiempo BWF y los crea como pistas propias.

1.  Haz clic derecho en la toma y elige **Buscar canales de la grabadora de campo...**. La opción solo aparece en tomas con marca de tiempo BWF ([sección 6.6](#k6-6)). En tomas estiradas aparece en gris.
2.  En la ventana "Elegir la carpeta con los archivos de la grabadora de campo", indica la carpeta. La app la examina con sus subcarpetas en segundo plano. La búsqueda se puede cancelar.
3.  Se encuentran los archivos WAV y BWF cuyo tiempo de grabación cubre al menos la mitad de la toma. La ventana "Canales de la grabadora de campo" muestra por archivo el nombre con cinta, escena y toma y, debajo, una casilla por canal con el nombre del canal tomado del archivo. Si falta un nombre, aparece "archivo canal 1", etc.
4.  Marca los canales que quieras y haz clic en **Crear pistas**.

Cada canal elegido se convierte en una pista mono justo debajo de la pista de la toma. Su región cubre exactamente el periodo de la toma y queda alineada con ella con precisión de muestra. El audio se guarda con el proyecto. Todo ello es un solo paso de deshacer. Los archivos con una frecuencia de muestreo distinta de la del proyecto se omiten con un aviso. Si la app no encuentra ningún archivo adecuado, avisa "Ningún archivo de la grabadora cubre esta región".

### 6.13 Reconform: adaptar el proyecto a un montaje modificado

Si el montaje de imagen cambia después de haber grabado, Reconform adapta el proyecto a la nueva versión. Para ello necesitas la EDL de imagen de la versión antigua y de la nueva en formato CMX3600.

1.  Elige Archivo \> **Reconform...**.
2.  Elige primero la EDL de imagen antigua y luego la nueva.
3.  La ventana "Reconform" resume los cambios: cuántos eventos de imagen tienen ambas versiones, cuántos tramos se mueven y cuántos de ellos cambian de orden, cuánto se ha eliminado del montaje y cuántos puntos son nuevos.
4.  Haz clic en **Aplicar** o cierra sin cambios con **Cancelar**.

La asignación se hace mediante el material de origen: cinta, nombre del clip y código de tiempo de origen. Por eso las escenas acortadas, alargadas, eliminadas, insertadas y reordenadas se tratan igual.

- Las tomas, la automatización de todas las pistas y buses, los marcadores y los capítulos se mueven con su imagen al nuevo lugar.
- Las tomas que están sobre un punto de corte modificado se dividen allí.
- El material de tramos eliminados del montaje se elimina.
- Cada punto nuevo del montaje recibe un marcador "Nuevo en el montaje". Allí hay que volver a grabar la locución.
- El audio del montaje, es decir, el audio del vídeo y las pistas del archivo de vídeo, no se mueve. Carga después la nueva versión del vídeo y su audio se volverá a cargar.

Después, la app indica cuántas regiones se han movido, dividido y eliminado y cuántos marcadores son nuevos. Reconform es un único paso de deshacer.

Requisitos: el código de tiempo inicial y la velocidad de fotogramas del proyecto encajan con la EDL (botón **PROYECTO...**). Si los tiempos no encajan, la app avisa "Los tiempos de la EDL no encajan con el código de tiempo inicial del proyecto - compruébalo en la ventana del proyecto". Si hay tomas con la posición bloqueada en el camino, Reconform se interrumpe con un aviso. Durante una grabación o al guardar, Reconform no es posible.{{ Todavía no se admite un archivo AAF como entrada.}{}}

### 6.14 Tapar pasajes con pitido y distorsionar la voz

Puedes sustituir palabras sueltas o pasajes enteros por un pitido o reproducirlos con una voz distorsionada. La app corta el pasaje y coloca una región nueva en su lugar. La duración y la posición no cambian. {{Cmd+Z deshace el paso.}{Deshacer anula el paso.}}

1.  Selecciona el pasaje: palabras en el editor de guion, un rango de tiempo o una o varias tomas en la línea de tiempo.
2.  Elige **Tapar con pitido** o **Distorsionar voz** con el clic derecho. Para una selección en la línea de tiempo, los mismos comandos están en el menú **Edición**.

**Distorsionar voz** ofrece seis sonidos: **Más grave**, **Más aguda**, **Intensa**, **Dos voces**, **Robot** y **Susurro**.

**Tapar palabras con pitido...** busca palabras en la transcripción. Escribe una o varias, separadas por comas. La lista muestra todas las coincidencias con su tiempo y su contexto; un clic en una línea salta a ese punto. Las palabras completas están marcadas, las partes de palabras no. Solo el botón de abajo a la derecha sustituye los pasajes marcados. El comando necesita una transcripción ([sección 5.2](#k5-2)).

En la transcripción, un pasaje con pitido aparece como `[Beep]`, también en los subtítulos y textos exportados.{{ En AAF y AES31, el pasaje sustituido queda en silencio en el archivo de audio incluido.}{}}

Ten en cuenta dos puntos si un pasaje debe permanecer en secreto:

- La grabación original se queda en la carpeta del proyecto. En ese caso entrega la exportación, no el proyecto.
- Una voz distorsionada es más difícil de reconocer, pero no es anónima. La forma de hablar, el acento y la elección de palabras se mantienen.

### 6.15 Preescuchar el corte y agrupar regiones

**Preescuchar el corte:** selecciona lo que quieres cortar: un rango de tiempo sobre las pistas, o una o varias regiones. {{Pulsa **Alt+Espacio** o elige Edición \> **Preescuchar el corte**.}{Elige Edición \> **Preescuchar el corte** (teclado: Alt+Espacio).}} La reproducción empieza el tiempo PRE antes del rango ([sección 4.2](#k4-2)), salta el rango y sigue hasta que la detengas. Todas las pistas saltan. Así oyes cómo suena el corte antes de hacerlo. El proyecto no cambia. Si la reproducción ya está en marcha, vuelve a empezar antes del rango.

**Agrupar regiones:** selecciona al menos dos regiones, también en pistas distintas {{(Cmd+clic), y pulsa **Cmd+G** o elige Edición \> **Agrupar regiones**.}{(con un teclado conectado: mantén pulsada la tecla Cmd y tócalas), y elige Edición \> **Agrupar regiones** (teclado: Cmd+G).}} Delante del nombre de cada región del grupo aparecen dos eslabones. Un clic en una región del grupo selecciona todo el grupo. Actúan entonces sobre todas las regiones del grupo:

- Mover, copiar, pegar, duplicar (Cmd+D), eliminar, desplazar y posicionar
- Recortar y alargar en el borde, fundidos: todas las regiones cambian en la misma cantidad
- Estirar: si activas el estiramiento en una región y arrastras su borde, todo el grupo se estira en la misma proporción. El borde opuesto del grupo se queda en su sitio.
- Dividir (Cmd+E): se dividen todas las regiones bajo el cursor de reproducción. Lo que queda a la derecha del corte forma un grupo propio.
- Bloquear la posición y silenciar (M)

Una copia pegada o duplicada de un grupo vuelve a ser un grupo. {{**Cmd+Shift+G** o Edición \> **Desagrupar**}{Edición \> **Desagrupar** (teclado: Cmd+Shift+G)}} disuelve el grupo de la selección. Agrupar y desagrupar se pueden deshacer y se guardan con el proyecto.

## 7 Modo Assist y AUTO MIX

En el modo Assist, la app se encarga de la mezcla. **AUTO MIX**{{ (o Cmd+M)}{}} procesa la voz, baja la música y el ambiente bajo el habla y lleva la mezcla a la sonoridad del perfil elegido. Tras el inicio, el modo Assist está activo.

### 7.1 Preparación: perfil, estilo de mezcla y roles

En **PROYECTO...** \> Perfil de sonoridad eliges la norma para la que entregas. El perfil determina solo la entrega: la sonoridad objetivo, el pico máximo admisible (true peak) y la normalización. Cómo suena la mezcla lo determina el estilo de mezcla (ver más abajo).

| Grupo | Perfil | Sonoridad | True peak |
|---|---|---|---|
| TV/Radio | EBU/ARD-ZDF | -23 LUFS | -1 dBTP |
| TV/Radio | ATSC A/85 (EE. UU.) | -24 LUFS | -2 dBTP |
| TV/Radio | ARIB TR-B32 (Japón) | -24 LUFS | -1 dBTP |
| TV/Radio | OP-59 (Australia) | -24 LUFS | -2 dBTP |
| TV/Radio | CST-RT-040 (Francia) | -23 LUFS | -3 dBTP |
| Streaming | Podcast | -16 LUFS | -1 dBTP |
| Streaming | YouTube | -14 LUFS | -1 dBTP |
| Otros | Audiolibro | -18 LUFS | -3 dBTP |
| Otros | Studio 0 dB | sin objetivo de sonoridad | pico a 0 dBTP |

**Estilo de mezcla:** fija cómo pondera AUTO MIX las pistas, con independencia del perfil de sonoridad. Lo eliges con el botón junto a **AUTO MIX** en la barra de transporte o en **PROYECTO...**, en la fila **Estilo de mezcla**. El cambio se puede deshacer.

| Estilo de mezcla | Botón de la barra |
|---|---|
| Reportaje / magacín | REPORTAJE |
| Tráiler / promo | TRÁILER |
| Documental | DOCU |
| Deporte / comentario | DEPORTE |
| Podcast / tertulia | PODCAST |
| Audiolibro / radioteatro | AUDIOLIBRO |

El ajuste predeterminado es **Reportaje / magacín**. El estilo de mezcla fija los valores iniciales, por ejemplo cuánto queda la cama por debajo de la voz. Con **Tráiler / promo** mandan la música y los efectos, y la voz queda por encima, pero a menor distancia. Si el estilo de mezcla sigue en el ajuste predeterminado, el perfil de sonoridad Podcast lo cambia a **Podcast / tertulia** y la app te avisa. Si después pasas a otro perfil, el estilo de mezcla vuelve atrás, salvo que lo hayas elegido tú.

Con **Reportaje / magacín**, **Podcast / tertulia** y **Tráiler / promo**, AUTO MIX baja la música y el ambiente por debajo de la voz y el sonido directo de dos maneras. Una curva de volumen reduce el nivel y unas bandas de EQ dinámicas bajan además el rango de frecuencias de la voz. Por eso los graves bajan menos que los medios. Las bandas escuchan el bus AUX "Key de voz", que AUTO MIX crea para ello ([sección 8.6](#k8-6)). Con los demás estilos de mezcla solo actúa la curva de volumen.

**Estilo de mezcla propio:** si un estilo de mezcla te sirve en lo esencial, pero corriges los mismos faders después de cada AUTO MIX, guarda esa corrección como estilo de mezcla propio. Solo conserva las relaciones de nivel entre los roles, no el sonido: el ecualizador, el compresor y el resto del procesado siguen viniendo de los roles y del estilo de mezcla en el que se basa.

1. Elige el estilo de mezcla más cercano a lo que buscas y haz clic en **AUTO MIX**.
2. Mueve los faders hasta que el equilibrio sea el correcto, por ejemplo voz y sonido directo +2,5 dB, efectos -2 dB.
3. Haz clic en el botón del estilo de mezcla y elige **Guardar como estilo de mezcla propio...**. La ventana muestra para cada rol la media de sus faders; ahí todavía puedes cambiar los valores. Escribe un nombre y haz clic en **Guardar**.

En el modo Assist, los faders retroceden después ese valor, normalmente hasta 0: esa parte está ahora en el estilo de mezcla y AUTO MIX la aplica. En el modo Manual los faders se quedan donde están; el estilo de mezcla propio se aplica en el próximo AUTO MIX en el modo Assist.

Los estilos de mezcla propios aparecen en **Estilos de mezcla propios** en la lista del botón junto a **AUTO MIX** y en **PROYECTO...**, en la fila **Estilo de mezcla**. El botón muestra entonces el nombre del estilo elegido. El proyecto guarda una copia de los valores y por eso suena igual {{en otro ordenador. **Mostrar estilos de mezcla propios en el Finder** abre la carpeta con los archivos; desde ahí puedes pasarlos a otro ordenador o eliminarlos.}{en otro dispositivo. **Eliminar estilo de mezcla propio** en el mismo menú vuelve a quitar un estilo.}} Si guardas con un nombre que ya existe, la app pregunta si debe reemplazarlo.

Los proyectos guardados con los antiguos perfiles Trailer, Documental, Deportes, Podcast o Audiolibro se abren con el perfil de sonoridad y el estilo de mezcla correspondientes.

Además, cada pista necesita un rol. El rol indica al automatismo qué hay en la pista. Lo eliges con el botón de rol de la cabecera de pista o en el mezclador.

| Rol | Abreviatura | Nivel respecto a la voz | Procesamiento del automatismo |
|---|---|---|---|
| Voz | VOZ | Nivel de referencia | La voz se procesa y se nivela |
| Sonido directo | SD | igual de alto (0 LU) | Se nivela respecto a la voz, con cadena de voz propia |
| Música | MUS | 4 LU más bajo | Se baja por debajo de la voz y el sonido directo |
| Efectos | FX | 4 LU más bajo | Se bajan |
| Ambiente | AMB | 14 LU más bajo | Se baja |
| Estadio | EST | 5 LU más bajo | Se compensan los saltos de nivel, pero la pista nunca se baja |
| Premezcla IT | IT | unos 2 LU más bajo | Para una premezcla terminada procedente del montaje; se comporta como "Sin rol" |
| Sin rol | ROL | unos 2 LU más bajo | Se baja por debajo de la voz y el sonido directo, sin procesamiento del sonido |

Las pistas nuevas tienen el rol Voz. Una pista de reproducción mono se convierte en pista de voz con la opción de menú "Voz - convertir en pista de voz". Sin pista de voz, manda el sonido directo: la música y el ambiente bajan entonces por debajo de él. Donde no suena música, el ambiente queda un poco más alto.

### 7.2 Iniciar AUTO MIX

1.  Debe haber al menos una grabación, y el solo no puede estar activo.
{{2.  Pulsa **AUTO MIX** a la derecha de la barra de transporte o Cmd+M.}{2.  Toca **AUTO MIX** a la derecha de la barra de transporte. Sin suscripción se abre la página **Suscripción** ([sección 1.4](#k1-4)).}}
3.  Una ventana de progreso muestra los distintos pasos: preparar, preparar la voz, compresión y nivel, timbre, cama y ducking, sonoridad. Con **Cancelar** detienes el proceso en cualquier momento.
4.  Después reproduces la mezcla terminada con **PLAY**.

Antes del cálculo, en el modo Assist la app pone a 0 dB los faders de todas las pistas, grupos y VCA. Esto se puede deshacer. Si ya se han puesto puntos de automatización propios en pistas de reproducción, la app pregunta: **Recalcular**, **Mantener las mías** o **Cancelar**.

**AUTO MIX** no se inicia durante una grabación ("No durante la grabación."), con el solo activo ("Desactiva **SOLO** antes de AUTO MIX.") ni en el modo Manual. En el modo Manual, en su lugar, normaliza la exportación.

### 7.3 Resultado de AUTO MIX

Todas las decisiones del automatismo se pueden ver y cambiar:

- **Línea de clip gain de la voz:** el volumen del habla se nivela mediante una línea en la toma, en un margen de hasta 9 dB hacia arriba o hacia abajo. Tu propia corrección queda encima como segunda capa.
- **Ducking como automatización de volumen:** la bajada de la música y el ambiente bajo el habla figura como curva en la automatización de volumen de cada pista.
- **Valores en el channel strip:** el EQ, el compresor, el de-esser y los demás módulos tienen los valores calculados. Clic derecho en un botón \> **Ver...** muestra el módulo bloqueado con esos valores.

La música, los efectos, el ambiente y el sonido directo tienen cada uno su propia protección de picos. Solo actúa si el archivo final superaría de otro modo el límite de true peak del perfil. Así, un golpe fuerte en la música ya no hunde toda la cama.

Si **AUTO MIX** se ilumina en azul, la mezcla guardada ya no corresponde al proyecto, por ejemplo tras una grabación nueva o un corte. Pulsa entonces el botón de nuevo.

Después de actualizar la app, **AUTO MIX** puede iluminarse en azul incluso en un proyecto sin cambios, porque el cálculo ha cambiado. Pulsa entonces el botón de nuevo.

### 7.4 Opciones de ajuste en el modo Assist

- Los faders de las pistas se pueden mover. Los faders del grupo VOICE y del máster son fijos en el modo Assist (indicación **FIXED**).
- Los botones del channel strip solo activan y desactivan módulos. El ajuste de los módulos lo hace el automatismo.
{{- Las ranuras de insert para plug-ins son visibles, pero solo se activan en el modo Manual.
}{}}- Las salidas, los envíos, los grupos y los buses AUX se pueden ver, pero solo se cambian en el modo Manual.

Quien quiera mezclar por sí mismo pasa al modo Manual con **MANUAL**. La mezcla de AUTO MIX se adopta por completo como punto de partida ([capítulo 8](#k8)).

## 8 Modo Manual: mezclador, channel strip, grupos, máster

En el modo Manual, voyzSESSION PRO es una DAW completa y mezclas tú mismo. La app no modifica ningún fader, la escucha suena sin procesamiento adicional y la exportación escribe en el archivo exactamente lo que oyes.

### 8.1 Cambiar al modo Manual

Haz clic en **MANUAL** en la barra de transporte. El cambio también funciona durante la reproducción y se hace con un fundido, sin chasquidos.

Flujo habitual: grabar en el modo Assist y ejecutar **AUTO MIX**, y después pasar al modo Manual. El channel strip, los módulos, las líneas de nivel y el ducking se adoptan tal como sonaban por última vez. A continuación corriges los pasajes que quieras de otra manera.

| Función | Assist | Manual |
|---|---|---|
| Botón AUTO MIX | visible | oculto |
| Botones del channel strip | solo activar/desactivar | activar/desactivar, abre el módulo para editarlo |
{{| Ranuras de insert (plug-ins) | visibles, inactivas | activas |
}{}}| Automatización | desactivada (indicación AUTO en gris) | Read, Touch, Latch, Write, Trim |
| Faders de VOICE y del máster | fijos (indicación FIXED) | libres |
| Salidas, envíos, grupos, AUX | ver | editar |
{{| Polaridad (Ø) y BYP | visibles, no se pueden usar | se pueden usar |}{| Polaridad (Ø) | visible, no se puede usar | se puede usar |}}
| Saturate y reverberación | no se oyen | se oyen |
| Normalización | siempre, mediante AUTO MIX | solo con la casilla "Normalizar" de la ventana de exportación |

Si la mezcla satura en el modo Manual, un limitador en la salida protege el oído. La app avisa entonces de que la exportación saturaría. En ese caso, baja el fader del máster o marca la casilla "Normalizar" al exportar.

### 8.2 Mezclador

El mezclador se abre con **MIXER** {{en la barra superior.}{en la barra superior. Forma parte de la suscripción ([sección 1.4](#k1-4)).}} De izquierda a derecha están las pistas, los grupos (primero VOICE e IT, luego los tuyos), los buses AUX y los VCA. Esta zona se puede desplazar lateralmente. {{A la derecha están fijos el máster y el channel strip CUE.}{A la derecha está fijo el máster.

Encima de los channel strips hay botones que muestran u ocultan sus zonas: **DSP**, **ENVÍOS**, **ENTRADA / SALIDA**, **AUTOMATION**, **PAN** y **LINK / VCA**. De fábrica, Entrada / salida y Link / VCA están ocultas. Cuantas menos zonas muestres, más grandes se ven los channel strips.}}

Cada pista tiene un channel strip con las siguientes zonas, de arriba abajo:

1.  **Botones DSP:** los nueve módulos de sonido integrados ([capítulo 9](#k9))
2.  **ENTRADA:** entrada de la interfaz. A la derecha, en el título, está el botón **Ø** para la polaridad.
{{3.  **INSERTS:** cinco ranuras para plug-ins ([capítulo 10](#k10)). A la derecha, en el título, está el botón **BYP**.
4.  **SENDS:** cinco ranuras para envíos a buses AUX ([sección 8.5](#k8-5))
5.}{3.  **SENDS:** tres ranuras para envíos a buses AUX ([sección 8.5](#k8-5))
4.}}  **SALIDA:** destino de la pista, se elige con un clic ([sección 8.4](#k8-4))
6.  Modo de automatización ([capítulo 11](#k11))
7.  **PAN:** posición en la imagen estéreo; en pistas estéreo, **BAL**
8.  **LINK** y **VCA** ([sección 8.7](#k8-7))
9.  Fader con medidor de nivel, rango de menos infinito a +12 dB. El fader aprovecha toda la altura libre de la ventana.
10. **S**, **M**, tecla de grabación e **I:** solo, silencio, armado, escucha de la entrada
11. Rol y nombre

En ambos modos, el fader actúa detrás de los módulos de sonido{{ y de los plug-ins}{}} de la pista.

- **Ø** invierte la polaridad de la pista. Es la primera etapa del channel strip, incluso antes de la reducción de ruido. Solo se puede conmutar en el modo Manual.
{{- **BYP** puentea a la vez todos los plug-ins del channel strip. Otro clic los vuelve a activar. El botón solo se puede usar en el modo Manual y solo si hay un plug-in cargado.
}{}}- **I** equivale al botón I de la cabecera de pista ([sección 4.1](#k4-1)).{{ Alt+clic actúa sobre todas las pistas.}{}}
- **Protección de solo{{:** Cmd+clic en **S**.}{** (con un teclado conectado): mantén pulsada la tecla Cmd y toca **S**.}} Los demás solos ya no silencian esta pista. El botón muestra (S).
- **Protección de grabación{{:** Cmd+clic en la tecla de grabación. La pista ya no se puede armar, tampoco con Alt+clic, desde la cabecera de pista ni desde la superficie de control.}{** (con un teclado conectado): mantén pulsada la tecla Cmd y toca la tecla de grabación. La pista ya no se puede armar, tampoco desde la cabecera de pista.}} El botón muestra su símbolo entre paréntesis.
- **Rol:** un clic en el rol, abajo en el channel strip, lo cambia, igual que en la cabecera de pista.

La polaridad, la protección de solo y la protección de grabación se pueden deshacer y se guardan con el proyecto.

Con un clic derecho en un channel strip o en un lugar libre del mezclador accedes a:

- **Vista de channel strip:** muestra u oculta zonas en todos los channel strips. Puedes elegir botones DSP,{{ inserts,}{}} envíos, entrada / salida, modo de automatización, pan y Link / VCA.
- **Tipos de canal visibles:** muestra u oculta por separado pistas, grupos, AUX, {{VCA, y master y cue.}{VCA y máster.}} **Mostrar todo** vuelve a mostrarlo todo. Los channel strips ocultos siguen actuando.
- **Los miembros del VCA siguen al VCA** ([sección 8.7](#k8-7))

La app recuerda estos ajustes para todos los proyectos. En el menú contextual de un channel strip también combinas dos pistas mono en una pista estéreo o las vuelves a separar.

Junto al fader, una barra cian muestra la reducción de nivel (gain reduction) del compresor, con marcas en 6 y 12 dB.

### 8.3 Botones DSP

Cada channel strip tiene una cuadrícula de nueve botones. Leída en el orden de lectura, corresponde al orden en la ruta de señal:

| | | |
|---|---|---|
| REPR restauración | NR reducción de ruido | EQ ecualizador |
| TAME resonancia | DES de-esser | CMP compresor |
| BRTH De-Breath | SAT Saturate | REV reverberación |

- Activar abre el módulo; desactivar lo cierra. Si un módulo ya está activado, el primer clic solo abre la ventana.
- **Cambiar el orden:** EQ, TAME, DES, CMP, BRTH y SAT se pueden arrastrar a otra posición{{ como los inserts}{}}. Un asterisco azul indica que el orden se ha cambiado. Clic derecho \> Orden estándar lo restablece. REPR y NR están fijos al principio, REV fijo al final. Estos botones llevan un pequeño punto.
- Un botón gris con el aviso "Solo en Manual" solo actúa en el modo Manual.

Las pistas de reproducción (música, ambiente, sonido directo, etc.) tienen la misma cuadrícula. Los nueve módulos se pueden activar en todas las pistas, también con los roles "Sin rol" y "Premezcla IT". En todas las pistas, SAT y REV solo actúan en el modo Manual. En las pistas de reproducción, REPR solo contiene De-Click, no De-Plosive.

El rol determina qué módulos están activados por defecto en el modo Assist:

- Con "Sin rol" y "Premezcla IT" todos los módulos están desactivados. El AUTO MIX tampoco activa ninguno.
- **DES** solo está activado en las pistas de voz y de sonido directo; **BRTH**, solo en las pistas de voz.
- El **de-esser** se puede activar en cualquier pista. Fuera de la voz empieza con ALLROUND, porque SINGLE VOCAL solo reacciona a las sibilantes de una voz ([sección 9.5](#k9-5)).
- **NR** está desactivado en todas las pistas.

**Cambiar el rol:** cuando una pista de reproducción recibe otro rol, EQ, CMP y DES adoptan en el modo Assist el ajuste por defecto del nuevo rol. Un botón que hayas cambiado tú se queda como está. Si pasas de otro rol a "Sin rol" o "Premezcla IT", EQ, TAME, DES y CMP se desactivan siempre. En el modo Manual los botones se quedan como están al cambiar el rol. Cuando una pista de reproducción se convierte en pista de voz o al revés, los módulos empiezan con el ajuste por defecto en ambos modos; {{NR, REV, los inserts y los sends}{NR, REV y los sends}} se conservan.

### 8.4 Grupos y salidas

Cada pista, cada grupo y cada bus AUX tiene una salida. Un grupo reúne las pistas cuya salida apunta a él. Un bus AUX se alimenta mediante envíos ([sección 8.5](#k8-5)). Los grupos y los buses AUX tienen el mismo channel strip: fader, modo de automatización, **S** y **M**,{{ cinco ranuras de insert,}{}} envíos, salida, el campo **VCA** y una cuadrícula con **EQ**, **TAME**, **CMP** y **REV**, que solo está activa en el modo Manual.

**VOICE e IT:** un proyecto nuevo tiene dos grupos. A VOICE van las pistas de voz y a IT todas las demás pistas, es decir, la mezcla internacional sin locutor. Ambos son grupos normales: se pueden redirigir y eliminar como cualquier otro. En el modo Assist, el fader de VOICE es fijo (indicación **FIXED**).

**Elegir la salida de una pista:** haz clic en el channel strip en el campo bajo **SALIDA** o elige **Salida** en el menú contextual de la cabecera de pista. Puedes elegir:

- **Master**
- cualquier grupo y cualquier bus AUX
- **Nuevo grupo** y **Nuevo AUX:** crea el bus y dirige la pista a él
- **Sin salida:** la pista no entra en la mezcla.

Los destinos que crearían un bucle de realimentación están bloqueados y llevan la indicación "(crearía un bucle de realimentación)". Si la pista en la que haces clic forma parte de varias pistas marcadas, la elección vale para todas las marcadas. Así, con **Nuevo grupo** pones varias pistas en un grupo nuevo en un solo paso. Las salidas solo se cambian en el modo Manual. En el modo Assist, la primera opción, **Editar en Manual**, pasa al modo Manual. Cada cambio se puede deshacer.

**Grupo dentro de grupo:** los grupos y los buses AUX también tienen un campo bajo **SALIDA**. Con él diriges un grupo a otro grupo o a un bus AUX. Un bus con **Sin salida** no suena en la mezcla.

**Rol y salida:** una pista nueva sigue al grupo de su rol. Si cambias el rol de una pista que iba al grupo de su rol anterior, la salida pasa al grupo del nuevo rol. Una salida elegida de otra forma se mantiene.

**S y M en grupos y buses AUX:** **M** silencia la salida y los envíos del bus. **S** pone el bus en solo. Las pistas y buses que van a él siguen oyéndose.

**Renombrar y eliminar:** un clic en el nombre de un channel strip de grupo o de AUX abre un menú con **Renombrar grupo...** o **Renombrar AUX...** y **Eliminar grupo** o **Eliminar AUX**. Eliminar solo es posible en el modo Manual. VOICE e IT se pueden renombrar y eliminar del mismo modo. Si el bus todavía se usa, una pregunta de confirmación nombra las salidas, los envíos y los sidechains que apuntan a él. Después de eliminarlo, esas salidas quedan en **Sin salida**. Las pistas afectadas quedan, por tanto, en silencio hasta que elijas una salida nueva. Los envíos y sidechains hacia el bus se quitan. Deshacer (Cmd+Z) lo recupera todo, también un grupo VOICE o IT eliminado. Las pistas nuevas de un rol cuyo grupo falta van al máster.

Un proyecto puede tener hasta 32 grupos y buses AUX propios. VOICE e IT no cuentan.

### 8.5 Buses AUX y envíos

Un envío deriva una parte de la señal de una pista a un bus AUX, además de la salida. Un ejemplo típico es una reverb común: varias pistas envían una parte a un bus AUX {{que lleva la reverb, como **REV** o como plug-in.}{que tiene activada la reverb **REV**.}}

**Crear un envío:** haz clic en una ranura vacía de la zona **SENDS**. El menú muestra los buses AUX y tus propios grupos, además de **Nuevo AUX**. Un bus AUX nuevo se llama "AUX 1", "AUX 2", etc. y va al máster. Después se abre la ventana del envío. Un envío nuevo empieza en -inf, para que el sonido no cambie hasta que lo subas.

**Manejo en la ranura:** la ranura muestra el destino y el nivel. Una P delante indica pre-fader. Arrastrar hacia arriba o hacia abajo cambia el nivel. Por debajo de -60 dB, el envío salta a -inf.{{ Alt+clic lo pone a 0 dB; un clic abre}{ Un toque abre}} la ventana del envío.

| Elemento | Función |
|---|---|
| Nivel | -inf a +12 dB, doble clic pone 0 dB |
| Pan | Posición en la imagen estéreo del destino, solo si "Pan sigue a la pista" está desactivado |
| Pre-fader | Toma antes del fader de la pista. Desactivado por defecto (detrás del fader). |
| Pan sigue a la pista | El envío adopta el pan de la pista. Activado por defecto. |
| Silenciar envío | Silencia el envío |
| Destino... | Elegir otro bus |
| Quitar envío | Elimina el envío |

También un envío pre-fader enmudece cuando la pista está silenciada. En el modo Assist, la ventana muestra los valores bloqueados, con el botón **Editar en Manual**. Los cambios en los envíos se pueden deshacer.

**Envíos en buses:** los grupos y los buses AUX también tienen {{cinco ranuras}{ranuras}} de envío. Su destino puede ser cualquier otro grupo y cualquier otro bus AUX, también VOICE e IT.

### 8.6 Sidechain

Con un sidechain, {{un plug-in o una banda}{una banda}} de EQ reacciona a una señal distinta de la suya. Un ejemplo: la música solo se retira cuando se habla. La fuente es siempre la señal que entra en un bus AUX o en un grupo propio. Un procedimiento típico:

1.  En la pista de voz, crea un envío con **Nuevo AUX** y súbelo.
2.  Pon la salida del nuevo bus AUX en **Sin salida**. Así no suena en la mezcla y solo sirve de fuente.
3.  {{En el plug-in o en la banda}{En la banda}} de EQ de la pista de música, elige este bus AUX como sidechain.

{{**Plug-ins:** en la ventana de un plug-in de una pista, arriba, está la línea **Sidechain**. Allí eliges **Sin sidechain** o un bus. Si el plug-in no tiene entrada sidechain, la selección está bloqueada. Los buses que crearían un bucle de realimentación están bloqueados y llevan la indicación "(crearía un bucle de realimentación)". La elección se puede deshacer.

}{}}**Bandas de EQ:** las campanas y los shelves del módulo EQ de una pista tienen el botón **SC**. Con él eliges qué escucha el detector de la banda: **Señal propia de la banda** o un bus. El sidechain actúa junto con **DYN** ([sección 9.3](#k9-3)). En el menú **ANALYZER**, la opción **SC** muestra el espectro del sidechain como línea discontinua del color de la banda, en la misma escala que el threshold. **SC** solo se ajusta en el modo Manual. En grupos, buses AUX y máster no existe este botón.

Si se elimina un bus, {{todos los plug-ins y bandas de EQ que lo escuchan pierden su sidechain. En las bandas de EQ se desactiva además **DYN**.}{todas las bandas de EQ que lo escuchan pierden su sidechain. Además se desactiva **DYN**.}}

**Key de voz de AUTO MIX:** con los estilos de mezcla **Reportaje / magacín**, **Podcast / tertulia** y **Tráiler / promo**, AUTO MIX crea el bus AUX "Key de voz" sin salida si el proyecto contiene música o ambiente. Todas las pistas de voz y de sonido directo lo alimentan mediante un envío pre-fader a 0 dB. En las pistas de música y ambiente, AUTO MIX coloca en el módulo EQ cuatro campanas dinámicas a 500 Hz, 1 kHz, 2 kHz y 4 kHz que escuchan este bus. Las bandas complementan el ducking de la automatización de volumen ([sección 7.1](#k7-1)). No reciben esas bandas las pistas de efectos ni las pistas cuya automatización conservas con **Mantener las mías**. En el modo Assist ves las bandas con un clic derecho en **EQ** \> **Ver...**; en el modo Manual puedes cambiarlas. Con otro estilo de mezcla, el siguiente AUTO MIX quita las bandas. El bus AUX se mantiene hasta que lo elimines.

### 8.7 VCA y Links

**VCA:** un fader VCA cambia el volumen de varios channel strips a la vez, pero no lleva audio. Su nivel y su automatización se suman al fader de cada miembro. Los miembros pueden ser pistas, grupos y buses AUX.

- **Asignar:** haz clic en el channel strip en el campo **VCA** y elige **Sin VCA**, un VCA existente o **Nuevo VCA**. Un VCA nuevo se llama "VCA 1", "VCA 2", etc. Un proyecto tiene hasta ocho VCA.
- **Channel strip del VCA:** está detrás de los buses AUX y tiene fader, **S**, **M** y modo de automatización. Encima del fader aparece el número de miembros. **S** y **M** actúan sobre todos los miembros. Con un clic derecho eliges **Renombrar VCA...** o **Eliminar VCA**. Después de eliminarlo, los miembros suenan sin la aportación del VCA.
- **Los miembros del VCA siguen al VCA:** esta opción está en el menú contextual del mezclador. Por defecto está activada. El fader de un miembro muestra entonces la suma de su propio valor y el VCA, y al moverlo cambia su propio valor. Si la opción está desactivada, el fader se queda en su propio valor y una marca muestra la suma. Al final del recorrido del fader y con un VCA en -inf, esto vale también con la opción activada.
- **Línea de tiempo:** en la vista Volumen de un miembro, una línea azul con el rótulo VCA muestra lo que actúa al final: curva propia, valor del VCA y curva del VCA. Solo sirve de indicación. Lo que se edita es la curva propia.
- Si el grupo VOICE es miembro de un VCA, el fader de ese VCA es fijo en el modo Assist, igual que el fader de VOICE.

**Links:** un Link une pistas de modo que el volumen, el silencio, el solo y el armado para grabar reaccionan juntos. Haz clic en el channel strip de una pista en el campo **LINK** y elige **Sin Link**, un Link existente o **Nuevo Link**. Un Link nuevo se llama "Link 1", "Link 2", etc. Un proyecto tiene hasta 16 Links. En el submenú **Ajustes de ...** encontrarás **Link activo**, **Vincular volumen**, **Vincular silencio**, **Vincular solo**, **Vincular grabación**, **Renombrar Link...** y **Eliminar Link**.

- Los faders se mueven de forma relativa: cada miembro cambia en el mismo valor en dB.
- {{Mantén pulsada la tecla Control para suspender el Link en una sola acción. }{}}**Suspender todos los Links (embrague)** desactiva temporalmente todos los Links. El embrague no se guarda.
- Los Links actúan {{en el mezclador, en la cabecera de pista y en la superficie MCU}{en el mezclador y en la cabecera de pista}}. Una pista con protección de grabación tampoco se arma a través de un Link.

### 8.8 Máster

El máster es la suma que se exporta.

- Fader del máster con automatización.
- **PRE-GAIN** (hasta 24 dB hacia arriba o hacia abajo) antes del fader. Aquí deja AUTO MIX su compensación de nivel, para que el fader quede en 0 dB tras pasar al modo Manual. Arrastrar cambia el valor, Shift permite pasos finos y un doble clic lo pone a 0.
- **EQ** y **CMP** (compresor de bus), solo en el modo Manual.
- **Medidores de nivel:** nivel de pico izquierdo y derecho, y sonoridad en LUFS como valor momentáneo, de corto plazo e integrado. El valor grande LUFS I aparece en verde si se desvía como máximo 1 LU del objetivo, en naranja hasta 3 LU y en rojo por encima.
- **LRA**: el rango de sonoridad, es decir, cuánto varía la sonoridad a lo largo del programa.
- Indicador **CLIP**: se ilumina tras una saturación. Un clic en el channel strip lo restablece.
- **MONO** y **DIM**, abajo en el channel strip del máster: **MONO** reproduce la mezcla por los altavoces en mono (L+R), **DIM** baja los altavoces 20 dB. Ambos actúan solo sobre los altavoces, no sobre la exportación ni los medidores de nivel, y no se guardan.

{{El channel strip propio **CUE** alimenta la ruta de auriculares (**AURICULARES**) y tiene una ranura de insert.

}{}}## 9 Los módulos de sonido

Cada uno de los nueve módulos de sonido tiene su propia ventana. Todas las ventanas tienen la misma estructura, para que te orientes enseguida en cualquier módulo. Lo que se muestra se basa en los mismos valores con los que calculan la escucha y la exportación.

**Estructura de las ventanas**

- **Cabecera:** a la izquierda, el botón de encendido; al lado, el nombre del módulo y el nombre de la pista. Después sigue el estado con un punto de color. A la derecha, según el módulo, están el menú de presets, otros menús y **Volver a AUTO MIX**.
- **Gráfico:** muestra lo que hace el módulo. La curva efectiva es clara, lo medido (espectro, evolución del nivel) aparece como superficie azul violeta y la reducción de nivel en cian. Las bandas y las secciones tienen colores propios. A la derecha del gráfico, muchos módulos muestran medidores de nivel, por ejemplo IN, OUT y GR.
- **Barra de chips** bajo el gráfico: modos de funcionamiento, botones de escucha y, en algunos módulos, un botón con una cifra en dB que ajusta el rango de visualización del gráfico. Una línea de información indica la latencia y las propiedades fijas del módulo.
- **Barra de controles:** los controles en grupos con título, por ejemplo LEVEL, TIME y OUTPUT.

Los rótulos de los controles, conmutadores, pestañas y grupos están en inglés en todos los idiomas. El estado, las leyendas, los avisos y los menús aparecen en el idioma de la app.

**Estado en la cabecera**

- "Valores de AUTO MIX" (punto azul)
- "Editado (difiere del AUTO MIX)" (punto naranja)
- "Aún no hay AUTO MIX - se muestra la reproducción"
- "Aún sin analizar - graba una toma o ejecuta AUTO MIX"
- "Assist: solo lectura - edita en Manual"

**Volver a AUTO MIX** restablece los valores del automatismo. Este botón lo tienen EQ, COMP, DE-ESS, TAME y SATURATE.

**Manejo**

- Los controles se ajustan arrastrando en vertical. En EQ, COMP, DE-ESS, TAME y SATURATE, un clic sin arrastrar abre un campo en el que escribes el valor.
- Las ventanas se quedan delante de la ventana principal, también durante la reproducción. Su tamaño se puede cambiar; solo la ventana de la reverb tiene un tamaño fijo.
{{- Cmd+Z}{- Con un teclado conectado, Cmd+Z}}, Cmd+Shift+Z, Cmd+S y la barra espaciadora también funcionan cuando hay una ventana de módulo en primer plano.

**En el modo Assist**, clic derecho en el botón del channel strip \> **Ver...** abre el módulo bloqueado. Los controles aparecen oscurecidos y muestran los valores con los que calcula la escucha. Bajo el módulo aparece "Ajustado por **AUTO MIX**" y "Assist: solo ver". El botón **Editar en Manual** pasa al modo Manual y desbloquea el módulo. Para EQ y COMP en grupos y máster, el aviso dice "Grupos y máster: solo funciona en modo Manual".

**Presets** (EQ, DE-ESS, TAME, SATURATE, REPAIR y REVERB): el botón muestra el nombre del preset al que corresponde el ajuste. Tras un cambio aparece un asterisco detrás. El menú contiene los presets de fábrica por categorías, además de "Propios"{{, "Guardar preset..." y "Mostrar carpeta de presets". Los presets propios están en `~/Library/Application Support/voyzSESSION/Presets/`.}{ y "Guardar preset...". Allí quitas un preset propio con **Eliminar preset**.}} En el modo Assist no se pueden cargar presets. El compresor tiene su propio menú de presets (ver [9.6](#k9-6)); NR y DE-BREATH no tienen presets.

### 9.1 REPR: restauración (De-Click y De-Plosive)

De-Click elimina clics y chasquidos de la boca; De-Plosive atenúa las explosivas de P y B por debajo de 240 Hz. La ventana se llama REPAIR.

[[IMG:repr.png|El módulo REPAIR con De-Click y De-Plosive]]

El gráfico muestra arriba toda la pista y, debajo, una lupa alrededor del cursor de reproducción. Los clics encontrados aparecen como puntos sobre la forma de onda. La leyenda distingue "Grabación" y "Eliminado por el de-click" (cian). La línea de información indica la latencia (0 ms) y el número de clics reparados, también por minuto.

La barra de controles tiene dos grupos, cada uno con su propio botón de encendido en el título: **DE-CLICK** y **DE-PLOSIVE**.

| Control | Rango | Valor por defecto | Función |
|---|---|---|---|
| SENSITIVITY | 0 a 10 | 4 | Cuántos clics se detectan; más significa también clics más suaves |
| FREQUENCY SKEW | -10 a +10 | 0 | Desplaza la detección y la reparación hacia frecuencias más graves o más agudas |
| CLICK WIDENING | 0 a 10 ms | 4 ms | Alarga la reparación alrededor de cada clic, para clics con cola |

Un doble clic devuelve un control a su valor por defecto{{; con la tecla Shift pulsada arrastras con precisión}{}}. **CLICKS ONLY** reproduce solo lo que elimina De-Click. Esto solo actúa al reproducir y nunca en la exportación. De-Plosive trabaja en directo y sin latencia con ajustes fijos. Solo actúa en las pistas de voz.

REPAIR no tiene presets de fábrica; se pueden guardar presets propios. En el modo Assist, De-Click no trabaja en las pistas de voz. El estado dice allí "Assist: ajuste fijo, on/off con REPR". En el modo Manual, De-Click y De-Plosive se activan en el módulo.

### 9.2 NR: reducción de ruido

NR elimina ruidos de fondo constantes, como ventiladores, zumbidos o el ruido de la sala. Para ello, una red neuronal separa la voz del ruido.

[[IMG:nr-2.png|El módulo NR con el control AMOUNT]]

El botón de encendido está, como en todos los módulos, a la izquierda de la cabecera. El estado dice "Activo en directo en reproducción y exportación", "NR está desactivado - actívalo arriba a la izquierda", "Sin NR al monitorizar la entrada (pista armada)" o "Empieza con la reproducción".

Durante la reproducción, el gráfico muestra el espectro: la entrada como línea, la salida como superficie y lo eliminado en cian. Sin reproducción aparece "Inicia la reproducción para ver los niveles".

El grupo **REDUCTION** tiene un único control, **AMOUNT** (0 a 100, valor por defecto 100). Un doble clic lo pone a 100{{; con la tecla Shift pulsada arrastras con precisión}{}}. El cambio actúa de inmediato en la escucha.

NR está disponible en todas las pistas, en las pistas de voz y en todas las pistas de reproducción. Está desactivado por defecto, y AUTO MIX tampoco lo activa. En el modo Assist, el botón NR solo lo activa y desactiva; en el modo Manual abre el módulo.

### 9.3 EQ: ecualizador

El EQ cambia el sonido de una pista, por ejemplo para hacer una voz más brillante o más cálida o para bajar frecuencias que retumban.

[[IMG:eq.png|El módulo EQ con analizador, bandas y controles de dinámica]]

En la cabecera están, además de los elementos habituales, el menú de presets y el botón **ANALYZER**. Bajo el gráfico hay nueve botones de banda con frecuencia y ganancia: Low cut (paso alto, 20 Hz a 1 kHz, 12 dB/oct), Bell 1 a Bell 5, High shelf, High cut (paso bajo, 1 a 20 kHz, 12 dB/oct, desactivado por defecto) y Air (shelf, 8 kHz, desactivado por defecto). Una "D" en el botón de banda indica una banda dinámica; una "S", una banda en escucha. Los puntos de banda se pueden arrastrar en el gráfico.{{ La rueda del ratón sobre un punto cambia el factor Q.}{}} El gráfico dibuja cada curva de banda con trazo fino y la curva total en claro. A la derecha, IN y OUT muestran el nivel antes y después del EQ.

La barra de controles vale para la banda elegida. Grupo **BAND**:

| Control | Rango |
|---|---|
| FREQ (Hz) | Frecuencia en Hz |
| GAIN (dB) | -18 a +18 dB |
| Q | Campanas 0,15 a 14, shelves 0,1 a 10, filtros de corte 0,3 a 4 |

Además están el botón de encendido de la banda y **SOLO**. SOLO{{ (o Alt+clic en un punto de banda, mientras se mantiene)}{}} reproduce solo la zona de frecuencias de esa banda. Funciona también en el modo Assist y nunca afecta a la exportación.

Grupo **DYNAMICS**: las campanas y los shelves se pueden hacer dinámicos con **DYN**. La banda reacciona entonces al nivel y baja una frecuencia, por ejemplo, solo cuando se vuelve demasiado alta. Controles: **RANGE** (-24 a +24 dB), **THRESHOLD** (-80 a 0 dB), **ATTACK** (0,1 a 500 ms), **RELEASE** (5 ms a 5 s). Con **AUTO**, el tiempo de liberación se adapta al material y el control RELEASE queda en reposo.

**Sidechain:** con **SC**, la banda dinámica escucha un bus AUX en lugar de su propia señal. El menú ofrece "Señal propia de la banda" y los buses AUX existentes. Un bus que crearía un bucle de realimentación está bloqueado y lleva la indicación "(crearía un bucle de realimentación)". Sin bus AUX aparece "Ningún bus AUX". SC actúa junto con DYN. La línea junto a los controles dice entonces, por ejemplo, "El detector escucha ... (sidechain)". En el analizador, el nivel del sidechain aparece como línea discontinua del color de la banda, rotulada SC. El sidechain existe en las pistas, no en grupos ni en el máster. Cómo crear un bus AUX se explica {{en el capítulo 8}{en la [sección 8.5](#k8-5)}}.

**Analizador:** muestra niveles por bandas de sexto de octava. El menú **ANALYZER** ofrece:

- Visualización: **POST** (después del EQ), **PRE+POST** (antes del EQ como línea, después del EQ como superficie, realce en claro, atenuación en cian), **OFF** y **SC** (línea del sidechain).
- Resolución: Baja (1024) a Máxima (8192).
- Velocidad: Muy lenta a Muy rápida.
- Rango: 60, 90 o 120 dB.
- Tilt: OFF, 3.0 o 4.5 dB/oct.
- Freeze (mantener picos). Una raya azul en el botón indica que Freeze está activado.

La leyenda abajo a la izquierda del gráfico indica lo que se muestra en ese momento.

### 9.4 TAME: resonancia

TAME detecta tonos aislados molestos, cortantes o retumbantes y los baja solo en el momento en que aparecen.

[[IMG:tame.png|El módulo TAME (resonancia)]]

El gráfico muestra el espectro de entrada como superficie (eje de frecuencias arriba). La reducción recorta la superficie desde arriba en forma de valles bajo la línea cero. **MAX CUT** es allí una línea discontinua que se puede arrastrar con el tirador de la izquierda. "MAX" indica la reducción máxima. En la cabecera, dos botones de flecha a la izquierda del campo de presets recorren los presets.

**Bandas de sensibilidad:** con hasta ocho bandas determinas en qué zonas de frecuencia TAME trabaja con más o menos fuerza. Formas: Low cut, Low shelf, Bell, Band pass, Band reject, Tilt, High shelf, High cut.

- Un doble clic en un lugar libre crea una banda (en el borde izquierdo Low cut, en el derecho High cut, en el resto Bell). Un doble clic en un punto de banda activa o desactiva la banda.
- Clic derecho en un lugar libre: "Añadir ..." con la forma. Clic derecho en un punto de banda: elegir la forma, "Bypass de banda" o "Activar banda", "Eliminar banda".
- Para la banda elegida aparece en el gráfico un panel de banda: encendido, las ocho formas, **FREQ**, **DEPTH** y, según la forma, **Q** o **SLOPE**, además de una papelera.{{ La rueda del ratón sobre un punto cambia Q o SLOPE.}{}}

| Control | Rango | Función |
|---|---|---|
| DEPTH | 0 a 10 | Intensidad de la reducción |
| DETAIL | 0 a 10 | Con qué finura se separan los tonos aislados |
| ATTACK, RELEASE | 0 a 10 | Tiempo de ataque y de liberación |
| TILT, LO y HI | 0,1 a 10 | DETAIL, ATTACK y RELEASE por separado para frecuencias graves y agudas |
| MAX CUT | OFF a 24 dB | Reducción máxima |
| WET TRIM | -18 a +18 dB | Nivel de la señal procesada |
| MIX | 0 a 100 | Proporción de señal procesada |
| OUT | -18 a +18 dB | Nivel de salida |

Los grupos se llaman AMOUNT (DEPTH, DETAIL), TIME (ATTACK, RELEASE), TILT, SCALE (MAX CUT, WET TRIM) y OUTPUT (MIX, OUT).

Barra de chips: **SOFT** / **HARD** (modo de trabajo suave o enérgico), **BYPASS** (igual que el botón de encendido), **DELTA** (reproduce solo lo eliminado), **LOW LATENCY** y el rango de visualización. La línea de información indica la latencia. Sin LOW LATENCY puede aparecer allí el añadido "baja latencia mientras se monitoriza la pista".

Hay 15 presets de fábrica en las categorías General, Voz hablada, Mezcla y Música, por ejemplo "Voz - punto de partida".

### 9.5 DES: de-esser

El de-esser suaviza las eses, ches y zetas agudas sin que la voz suene apagada. La ventana se llama DE-ESS.

[[IMG:deesser.png|El módulo DE-ESS]]

En la barra de chips bajo el gráfico están los conmutadores **SINGLE VOCAL** / **ALLROUND** (voz individual o material mezclado) y **WIDE** / **SPLIT** (bajar toda la señal o solo la zona de frecuencias aguda).

El gráfico tiene dos partes. A la izquierda, **DETECTOR BAND** muestra la zona de frecuencias a la que reacciona el de-esser (con SPLIT: DETECTOR BAND - SPLIT REDUCTION). Los límites se pueden arrastrar allí. A la derecha está la evolución del nivel: nivel del detector como superficie, entrada como línea, reducción en cian. El threshold es una línea que se puede arrastrar. Al lado, a la derecha, DET y GR muestran el nivel del detector y la reducción.

| Control | Rango | Función |
|---|---|---|
| THRESHOLD | -INF a 0 dB | Umbral de actuación |
| RANGE | 0 a 24 dB | Reducción máxima |
| HIGH-PASS | 2 a 20 kHz | Límite inferior de la banda del detector |
| LOW-PASS | 2 a 20 kHz | Límite superior de la banda del detector |
| LOOKAHEAD | 0 a 15 ms, ON u OFF | Actúa ya un instante antes de la ese |

Los grupos se llaman LEVEL, DETECTOR y TIME. **TRIGGER** y **REMOVED**, arriba en el gráfico de la izquierda, reproducen la señal a la que reacciona el de-esser o lo eliminado. Durante la escucha aparece el aviso correspondiente en el gráfico. La línea de información indica la latencia vigente. En el modo Assist, RANGE se rige por la voz medida en las pistas de voz y de sonido directo; en todas las demás pistas, RANGE está fijo en 2 dB. Por defecto, el de-esser solo está activado en ese modo en las pistas de voz y de sonido directo. Hay ocho presets de fábrica en las categorías Voz y Mezcla, por ejemplo "Voz masculina - banda ancha".

### 9.6 CMP: compresor

El compresor iguala los pasajes fuertes y suaves para que la voz suene uniforme y presente. La ventana se llama COMP.

[[IMG:comp.png|El módulo de compresor con curva característica y evolución del nivel]]

En la barra de chips bajo el gráfico eliges el modo de trabajo: **SMOOTH** (suave, orientado al valor medio), **CLEAN** (orientado a los picos, para la voz) o **BUS** (orientado a los picos, estéreo enlazado, para grupos y máster). La línea de información de al lado describe lo que está fijado en el modo elegido.

A la izquierda, el gráfico muestra la curva característica (TRANSFER CURVE). A la derecha corre la evolución del nivel: entrada como superficie, salida como línea, reducción de nivel en cian. El threshold es una línea con su valor y se puede arrastrar en el gráfico. A la derecha, IN, OUT y GR muestran los niveles.

| Control | Rango | Función |
|---|---|---|
| THRESHOLD | -60 a 0 dB | Nivel a partir del cual se comprime |
| RATIO | 1:1 a 100:1 | Intensidad de la compresión |
| KNEE | 0 a 24 dB | Actuación suave o dura |
| RANGE | 0 a 60 dB (60 = OFF) | Reducción de nivel máxima |
| ATTACK | 0,1 a 250 ms | Tiempo de ataque |
| RELEASE | 5 ms a 2,5 s, AUTO | Tiempo de liberación |
| HOLD | 0 a 500 ms | Tiempo de mantenimiento antes de la liberación |
| MAKEUP | -12 a +24 dB, AUTO | Compensa la reducción de nivel |
| MIX | 0 a 100 % | Proporción de señal comprimida |

Los grupos se llaman LEVEL, TIME y OUTPUT. HOLD y RANGE solo actúan con CLEAN y BUS. Con SMOOTH no muestran ningún valor. **AUTO** bajo RELEASE adapta el tiempo de liberación al material. Con SMOOTH se mueve entre 0,75 y 1,5 veces el valor ajustado; los extremos de la escala del control muestran ese rango. **AUTO** bajo MAKEUP existe con CLEAN y BUS. El botón muestra la compensación en dB.

El botón de presets de la cabecera indica el preset al que corresponde el ajuste. Si lleva un asterisco detrás, el ratio y el threshold se han medido a partir de la voz. Un preset fija el modo de trabajo, el ratio, el knee, los tiempos y el mix, pero no el threshold ni el makeup. Presets de fábrica para pistas: Voz hablada - broadcast, Voz hablada - suave, Música - glue de bus, Música - cama densa, Ambiente - colchón, Efectos - contener picos. Para grupos y máster: Máster - glue, Máster - densidad, Máster - control de picos, Grupo - diálogo, Grupo - música. "Valores de AUTO MIX" restablece el ajuste del automatismo.

### 9.7 BRTH: De-Breath

De-Breath atenúa las respiraciones entre las frases sin alterar el habla. Las respiraciones se detectan por su sonido, no solo por el volumen. La ventana se llama DE-BREATH.

[[IMG:debreath-2.png|El módulo DE-BREATH con vista general y lupa]]

El gráfico muestra arriba toda la pista y, debajo, una lupa alrededor del cursor de reproducción con la forma de onda antes y después del procesamiento. La leyenda distingue "Grabación", "Atenuada" y "Dudosa".

- Un clic en una respiración detectada la excluye del procesamiento; otro clic la vuelve a incluir.
- Un clic en una respiración dudosa la atenúa.
{{- Con la tecla Alt pulsada arrastras sobre una respiración y la marcas a mano.

Al pasar el ratón sobre una respiración, un aviso indica su estado y lo que hace un clic.}{- Con un teclado conectado: mantén pulsada la tecla Alt y arrastra sobre una respiración para marcarla a mano.}}

Barra de chips: la sensibilidad avanza con cada clic: **NORMAL**, **THOROUGH** (toma también respiraciones cortas y suaves), **CAREFUL** (solo atenúa respiraciones claras). En el modo Assist está fija en NORMAL. **BREATHS ONLY** reproduce solo las respiraciones, solo en la escucha y nunca en la exportación. La línea de información indica la latencia (0 ms) y, por ejemplo, "Respiraciones encontradas: 12, 2 a mano, 1 dudosas".

En el grupo **REDUCTION**, **RANGE** ajusta cuánto se atenúa cada respiración detectada (0 a 24 dB, valor por defecto 12 dB). Un doble clic en el control abre un campo de entrada. El grupo **HELP** resume el manejo.

De-Breath actúa donde está BRTH en la cadena (estándar: detrás del compresor). Actúa en la reproducción y en la exportación, pero no durante la grabación. El botón BRTH existe en todas las pistas. En el modo Assist activa y desactiva De-Breath; por defecto está activado en las pistas de voz y desactivado en las pistas de reproducción.

### 9.8 SAT: Saturate

Saturate añade una saturación como la que produce una válvula o una cinta magnética. El módulo solo actúa en el modo Manual y está desactivado por defecto. La ventana se llama SATURATE.

[[IMG:sat-2.png|El módulo SATURATE con curva característica y espectro]]

En la barra de chips bajo el gráfico eliges **TUBE** o **TAPE**, combinables en cada caso con **WARM**. A la izquierda, el gráfico muestra la curva característica (TRANSFER CURVE) y, a la derecha, el espectro, la entrada (IN) como línea y la salida (OUT) como superficie. A la derecha, IN y OUT muestran el nivel de pico. Por encima de 0 dBFS, la indicación se vuelve roja.

| Control | Rango | Función |
|---|---|---|
| DRIVE | 0 a 100 | Intensidad de la saturación |
| MIX | 0 a 100 | Proporción de señal saturada |
| OUTPUT | -24 a +24 dB | Nivel de salida |

Los grupos se llaman AMOUNT (DRIVE, MIX) y OUTPUT. Bajo DRIVE se indica cuánto cambia el nivel con una señal suave, por ejemplo "Nivel +1.5 dB". La línea de información indica la latencia. Hay nueve presets de fábrica en las categorías General, Válvula, Cinta y Warm, por ejemplo "Limpio" o "Válvula - color suave".

### 9.9 REV: reverberación

La reverberación sitúa una voz en un espacio, desde la pequeña cabina de locución hasta una gran sala. Solo actúa en el modo Manual y es el último eslabón de la cadena. A partir de la reverberación, una pista de voz pasa a ser estéreo, y la cola de reverberación se incluye en la exportación. La ventana se llama REVERB.

[[IMG:rev-2.png|El módulo de reverberación (REVERB)]]

En la cabecera están el botón de encendido (igual que el botón REV del channel strip), el menú de presets y **Guardar**. Guardar almacena el ajuste actual como preset propio.

El gráfico muestra el espectro de la salida y las curvas de las bandas. Con las pestañas **DECAY TIME** y **POST EQ** eliges qué bandas editas. Un clic en el gráfico crea una banda. Cada pestaña tiene hasta seis bandas. Una banda tiene encendido, forma, **FREQ**, **Q** y

- en DECAY TIME, **RATE**: cambia el tiempo de reverberación en esa zona de frecuencias (formas Bell, Low Shelf, High Shelf, Notch);
- en POST EQ, **GAIN** y la pendiente: cambian el sonido de la reverberación (formas Bell, Low Shelf, Low Cut, High Shelf, High Cut).

| Control | Rango | Valor por defecto | Función |
|---|---|---|---|
| DISTANCE | 0 a 100 % | 50 % | Distancia percibida de la voz |
| BRIGHTNESS | 0 a 100 % | 50 % | Brillante u oscuro |
| CHARACTER | 0 a 100 % | 30 % | Timbre de la sala |
| SPACE | 0,2 a 10 s | 2,5 s | Tiempo de reverberación, tamaño de la sala |
| DECAY RATE | 50 a 200 % | 100 % | Velocidad de la extinción |
| STEREO WIDTH | 0 a 120 % | 70 % | Anchura estéreo |
| MIX | 0 a 100 % | 30 % | Proporción de reverberación |
| PREDELAY | 0 a 500 ms | 0 ms | Separación entre la voz y la reverberación |

Los grupos se llaman ROOM (DISTANCE, BRIGHTNESS, CHARACTER), DECAY (SPACE, DECAY RATE) y OUTPUT (STEREO WIDTH, MIX). Abajo están INPUT y OUTPUT (-60 a +12 dB), cada uno con un PAN. Hay 29 presets de fábrica en los grupos Ambience, Small, Medium, Large, Very Large y Voice, por ejemplo Vocal Booth, Narrator Polish y Radio Studio.

{{## 10 Plug-ins y ranuras de insert

En las ranuras de insert cargas plug-ins de otros fabricantes en los formatos Audio Unit (AU, también AUv3) y VST3. No se ofrecen instrumentos. Los plug-ins solo están activos en el modo Manual. En el modo Assist las ranuras son visibles, pero no tienen efecto.

Cada pista, cada grupo, cada bus AUX y el máster tienen cinco ranuras cada uno; el channel strip CUE tiene una. Los plug-ins trabajan en orden de arriba abajo y van después de los módulos integrados.

### 10.1 Insertar un plug-in

1.  Haz clic en una ranura vacía. Se abre la selección, ordenada por fabricantes.
2.  Elige el plug-in. La ventana del plug-in se abre de inmediato.

### 10.2 Manejo en la ranura

| Manejo | Función |
|---|---|
| Clic en el nombre | Abrir la ventana del plug-in |
| Símbolo de encendido/apagado o Cmd+clic | Bypass (puentear el plug-in) |
| x al pasar el ratón por encima | Quitar el plug-in (Cmd+Z lo restaura) |
| Clic derecho | Menú con Abrir editor, Bypass, Quitar y Volver a escanear plug-ins... |

El botón **BYP**, a la derecha del título **INSERTS** de un channel strip de pista, puentea a la vez todos los plug-ins ([sección 8.2](#k8-2)). Los plug-ins de las pistas pueden escuchar un sidechain ([sección 8.6](#k8-6)).

Si hay una ventana de plug-in en primer plano, la app sigue pasando al transporte la barra espaciadora (Play/Stop), la tecla R (grabación) e Inicio.

### 10.3 Lista de plug-ins y nuevo escaneo

Al iniciarse, la app comprueba los plug-ins instalados. Cada plug-in se prueba en un proceso auxiliar propio. Si un plug-in falla, pasa a una lista de bloqueo y no pone en peligro la app. Tras instalar plug-ins nuevos o actualizar un plug-in, elige **Volver a escanear plug-ins...** en el menú de la ranura. Así también se vacía la lista de bloqueo, y los plug-ins que ya no existen desaparecen de la lista.

El retardo (latencia) de los plug-ins se compensa automáticamente, también en los grupos, en los buses AUX y en el máster, y en todos los caminos que forman las salidas y los envíos.

}{}}## 11 Automatización

La automatización graba los movimientos de los controles y los reproduce en cada reproducción. Así, por ejemplo, un pasaje se vuelve más bajo automáticamente y otro más alto. La automatización está disponible en el modo Manual. En el modo Assist, el botón AUTO se muestra en gris.

### 11.1 Parámetros automatizables

- Volumen (fader) en pistas, grupos, buses AUX, VCA y máster
- Pan
- Mute
{{- **Parámetros de plug-in:** cualquier control de un plug-in que muevas durante la grabación de automatización, tanto en pistas como en grupos, buses AUX y máster

El channel strip CUE no tiene automatización.
}{}}
### 11.2 Modos de automatización

El modo se elige con el botón de automatización del channel strip. Los nombres y el comportamiento corresponden a las DAW habituales:

| Modo | Color | Comportamiento |
|---|---|---|
| READ | gris | Reproduce la curva. El fader se puede mover de todos modos; una marca muestra el valor de la automatización. |
| TOUCH | azul claro | Solo escribe mientras se toca el control. Al soltarlo vuelve en 0,25 segundos a la curva existente. |
| LATCH | azul oscuro | Escribe desde el primer contacto y mantiene el último valor hasta STOP. |
| WRITE | rojo | Escribe de forma continua desde PLAY, también sin tocar. Tras una pasada, la pista cambia automáticamente a TOUCH. |
| TRIM (adicional) | amarillo | No escribe valores absolutos, sino una corrección de la curva existente, por ejemplo todo un ducking 2 dB más bajo. |

Automatización de mute: en **TOUCH**, la tecla de mute funciona como un pulsador y silencia mientras está pulsada. En **WRITE** se escribe desde el inicio; en **LATCH**, hasta STOP.

### 11.3 Automatización en la línea de tiempo

En la cabecera de pista cambias la vista entre forma de onda y volumen.{{ Alt+clic cambia todas las pistas.}{}} En la vista de volumen ves la curva y puedes poner, mover y eliminar puntos {{(seleccionarlos y pulsar Supr)}{(con un doble toque)}}. También el ducking de AUTO MIX se ve aquí como curva.

Los grupos, los buses AUX y el máster pueden mostrar cada uno su propio carril bajo las pistas. De fábrica, estos carriles están ocultos. El botón **BUS**, encima de las cabeceras de pista, abre un menú en el que muestras u ocultas cada carril por separado. Tu elección se guarda en el proyecto. En el modo Manual editas en el carril la curva de volumen{{ o, con **Elegir parámetro ...**, un parámetro de un plug-in del bus}{}}. En el modo Assist, el carril solo muestra la curva de volumen. Una estrella detrás del nombre indica que el bus tiene automatización. Un carril oculto sigue actuando. **Mostrar todo** los muestra todos.

Los modos de automatización se guardan con el proyecto.

## 12 Exportar

Con **EXPORT** en la barra de transporte creas los archivos de entrega: la mezcla terminada, si lo deseas la voz como archivo aparte{{, el vídeo con el sonido nuevo o un MXF para la emisión.}{ o el vídeo con el sonido nuevo.}} Todos los archivos van a una carpeta de entrega propia; los archivos existentes no se sobrescriben.

### 12.1 Procedimiento

1.  En el modo Assist, ejecuta **AUTO MIX** ([capítulo 7](#k7)); en el modo Manual, termina la mezcla.
{{2.  Pulsa **EXPORT**. Se abre la ventana de exportación.}{2.  Toca **EXPORT**. Se abre la ventana de exportación. Sin suscripción se abre la página **Suscripción**; allí exportas las pistas editadas sin procesar ([sección 1.4](#k1-4)).}}
3.  En el campo **Nombre**, escribe un nombre para la entrega. Si queda vacío, se usa el nombre del proyecto. Debajo, la línea "Carpeta y archivos:" muestra cómo se llamarán la carpeta de entrega y los archivos.
4.  Elige qué archivos se van a crear ([secciones 12.2](#k12-2), [12.4](#k12-4) y [12.8](#k12-8)). Si solo quieres entregar una parte del proyecto, marca la casilla del grupo **RANGO** ([sección 12.7](#k12-7)).
5.  Haz clic en **EXPORT**{{ o pulsa Return}{}}. Si **Destino** está en "Preguntar en cada exportación", eliges ahora la carpeta de destino; si no, la app escribe directamente en el destino elegido.

En lugar de exportar enseguida, con **Añadir a la cola** puedes reunir varias exportaciones y hacer que se ejecuten una tras otra ([sección 12.9](#k12-9)).

La ventana de exportación está dividida en grupos: **NOMBRE Y DESTINO**, **RANGO**, **VÍDEO**, **AUDIO**, **PARA OTROS PROGRAMAS** y **SONORIDAD**. Si una casilla está bloqueada, el motivo aparece al lado, por ejemplo {{"No hay vídeo en el proyecto", "Rango definido - solo audio" o "Solo con una fuente MXF".}{"No hay vídeo en el proyecto" o "Rango definido - solo audio".}}

{{**Destino:** en la fila **Destino** de la ventana de exportación eliges "Preguntar en cada exportación", uno de los destinos usados recientemente o **Elegir carpeta...**, por ejemplo una carpeta en un servidor. El destino se guarda en el proyecto y, con ello, también en las plantillas. Si al exportar no es accesible, por ejemplo porque la unidad del servidor no está conectada, o faltan permisos de escritura, la exportación se cancela con un mensaje en lugar de dejar los archivos en otro lugar. La ventana muestra entonces "Destino no accesible - ¿está conectado el servidor?".

}{**Destino:** en la fila **Destino** de la ventana de exportación eliges "Preguntar en cada exportación" o **Elegir carpeta...**, por ejemplo una carpeta en iCloud Drive, en una memoria USB o en la carpeta de la app. La app recuerda la carpeta incluso después de reiniciarla. Si ya no es accesible, por ejemplo porque falta la memoria USB, la ventana lo indica; conéctala o vuelve a elegir la carpeta. El destino se guarda en el proyecto.

}}En la carpeta de destino se crea una subcarpeta con el nombre de la entrega. Los archivos se llaman, por ejemplo, `Beitrag_2026-11-19_v1_mix.wav` y `Beitrag_2026-11-19_v1_voice.wav`. Con cada exportación adicional sube el número de versión (v2, v3, etc.).

### 12.2 Audio

| Fila | Contenido | Valor por defecto |
|---|---|---|
| Mezcla de audio | Mezcla terminada (estéreo o mono) | activado, WAV 24 bits |
| Stem de voz | Solo la voz o las voces, por ejemplo para una remezcla posterior | desactivado |
| Cada pista por separado (un archivo por pista, antes de grupos y máster) | Un archivo por pista con el fader, el pan y la automatización de la pista, pero sin grupos, máster ni normalización. Formato igual que el stem de voz | desactivado |

{{Formatos disponibles: WAV, AIFF, AAC (.m4a), MP3, MP2 (.mp2), MP2 (.wav), FLAC y Opus.}{Formatos disponibles: WAV, AIFF, AAC (.m4a) y FLAC. MP3, MP2 y Opus solo los escribe la versión para Mac; para ello, pasa el proyecto al Mac ([sección 15.9](#k15-9)).}}

| Ajuste | Opciones | Limitación |
|---|---|---|
| Frecuencia de muestreo | Proyecto, 44,1, 48, 88,2 o 96 kHz | {{MP2 y MP3 como máximo 48 kHz, Opus siempre 48 kHz }{}}|
| Profundidad de bits (WAV, AIFF, FLAC) | 16 bits con dither, 24 bits, 32 bits float | FLAC como máximo 24 bits |
| Tasa de bits {{(MP3, AAC, MP2, Opus)}{(AAC)}} | 128, 192, 256 o 320 kbit/s | {{384 kbit/s solo con MP2}{Mono como máximo 256 kbit/s}} |

**Mono:** en la fila **Mezcla de audio**, elige **Stereo** o **Mono** a la derecha del formato. El archivo mono tiene un solo canal y contiene la media de los canales izquierdo y derecho de la mezcla terminada. Lo que está en el centro, como la voz, suena igual de fuerte en dos altavoces que en la mezcla estéreo. Un medidor que mida solo el archivo indica 3 LU menos que el objetivo. El mensaje tras la exportación lo indica. Las partes estéreo amplias pierden nivel en mono. A partir de una diferencia de 1 LU, la app indica cuánto más baja es la mezcla mono que la estéreo.{{ En mono las tasas de bits son menores: MP2 como máximo 192 kbit/s, AAC y Opus como máximo 256 kbit/s. Según sus propios requisitos, Apple Podcasts solo acepta archivos mono en MP3.}{}}

Los archivos WAV reciben una marca de tiempo según el estándar BWF, a partir del código de tiempo inicial del proyecto.

**Cada pista por separado:** los archivos están en la misma carpeta de entrega y llevan el número y el nombre de la pista, por ejemplo `Beitrag_2026-12-04_v1_01_Sprecher.wav`. Todos los archivos tienen la misma duración y empiezan al principio de la línea de tiempo. Por eso se pueden colocar directamente uno debajo de otro en otro programa. Los archivos de pista no se limitan. Si una pista supera 0 dBFS, la app avisa tras la exportación de que hay archivos de pista que saturan. Elige entonces para el stem de voz WAV de 32 bits float.

{{La lista de edición para otras DAW está en el grupo **PARA OTROS PROGRAMAS** ([sección 12.8](#k12-8)).}{El informe de música está en el grupo **PARA OTROS PROGRAMAS** ([sección 12.8](#k12-8)).}}

### 12.3 Normalizar

La casilla "Normalizar a -23 LUFS (...)" lleva el archivo a la sonoridad objetivo del perfil y limita los picos con un limitador de true peak. El valor del rótulo depende del perfil. Con el perfil Studio 0 dB, en su lugar se normaliza a un nivel de pico de 0 dBTP.

- En el modo Assist ya normaliza AUTO MIX. La exportación entrega la mezcla terminada.
- En el modo Manual solo se normaliza si la casilla está marcada. Una línea de la ventana indica cuánto se desvía entonces el archivo de tu escucha.
- La casilla se aplica solo a la exportación actual.
- Además puedes elegir "Limitar el rango de sonoridad (LRA a 6 LU, multibanda)". Esta opción reduce las grandes variaciones de volumen.

{{### 12.4 Vídeo y MXF

En el grupo **VÍDEO** eliges **Vídeo (MOV/MP4)** o **MXF (broadcast)**. Está activa la opción que corresponde al vídeo cargado. La imagen se adopta sin cambios y se inserta el sonido nuevo. Si hay un rango elegido ([sección 12.7](#k12-7)), ambas opciones están bloqueadas. La incrustación del vídeo se puede detener con **Cancelar** en la ventana de progreso: el archivo de vídeo empezado se elimina y los archivos de audio ya escritos se conservan.

Con MXF hay ajustes adicionales:

- **Perfil de entrega:** EBU R128, US ATSC - IT 8, Stereo, DE ARD/ZDF - HDF01a, JP ARIB - RDD9, FR CST - AS-10. Si la normalización está activada ([sección 12.3](#k12-3)), en la exportación MXF el perfil de sonoridad se rige por el perfil de entrega. La ventana muestra entonces "El perfil de sonoridad sigue al perfil de entrega: ...", y la línea de la normalización ya indica el nuevo objetivo. La app cambia el perfil de sonoridad del proyecto en consecuencia al exportar e indica el cambio en el mensaje tras la exportación. Con Deshacer anulas el cambio. Los niveles de las tomas, las líneas de AUTO MIX y el clip gain no cambian.
- **Número de pistas:** 8 o 16 pistas de audio. Los perfiles de entrega JP ARIB - RDD9 y FR CST - AS-10 solo admiten 8 pistas de audio. Con ellos, la app cambia a 8 y lo indica.
- Preset para las pistas de audio, por ejemplo "Mezcla 1+2, voz 7+8". En "Mis presets" están tus asignaciones guardadas.
- **Asignación de pistas:** para cada pista (T1 a T8 o T16) fijas qué lleva (mezcla L o R, voz, silencio o un canal de la fuente). La denominación de una pista es solo un nombre y no cambia su contenido.

Con **Guardar asignación como preset...** en la lista de presets guardas la asignación actual con un nombre. Se guardan el número de pistas y el contenido y la denominación de cada pista.

Junto al MXF se crea automáticamente una hoja de asignación (`<Nombre>_tracks.txt`) que describe la asignación real de las pistas.

}{### 12.4 Vídeo

En el grupo **VÍDEO** eliges **Vídeo (MOV/MP4)**. La imagen se adopta sin cambios y se inserta el sonido nuevo. Si hay un rango elegido ([sección 12.7](#k12-7)), la opción está bloqueada. La incrustación del vídeo se puede detener con **Cancelar** en la ventana de progreso: el archivo de vídeo empezado se elimina y los archivos de audio ya escritos se conservan. Un MXF para la emisión solo lo escribe la versión para Mac.

}}### 12.5 Podcast: capítulos y datos del episodio

Para empezar un podcast nuevo, elige **ARCHIVO** \> **Nuevo desde plantilla** \> **Podcast (4 pistas, -16 LUFS)**. El proyecto tiene entonces cuatro pistas, una para voz, otra para sonido directo, otra para ambiente y otra para música, además del perfil de sonoridad Podcast y el estilo de mezcla Podcast / tertulia. El editor de guion está visible; el vídeo y el prompter están ocultos.

1.  Coloca el cursor de reproducción al principio del capítulo y elige **Poner capítulo en el cursor de reproducción** en el menú **MARKER**, debajo de la línea de tiempo{{ (Cmd+Shift+Return)}{}}. También funciona durante la reproducción.
2.  Escribe el título: el capítulo aparece como un marcapáginas violeta en la regla. Un clic en su texto abre el campo del título, arrastrar el marcapáginas mueve el capítulo y un doble clic en él lo elimina. Los capítulos sin título no se exportan. La imagen y el enlace se ponen en la ventana Capítulos (**MARKER** \> **Editar capítulos...**{{, Cmd+Shift+K}{}}).
3.  En **PROYECTO...** \> EPISODIO escribe el título, el autor, el programa, el comentario y la imagen de portada. La imagen de portada debe ser cuadrada y medir de 1400 a 3000 píxeles; las imágenes de capítulo, al menos 600 píxeles.

En EPISODIO, la ventana de exportación muestra el título y el número de capítulos e indica dónde se escriben.{{ Solo el formato MP3 lleva título, portada y capítulos.}{}} Mientras el proyecto no esté guardado, la ventana propone el título del episodio como nombre de archivo. {{Al exportar, la mezcla recibe etiquetas ID3 y capítulos. Además se crea un archivo de capítulos}{En el propio archivo de audio, el título, la portada y los capítulos solo se incluyen con el formato MP3, que escribe la versión para Mac. Al exportar, en cambio, sí se crea un archivo de capítulos}} `<Nombre>-chapters.json` según el estándar Podcasting 2.0, junto con las imágenes de los capítulos. A partir de tres capítulos se crea además `<Nombre>-youtube-chapters.txt` con marcas de tiempo y títulos para pegar en la descripción del vídeo en YouTube. El primer capítulo aparece en 00:00. YouTube exige al menos tres capítulos de al menos 10 segundos cada uno. Si un capítulo es más corto, el archivo no se crea y el mensaje tras la exportación indica el motivo. Los capítulos, el archivo de capítulos y la lista de YouTube solo se crean si se exporta la **Mezcla de audio**.

**Capítulos de un MP3:** si importas un MP3 con capítulos como primer material en un proyecto vacío, la aplicación incorpora los capítulos con título, imagen y enlace, además de título, autor y programa. Así puedes seguir trabajando en un episodio terminado. Si el proyecto ya contiene material, los capítulos se convierten en marcadores.

### 12.6 Subtítulos y transcripción

Los subtítulos se exportan en el editor de guion (botón **GUION**) con **TEXT EXPORT**. Puedes elegir SubRip (.srt), WebVTT (.vtt), texto sin formato (.txt) y JSON (Podcast 2.0). En el mismo menú hay dos opciones. **Nombres de los hablantes** (activado de serie) escribe los nombres de los hablantes en el texto sin formato y en los subtítulos: en SubRip delante del texto cuando empieza otro hablante, en WebVTT como etiqueta de hablante en cada subtítulo. Los subtítulos solo nombran a los hablantes si hay más de uno. **Marcas de tiempo en el texto** (desactivado de serie) pone la hora delante de cada párrafo del texto sin formato, por ejemplo `[00:01:35]`. Los párrafos son los mismos que en el editor de guion. El texto de las tomas y pistas silenciadas no se incluye en el archivo, tampoco cuando una pista queda muda por el solo de otra. El menú indica las pistas afectadas antes de exportar.

### 12.7 Exportar solo un rango

En lugar de todo el proyecto puedes exportar el rango de la regla ([sección 4.3](#k4-3)):

1.  Define un rango en la regla.
2.  En la ventana de exportación, en el grupo **RANGO**, marca la casilla "Solo el rango de la regla: ...". Detrás aparecen el inicio y el final del rango como tiempo a partir del código de tiempo inicial. Si **LOOP** está activado, la casilla ya está marcada.
3.  Haz clic en **EXPORT**.

Si no hay ningún rango definido, la casilla dice "Solo un rango (define primero un rango en la regla)" y no se puede elegir.

- Un rango solo entrega audio. {{El vídeo, el MXF, la lista de edición y el AAF quedan bloqueados, porque describen todo el proyecto.}{El vídeo queda entonces bloqueado, porque necesita todo el proyecto.}}
- Se corta la mezcla terminada, es decir, exactamente lo que oyes en ese punto, incluida una cola de reverberación que empiece antes del rango. Más allá del final del rango no se extingue nada.
- La sonoridad y la normalización se refieren a todo el programa, no al fragmento. El mensaje tras la exportación lo indica.
- El nombre de la mezcla y del stem de voz incluye el rango, por ejemplo `_range-10h00m05s-10h00m35s`. Así una entrega parcial nunca parece la completa.
- **Cada pista por separado** y el informe de música solo tienen en cuenta el rango.

{{Una exportación desde Stream Deck u OSC entrega siempre todo el proyecto, aunque haya un rango definido en la regla.

}{}}{{### 12.8 Para otros programas: lista de edición, AAF e informe de música}{### 12.8 Para otros programas: informe de música y datos cart}}

En el grupo **PARA OTROS PROGRAMAS** eliges los complementos de la entrega.

| Casilla | Resultado | Requisito |
|---|---|---|
{{| Lista de edición para otras DAW (AES31, .adl) | Lista de edición para abrir el proyecto en otra DAW | Proyecto guardado, sin rango |
| Informe de música (CSV y PDF) | Lista de todos los pasajes musicales como tabla (CSV) y como PDF | Al menos un pasaje musical |
}{| Informe de música (CSV) | Lista de todos los pasajes musicales como tabla (CSV) | Al menos un pasaje musical |
}}{{| Proyecto para otras DAW con medios (AAF, .aaf) | Archivo AAF con todas las pistas y regiones, junto con una carpeta con copias de los archivos de audio | Proyecto guardado, sin rango |
}{}}| Datos cart para la automatización radiofónica (en el WAV de la mezcla) | Datos cart en el archivo WAV de la mezcla | **Mezcla de audio** como WAV{{ o MP2 (.wav)}{}} |

{{**Proyecto con medios (AAF):** se crean el archivo `<Nombre>.aaf` y, al lado, la carpeta `<Nombre>_AAF_Media` con copias de los archivos de audio utilizados. El AAF remite a esas copias, así que la carpeta de entrega está completa.

El AAF contiene:

- cada pista con sus regiones: posición, punto de entrada en el archivo de origen y duración;
- el nivel de las regiones junto con la línea de clip gain;
- fundidos y fundidos cruzados;
- el código de tiempo inicial y la velocidad de fotogramas del proyecto.

Las pistas estéreo se escriben como dos pistas mono (izquierda y derecha). Las formas de fundido que AAF no conoce salen como fundido lineal.

El AAF no incluye faders, pan, automatización, plug-ins ni el procesamiento integrado (módulos de sonido). La mezcla se hace en el programa que lo recibe. Faltan las regiones silenciadas y las regiones con una frecuencia de muestreo distinta de la del proyecto. Lo que se ha omitido o adaptado lo indica el mensaje tras la exportación, por ejemplo "AAF escrito - 2 regiones omitidas (silenciadas, sin guardar o con otra frecuencia de muestreo)". Si el proyecto aún no está guardado, aparece "Guarda primero el proyecto: el AAF apunta a sus archivos de audio."

}{}}**Informe de música:** enumera cada pasaje musical en orden cronológico, por ejemplo para declararlo a una entidad de gestión de derechos. Cuenta cada región de una pista con el rol Música. Quedan fuera las pistas silenciadas o desactivadas y las regiones silenciadas. No se tienen en cuenta los silencios por automatización, el solo de otras pistas ni los puntos tapados por otras regiones. Por eso, en caso de duda, la lista puede contener un pasaje más de los que se oyen.

| Columna | Contenido |
|---|---|
| N.º | Número correlativo |
| Título, Intérprete, Compositor, Editorial, Álbum, ISRC, Copyright | Datos del archivo de música. Si falta el título, aparece el nombre del archivo |
| Archivo de origen | Nombre del archivo importado |
| Pista | Nombre de la pista |
| Entrada, Salida | Código de tiempo a partir del código de tiempo inicial del proyecto |
| Duración | Minutos:segundos |

La app lee los datos del archivo al importar un archivo de audio{{ y al importar un AAF}{}}, por ejemplo de las etiquetas ID3 de un MP3 o de los datos de un archivo M4A, AIFF o WAV. Se quedan en la región aunque el archivo se haya convertido a otro formato dentro del proyecto. Los cambios posteriores en el archivo original no llegan al proyecto.

{{Se crean `<Nombre>_music_report.csv` y `<Nombre>_music_report.pdf`. El archivo CSV usa punto y coma y se abre en las hojas de cálculo habituales con los acentos correctos. El PDF, en A4 apaisado, indica arriba el número de pasajes musicales y su duración total, por ejemplo "Pasajes musicales: 4, total 3:12". }{Se crea `<Nombre>_music_report.csv`. El archivo usa punto y coma y se abre en las hojas de cálculo habituales con los acentos correctos. La versión en PDF la escribe la app para Mac. }}El informe de música no necesita un proyecto guardado. Con un rango ([sección 12.7](#k12-7)) solo contiene los pasajes del rango, recortados al rango. Si el proyecto no contiene música, no se escribe ningún archivo, y el mensaje tras la exportación lo indica.

**Datos cart para la automatización radiofónica:** muchos sistemas de automatización radiofónica leen el título, el identificador y el periodo de emisión directamente del archivo WAV (cart chunk según AES46). Introduce los datos en **PROYECTO...** \> AUTOMATIZACIÓN RADIOFÓNICA (CART) ([sección 15.3](#k15-3)). Con la casilla activada se escriben en el archivo de la mezcla, no en los stems. Los marcadores con un identificador cart ([sección 4.5](#k4-5)) se añaden como marcas de tiempo, ocho como máximo. El mensaje tras la exportación las indica.

### 12.9 Cola de exportación

Con la cola creas varias exportaciones con ajustes distintos y haces que se ejecuten una tras otra, por ejemplo {{una mezcla WAV, una mezcla MP3 y un MXF}{una mezcla WAV y una mezcla AAC}}.

1.  En la ventana de exportación, elige los ajustes de la primera exportación y haz clic en **Añadir a la cola**. Se abre la ventana **Cola de exportación**; la ventana de exportación sigue abierta.
2.  Cambia los ajustes para la siguiente exportación y vuelve a hacer clic en **Añadir a la cola**.
3.  En la ventana **Cola de exportación**, haz clic en **Iniciar cola**.

La ventana se abre en cualquier momento con Archivo \> **Cola de exportación...**. Cada trabajo muestra el nombre, las salidas y la carpeta de destino, además de su estado: en espera, en curso, terminado, terminado con avisos, fallido o cancelado. **Quitar** elimina el trabajo elegido; **Quitar terminados**, todos los que ya no están en espera. Al final, la app avisa "Cola de exportación terminada: ... hechos, ... sin hacer."

- Se guardan los ajustes de la ventana de exportación: salidas y formatos, nombre, destino, normalización, rango de sonoridad y un rango elegido. Al procesar cada trabajo se calcula con el estado actual del proyecto. Cada trabajo entrega los mismos archivos que la misma exportación con **EXPORT**.
- Si **Destino** está en "Preguntar en cada exportación", un trabajo usa la última carpeta de exportación utilizada. No se pregunta.
- Si la carpeta de destino de un trabajo no es accesible, el trabajo se salta con "fallido: destino no accesible" y los demás siguen.

### 12.10 Exportar región como archivo

{{Un clic derecho en una región y **Exportar región como archivo...** guarda el audio de esa región como archivo propio. El nombre del archivo y la carpeta los eliges en el diálogo siguiente. Se proponen el nombre de la región y la última carpeta de exportación utilizada.}{Haz una pulsación larga en una región y elige **Exportar región como archivo...**. La app guarda el audio de esa región en un archivo propio. La carpeta la eliges en el diálogo siguiente; el archivo se llama como la región. También funciona sin suscripción.}}

- Se exporta el audio que se oye en la región, es decir, dentro de sus límites en la línea de tiempo.
- Formato: WAV de 24 bits con la frecuencia de muestreo de la región. Una región mono sigue siendo mono.
- El clip gain, los fundidos y el procesamiento de la pista no se incluyen. Si necesitas el resultado sonoro, exporta con **Cada pista por separado** y un rango ([sección 12.7](#k12-7)) o usa Renderizar en el sitio ([sección 12.11](#k12-11)).
- El archivo lleva una marca de tiempo BWF con la posición de la región en la línea de tiempo, a partir del código de tiempo inicial del proyecto.

### 12.11 Renderizar en el sitio

Renderizar en el sitio calcula una pista {{con su channel strip y sus inserts en una pista de audio nueva.}{con sus módulos de sonido en una pista de audio nueva. La función forma parte de la suscripción ([sección 1.4](#k1-4)).}} Así ahorras potencia de cálculo o fijas un estado del sonido. La función solo existe en el modo Manual.

1.  Haz clic derecho en la cabecera de pista y elige **Renderizar en el sitio...**.
2.  En la ventana **Renderizar en el sitio**, ajusta:
    - **Nombre de la pista nueva:** se propone el nombre de la pista con la terminación `.rnd`.
    - **Renderizar:** **Channel strip e inserts** o **Salida de pista con fader y panorama**.
    - **Pista de origen:** **Desactivar** (ajuste por defecto), **Silenciar** o **Conservar**.
3.  Haz clic en **Renderizar**.

La pista nueva se crea justo debajo de la pista de origen. {{No tiene rol, ni inserts, ni módulos}{No tiene rol ni módulos}} de sonido, porque el sonido ya está en el archivo. El proceso es un único paso de deshacer.

| Renderizar | Qué se calcula | Pista nueva |
|---|---|---|
| Channel strip e inserts | Señal antes del fader | Adopta el fader, el pan, la automatización, los envíos, la salida, el VCA y el Link de la pista de origen y por eso suena igual que ella |
| Salida de pista con fader y panorama | Salida de la pista con fader, pan y automatización | Fader a 0 dB, pan en el centro, sin automatización. Salida y envíos como en la pista de origen |

Si has seleccionado un rango de tiempo en la pista ([sección 6.3](#k6-3)), solo se renderiza ese rango. La ventana lo indica, y la línea **Pista de origen** se llama entonces **Regiones del rango en la pista de origen**: solo se desactivan o se silencian las regiones del rango.

La pista tiene que estar activa y audible, es decir, no puede estar silenciada, y el solo de las demás pistas tiene que estar desactivado. Si una pista mono pasa a estéreo por su channel strip y su pan no está en el centro, renderiza la salida de la pista. En ese caso la app lo indica.

### 12.12 Curva de sonoridad

La curva de sonoridad muestra, como carril propio "SONORIDAD" bajo las pistas y los carriles de bus, lo fuerte que suena la mezcla renderizada a lo largo del tiempo. La activas y desactivas con Vista \> **Curva de sonoridad**; de fábrica está visible. El ajuste se mantiene tras reiniciar.

- Se mide la mezcla que escribe la exportación, no la escucha en curso. Antes del primer **AUTO MIX** o de la primera exportación, y tras cada cambio que deja la mezcla desactualizada, el carril aparece en gris y muestra "AUTO MIX o la exportación miden la mezcla".
- La línea azul es la sonoridad momentánea (Momentary, 400 ms) y la blanca, la sonoridad a corto plazo (Short-Term, 3 s), medidas cada 100 ms según EBU R128.
- A la izquierda aparecen la sonoridad integrada de todo el programa y el valor objetivo del perfil de sonoridad.
- La línea verde muestra el valor objetivo y la banda verde, la tolerancia de 1 LU por encima y por debajo. La línea roja está 5 LU por encima del objetivo. Los puntos en los que la sonoridad a corto plazo la supera aparecen con fondo rojo.

{{## 13 Grabación remota, cámara virtual y cue

En la grabación remota, el locutor está en otro lugar y se conecta a través de un servicio de navegador o de videoconferencia. Para ello, voyzSESSION PRO incluye un dispositivo de audio virtual propio y una cámara virtual. El locutor ve tu imagen, oye el vídeo y la dirección y habla directamente en tu pista de grabación.

### 13.1 Configuración inicial

1.  **Instalar el controlador de audio:** en Ajustes \> Audio/vídeo..., en el dispositivo de audio virtual, haz clic en **Instalar**. Después reinicia la app. Se crean dos dispositivos: voyzSESSION Send (salida de la app) y voyzSESSION Return (entrada a la app). Para quitarlo, haz clic en **Quitar** en el mismo lugar.
2.  **Instalar la cámara:** en el menú de la app, elige **Instalar cámara virtual...**. Para ello la app debe estar en la carpeta Aplicaciones. macOS pide una autorización en Ajustes del Sistema \> General \> Ítems de inicio y extensiones \> Extensiones de cámara. Puede que sea necesario reiniciar. **Estado de la cámara virtual...** indica si la cámara está activa. Para eliminarla: **Eliminar cámara virtual...** en el menú de la app.
3.  En los ajustes de A/V, activa **Cámara virtual (vídeo a navegadores)**.


### 13.2 Realizar una sesión

1.  En el servicio de videoconferencia o de navegador (por ejemplo SessionLink PRO, Zoom o Teams), configura: micrófono = voyzSESSION Send, altavoz = voyzSESSION Return, cámara = voyzSESSION.
2.  En voyzSESSION PRO, asigna a la pista de voz la entrada voyzSESSION Return L (o R).
3.  En el mezclador, en el channel strip **CUE**, mide la latencia con **MEDIR**. La app envía un tono de prueba suave al locutor y lo busca en la ruta de retorno. El resultado se muestra en milisegundos.
4.  Graba como de costumbre ([capítulo 4](#k4)).
5.  **Después de la grabación:** clic derecho en la toma \> **Alinear por latencia del enlace**. La toma se desplaza hacia delante el retardo medido y vuelve a quedar sincronizada con la imagen.

### 13.3 Cue: lo que oye el locutor

La ruta de cue hacia el locutor contiene el sonido del vídeo y de las pistas de reproducción, las tomas grabadas hasta el momento y el talkback. La propia voz en directo no se devuelve, para que el locutor no se oiga con retardo.

- **TALK** en el channel strip **CUE** activa el micrófono de talkback, solo con el transporte parado. El talkback nunca se oye en tus propios altavoces.
- El fader de cue regula el volumen hacia el locutor (-48 a +6 dB). Se envía a -23 LUFS.
- En la reproducción normal, la ruta de retorno solo se oye si en la pista está activa la tecla I (escuchar la entrada). Durante la grabación se oye siempre.

### 13.4 Ventana de cabina y ventana de vídeo

Para un locutor en tu propia cabina está la ventana de cabina (Ventana \> Ventana de cabina, Cmd+Shift+B). Se muestra en un monitor conectado por HDMI y, por tanto, sin retardo. A la izquierda está el prompter, a la derecha la imagen con código de tiempo; durante la grabación aparece un marco rojo. La ventana de vídeo (Ventana \> Ventana de vídeo, Cmd+9) muestra solo el vídeo, sin marco. En Ventana \> Vídeo en eliges dónde aparece (automáticamente, en una pantalla externa o como ventana) y muestras el código de tiempo. La imagen o la vista de cabina también se puede enviar a un dispositivo de vídeo ([sección 13.5](#k13-5)).

### 13.5 Enviar la imagen a un dispositivo de vídeo

voyzSESSION PRO puede enviar la imagen por un dispositivo de vídeo de Blackmagic Design, por ejemplo a un monitor de control o al monitor de la cabina del locutor. La salida se ha comprobado con el UltraStudio Express Monitor 3G. El sonido sigue saliendo por tu interfaz.

**Configuración**

1.  Descarga "Desktop Video" en la versión 16 o posterior desde la página de soporte de Blackmagic Design e instálalo. Comprueba qué versión de macOS exige el controlador: puede ser más reciente que la que necesita voyzSESSION PRO.
2.  Después, macOS avisa de que hay extensiones nuevas. Abre Ajustes del Sistema \> General \> Ítems de inicio y extensiones, elige en "Extensiones" la pestaña "Por categoría" y activa las entradas de Blackmagic. Son varias, y puede que la siguiente no aparezca hasta que la anterior esté activada.
3.  Conecta el dispositivo con un cable Thunderbolt. Un simple cable de carga USB-C entra en el conector, pero no basta: la app no encontrará el dispositivo.

**Activación:** abre Ajustes \> Audio/vídeo... y elige en la sección **HARDWARE DE VÍDEO**, en **CONTENIDO**, qué muestra el dispositivo. La misma selección está en el menú Ventana \> Vídeo en \> Hardware de vídeo.

- **Solo imagen:** el vídeo a pantalla completa, sin elementos superpuestos. Durante el pre-roll se ve el streamer si está activado ([sección 4.2](#k4-2)).
- **Imagen y código de tiempo:** el vídeo en grande, con una franja debajo que muestra el código de tiempo. Se pone rojo durante el pre-roll y la grabación.
- **Cabina (prompter, imagen, código de tiempo):** la vista de la ventana de cabina, con el prompter a la izquierda, la imagen con código de tiempo a la derecha y un marco rojo durante la grabación.
- **FORMATO:** el formato que admite tu monitor. 1080p50 sirve para material de 25 y de 50 fotogramas por segundo. Con material de 23,976 o 24 fotogramas, elige el formato con la misma velocidad; de lo contrario, los fotogramas se repiten de forma irregular.
- **DESFASE DE LA IMAGEN:** muchos monitores muestran la imagen con retardo. Elige un valor con la indicación "antes" hasta que imagen y sonido coincidan.

Los ajustes valen para el Mac, no para el proyecto, y se conservan tras reiniciar. Si desconectas el dispositivo, la app sigue funcionando; cuando lo vuelves a conectar, la imagen regresa.

**La opción está en gris:** el motivo se indica al lado. O falta el controlador, o es demasiado antiguo (se necesita Desktop Video 16 o posterior), o no hay ningún dispositivo conectado. Si la app indica "Otra aplicación está usando el dispositivo de vídeo.", detén allí la salida de vídeo.

}{}}{{## 14 Control externo: Stream Deck, superficies de control, OSC

voyzSESSION PRO se puede controlar con un Elgato Stream Deck, una superficie Mackie Control o por OSC. Esto resulta útil, por ejemplo, cuando un locutor trabaja solo en la cabina.

### 14.1 Stream Deck

1.  En el menú de la app, elige **Stream Deck: instalar plug-in...**. El software de Elgato adopta el plug-in.
2.  En **Stream Deck: cargar disposición**, elige la plantilla adecuada: Stream Deck (15 teclas), Stream Deck MK.2 (15 teclas), Stream Deck Mini (6 teclas), Stream Deck XL (32 teclas) o Stream Deck + (controles giratorios).
3.  En los ajustes de A/V, activa **Control remoto OSC**. El plug-in se comunica con la app por OSC.

Las teclas muestran el estado de la app, por ejemplo activado/desactivado o valores actuales. Las teclas del channel strip están en el mismo orden que en el mezclador y también conmutan pistas de reproducción.

### 14.2 Superficie Mackie Control (MCU)

En los ajustes de A/V, en **CONTROLADOR DE FADERS MCU (MIDI)**, elige el puerto MIDI de tu superficie. La indicación **RECIBIENDO** muestra que llegan datos de la superficie.

| Elemento de la superficie | Función |
|---|---|
| 8 faders (sensibles al tacto) | Volumen de los channel strips, como el fader de la pantalla |
| V-Pot, pulsar V-Pot | Pan, pan al centro |
| REC, SOLO, MUTE, SELECT | Por channel strip (REC en pistas, no en buses) |
| PLAY, STOP, RECORD | Transporte (STOP con el transporte parado salta al principio) |
| CYCLE | Loop |
| Retroceso, avance | Bobinar |
| BANK, CHANNEL | Desplazar el banco de faders 8 channel strips o 1 |

El banco de faders contiene primero las pistas, luego tus grupos y buses AUX, los faders VCA, los grupos VOICE e IT, si existen, y por último el máster. El visor de código de tiempo de la superficie avanza a la par.

### 14.3 OSC y pantallas en el navegador

- **OSC:** con **Control remoto OSC**, la app recibe en el puerto 8000. Por defecto solo acepta comandos de programas del mismo ordenador, por ejemplo del Stream Deck. Para una superficie de control o un script en otro ordenador, activa **Aceptar OSC de otros ordenadores**. Entonces cualquier dispositivo de la red puede controlar la app, porque OSC no tiene contraseña. El conmutador actúa de inmediato y solo se puede usar con el control remoto OSC activado. Si OSC ya estaba activado antes de actualizar a la versión 2.1, la recepción desde la red sigue activada.
- **Respuestas:** la app devuelve los estados, por defecto a 127.0.0.1:9000 (modificable en **RESPUESTA OSC A**, por ejemplo `192.168.1.42:9000` para otro ordenador).
- Por OSC se puede acceder al transporte, a las funciones de pista (arm, solo, mute, modo de automatización, polaridad), a la edición, los marcadores, las vistas, mono y dim de la escucha, **AUTO MIX**, guardar, exportar y talkback. Una exportación por OSC entrega siempre todo el proyecto ([sección 12.7](#k12-7)). En una consola OSC con banco de faders, los faders VCA están detrás de los buses AUX, con fader, mute, solo y nombre.
- **Pantallas de la superficie de control en el navegador:** activa **Pantallas de la superficie de control (web)**, copia las direcciones con **COPIAR URL** y ábrelas en una tableta o en un segundo ordenador de la misma red (puerto 8422, con clave de acceso en la dirección). La conexión no está cifrada: quien pueda leer el tráfico de la red ve la clave de acceso y también puede abrir las pantallas. El proyecto y la mezcla no se pueden modificar así, solo ver; la tesela táctil puede además desplazar y ampliar la vista de la línea de tiempo.

}{}}## 15 Ajustes, proyectos, guardar y recuperar

### 15.1 Ajustes > General{{ (Cmd+,)}{}}

| Fila | Función |
|---|---|
| Idioma | Automático (idioma del sistema), Deutsch, English, Français, Español, Italiano, Português. El cambio se aplica en el próximo inicio. |
| Idioma del prompter | Idioma en el que el reconocimiento de voz sigue el texto |
| Control de nivel | "Mostrar el control de nivel al iniciar" activado o desactivado. Desactivado por defecto. |
| Transcripción | "Transcribir grabaciones automáticamente" activado o desactivado.{{ Desactivado por defecto:}{ Necesita el modelo de voz. Desactivado por defecto:}} la app transcribe entonces en cuanto el editor de guion está visible o una función necesita el texto ([sección 5.2](#k5-2)). |
| Idioma de la transcripción | **Automático (detectar)** o un idioma fijo. Se aplica a las grabaciones que se transcriban después. |
| Consejos | "Volver a mostrar los consejos" vuelve a mostrar los avisos que solo aparecen una vez |
| Copias de seguridad del proyecto | Cuántas versiones anteriores del archivo del proyecto se conservan: Desactivado, 3, 5, 10, 20 o 50. Por defecto, 10 ([sección 15.4](#k15-4)) |

Directamente en el menú Ajustes está el conmutador **Fundido cruzado al solapar** (activado por defecto, consulta el [capítulo 6](#k6)).

### 15.2 Ajustes > Audio/vídeo (botón A/V...)

La ventana está dividida en los grupos **DISPOSITIVO DE AUDIO**,{{ **HARDWARE DE VÍDEO**,}{}} **ENRUTAMIENTO**{{, **MONITORIZACIÓN Y GRABACIÓN** y **CONTROL**}{ y **MONITORIZACIÓN Y GRABACIÓN**}}.

{{- **SALIDA y ENTRADA:** dispositivo de salida y de entrada, que se eligen por separado, por ejemplo un micrófono USB junto con una interfaz.
}{- **SALIDA y ENTRADA:** el dispositivo lo determina iPadOS. Una interfaz, un micrófono USB o unos auriculares conectados se usan automáticamente.
}}- **FRECUENCIA DE MUESTREO y TAMAÑO DE BÚFER:** tamaño de búfer de 32 a 1024 muestras. Un búfer pequeño reduce el retardo en los auriculares, pero aumenta la carga de cálculo. Debajo figura el retardo total medido ("Ida y vuelta ... ms").
{{- **HARDWARE DE VÍDEO:** salida de imagen por un dispositivo de vídeo de Blackmagic Design, con **DISPOSITIVO**, **CONTENIDO**, **FORMATO** y **DESFASE DE LA IMAGEN** ([sección 13.5](#k13-5)). Si falta el controlador, aquí solo aparece el aviso correspondiente.
}{}}- **Monitorización directa por hardware (silencia el monitor de software):** déjalo activado si te escuchas a través de la interfaz (valor por defecto). La escucha por software queda entonces muda, para que no te oigas por duplicado.
- **RETARDO DE GRABACIÓN:** desplaza las tomas nuevas unas muestras, por si la interfaz las graba desplazadas.
{{- **Monitorización de baja latencia - en pistas armadas / monitorizadas:** reduce el retardo de la escucha durante la grabación. En las pistas armadas y en las que se escuchan, se puentean los plug-ins en cuanto su retardo conjunto supera el valor **Límite** (0 a 30 ms, valor por defecto 5 ms). Estos plug-ins se marcan en naranja. Además, estas pistas quedan fuera de la compensación de latencia de los grupos y buses AUX, para que su entrada se oiga sin retardo adicional. La exportación no se ve afectada. Tras cada inicio, el conmutador está desactivado. La app recuerda el valor **Límite**.
- **Además:** superficie MCU, dispositivo de audio virtual, pantallas de la superficie de control en el navegador, OSC y cámara virtual ([capítulo 13](#k13) y 14).

}{- **Monitorización de baja latencia - en pistas armadas / monitorizadas:** reduce el retardo de la escucha durante la grabación. Las pistas armadas y las que se escuchan quedan entonces fuera de la compensación de latencia de los grupos y buses AUX. La exportación no se ve afectada. Tras cada inicio, el conmutador está desactivado.

}}### 15.3 Ajustes del proyecto (botón PROYECTO...)

Los cambios se aplican de inmediato.

- **AUDIO, frecuencia de muestreo:** la frecuencia de muestreo la determina el proyecto, no la interfaz. En un proyecto vacío la ajustas directamente. Si el proyecto ya contiene material, elige **Guardar copia con otra frecuencia de muestreo**. La app convierte entonces una copia; el original no cambia.
- **TIEMPO E IMAGEN:** velocidad de fotogramas (23,976 a 60 fps, también drop frame), código de tiempo inicial (selección rápida 00:00:00:00 o 10:00:00:00) y **Tomar del vídeo**. Si la velocidad de fotogramas del vídeo es distinta, se muestra en rojo.
- **SONORIDAD:** perfil de sonoridad y estilo de mezcla ([sección 7.1](#k7-1)).
- **EPISODIO:** datos para podcasts ([sección 12.5](#k12-5)).
- **AUTOMATIZACIÓN RADIOFÓNICA (CART):** ID de corte, categoría, clasificación, ID de cliente, últimas palabras, dirección web y periodo de emisión. Sin fecha, la pieza es válida de inmediato y no caduca. El título, el autor y el comentario vienen del episodio. Los datos solo se escriben en el archivo si la casilla **Datos cart** está activada en la exportación ([sección 12.8](#k12-8)).

### 15.4 Guardar, plantillas, recuperar

- {{Guardar con Cmd+S, guardar como con Cmd+Shift+S o mediante el botón **ARCHIVO**. Un proyecto es una carpeta con la extensión `.voyz`.}{Guardar y guardar como están en el menú **ARCHIVO**. Un proyecto tiene la extensión `.voyz` y está en la carpeta `Projects` de la app. En la app Archivos la encuentras en **En mi iPad** \> **voyzSESSION**. Los proyectos que pongas ahí aparecen en **ARCHIVO** \> **Abrir proyecto...**.}} Los proyectos de versiones hasta la 2.2.0 terminan en `.satkproj`; la app sigue abriéndolos y conserva su extensión al guardar. Esas versiones anteriores no pueden abrir `.voyz`. Las grabaciones se guardan directamente en la subcarpeta `audio` del proyecto guardado. Por eso, un proyecto nuevo debería guardarse antes de la primera grabación. El proyecto recuerda también la posición del cursor de reproducción; la próxima vez que lo abras estará en el mismo sitio.
- **Copias de seguridad del proyecto:** cada vez que guardas, la app deposita el archivo del proyecto guardado hasta entonces en la subcarpeta `Backups` del proyecto. Es solo el archivo del proyecto, sin audio. Cuántas copias se conservan lo ajustas en Ajustes \> **General...** (por defecto, 10). Al alcanzar ese número, se descarta la copia más antigua.
- **Volver a una versión anterior:** en el botón **ARCHIVO**, **Volver a la versión guardada** abre el proyecto tal como se guardó por última vez. Se pierden todos los cambios desde el último guardado, y esto no se puede deshacer. En **Volver a una copia de seguridad** aparecen las copias con fecha y hora, la más reciente primero. Se abre la copia elegida; el proyecto guardado no cambia hasta que guardes. Después, él mismo pasa a ser una copia de seguridad. Ambos comandos piden confirmación antes y solo están disponibles con un proyecto guardado.
- {{Cmd+S}{Guardar}} durante un **AUTO MIX** queda anotado y se ejecuta después.
- **Plantillas:** **ARCHIVO** \> **Guardar el actual como plantilla...** guarda las pistas, los ajustes,{{ los inserts,}{}} el perfil y el texto del prompter, pero no las grabaciones, el vídeo, los capítulos ni los marcadores. Los valores de los módulos de sonido ajustados a mano se incluyen, también los del EQ. Lo que AUTO MIX ha calculado a partir del audio queda fuera, igual que la velocidad de reproducción y el modo Shuffle. Los proyectos nuevos los creas después con **ARCHIVO** \> **Nuevo desde plantilla**. En la plantilla, las pistas de reproducción conservan su rol y su asignación a las pistas de audio del vídeo. En la siguiente importación de vídeo, la app rellena esas pistas ([sección 3.4](#k3-4)). La plantilla guarda también el destino de exportación.{{}{ Una plantilla propia la quitas con **ARCHIVO** \> **Eliminar plantilla**.}}
- **Copia de seguridad automática:** cuando hay cambios, la app guarda cada 30 segundos un estado de recuperación. Tras un cierre inesperado, lo ofrece en el siguiente inicio. **Restaurar** abre ese estado, **Descartar** {{lo mueve a la papelera. **Más tarde** o Esc lo deja}{lo elimina. **Más tarde** lo deja}} donde está, y la app vuelve a preguntar en el siguiente inicio. Si hay varios estados, una sola ventana los muestra todos con el nombre del proyecto y la hora; el más reciente está seleccionado.
- **Grabación interrumpida:** si un cierre inesperado interrumpió una grabación en curso, la próxima vez que abras el proyecto la app muestra "Se encontró una grabación interrumpida". **Restaurar** la crea como toma, **Descartar** {{mueve los archivos a la papelera. **Más tarde**, Esc o cerrar}{elimina los archivos. **Más tarde** o cerrar}} la ventana la dejan como está, y la app vuelve a preguntar la próxima vez que lo abras.
{{- **Salir:** si hay cambios sin guardar, la app pregunta si se deben guardar, descartar o cancelar. La misma pregunta aparece con Nuevo y Abrir.}{- **Salir de la app:** si cambias a otra app, voyzSESSION PRO guarda el estado automáticamente. Aunque iPadOS haya cerrado la app entretanto, en el siguiente inicio se abre el mismo proyecto, con los cambios sin guardar. La grabación y la reproducción continúan en segundo plano. Con Nuevo y Abrir, la app pregunta si los cambios sin guardar se deben guardar o descartar.}}
- **Sesiones:** {{el campo con el nombre del proyecto en la barra superior abre la lista de sus sesiones. Cada proyecto que abre se}{el símbolo de lista de la barra superior abre la lista de tus sesiones. Cada proyecto que abres se}} añade por sí solo, hasta 100 proyectos. Al hacer clic en otro proyecto, se guarda el abierto y se cambia{{; con Ctrl+Tab y Ctrl+Mayús+Tab se pasa a la sesión siguiente y a la anterior}{}}. Junto a cada proyecto se ve si está exportado, modificado desde la exportación o aún no exportado. **Añadir proyecto a las sesiones...** añade un proyecto; **Quitar de las sesiones** solo lo quita de la lista, los archivos se conservan.

{{}{### 15.9 Pasar al Mac

Un proyecto del iPad se puede seguir editando en voyzSESSION PRO en el Mac, con todas las pistas, los cortes y los ajustes. Para pasarlo no necesitas una suscripción en el iPad.

1.  Elige **ARCHIVO** \> **Pasar al Mac...**. La app guarda el proyecto y abre la ventana de compartir.
2.  Elige la vía, por ejemplo AirDrop o **Guardar en Archivos** (iCloud Drive, memoria USB).
3.  Abre el proyecto en voyzSESSION PRO en el Mac.

Si el proyecto contiene un vídeo, se envía como segundo archivo. En el Mac, deja el proyecto y el vídeo en la misma carpeta; así la app encuentra el vídeo. El proyecto del iPad se queda como está.

En el Mac debe estar instalada una versión actual de voyzSESSION PRO.

}}### 15.5 Ajustes > Comandos de teclado (Alt+K)

En Ajustes \> **Comandos de teclado...** asignas las teclas de la app a tu gusto. La ventana **Comandos de teclado** muestra los comandos ordenados por ámbitos, por ejemplo Transporte, Edición, Archivo y Vista. Junto a cada comando aparecen sus teclas.

- **Añadir una tecla:** haz clic en el signo más junto al comando y pulsa la tecla o combinación de teclas que quieras.
- **Cambiar o quitar una tecla:** haz clic en la tecla y elige **Cambiar esta tecla** o **Quitar esta tecla**.
- **Conflictos:** si la tecla ya está asignada a otro comando, la app pregunta si debe asignarse en su lugar al nuevo comando (**Reasignar**).
- **Valores de fábrica** devuelve, tras una confirmación, todas las teclas a la asignación por defecto ([anexo A](#anhang-a)).

La asignación se guarda de inmediato y vale para todos los proyectos. Una tecla que quitas a un comando deja de activar ese comando.

## Apéndice

### A Atajos de teclado

{{}{Las teclas funcionan con un teclado conectado. }}La tabla muestra los valores de fábrica. En Ajustes \> **Comandos de teclado...** (Alt+K) puedes cambiar las teclas ([sección 15.5](#k15-5)). Las teclas sin Cmd, Alt o Control no actúan mientras haya un campo de texto activo.

| Ámbito | Tecla | Función |
|---|---|---|
| Transporte | Barra espaciadora | Reproducción, parada |
| Transporte | Alt+Espacio | Preescuchar el corte ([sección 6.15](#k6-15)) |
| Transporte | R | Iniciar o terminar la grabación |
| Transporte | L | Activar o desactivar el loop |
| Transporte | Return, Fin, Inicio | Al principio, al final, a la posición 0 |
| Transporte | Coma, punto | 1 segundo atrás o adelante |
| Marcadores | Alt+M | Poner un marcador |
| Marcadores | Cmd+Shift+Return  | Poner un capítulo en el cursor de reproducción |
| Marcadores | 1 a 9, Shift+1 a 9 | Poner un marcador, saltar a un marcador |
| Marcadores | Alt+coma, Alt+punto | Marcador anterior o siguiente |
| Edición | Cmd+Z, Cmd+Shift+Z | Deshacer, rehacer |
| Edición | Cmd+E | Dividir |
| Edición | Cmd+G, Cmd+Shift+G | Agrupar regiones, desagrupar |
| Edición | Cmd+X | Cortar |
| Edición | Cmd+C, Cmd+V, Cmd+D | Copiar, pegar, duplicar |
| Edición | Cmd+A | Seleccionar todas las tomas |
| Edición | Supr o Retroceso | Eliminar la selección (rango de tiempo, tomas o pistas seleccionadas) |
| Edición | M | Silenciar la toma |
| Edición | S | AutoCut |
| Edición | Q, W | Recortar el inicio hasta el cursor de reproducción, Recortar el final desde el cursor de reproducción |
| Edición | Cmd+Alt+1 a 9 | Guardar la selección en la bandeja 1 a 9 ([sección 6.11](#k6-11)) |
| Edición | F | Fundido o fundido cruzado |
| Edición | I | Importar audio en el cursor de reproducción |
| Edición | Cmd+flecha arriba/abajo | Mover la toma a la pista vecina; con Shift, copiarla |
| Edición | Flecha izquierda/derecha | Desplazar la selección 1 fotograma; con Shift, 1 segundo |
| Vista | Cmd+=, Cmd+Menos | Zoom |
| Vista | 0, Z | Todo el proyecto, selección |
| Vista | Control+Alt+flecha arriba/abajo | Altura de pista |
| Vista | Cmd+1, Cmd+2, Cmd+3 | Vídeo, prompter, editor de guion activar/desactivar |
| Vista | Cmd+Alt+flecha arriba/abajo | Altura de la forma de onda |
| Mezcla | Cmd+M | AUTO MIX |
| Proyecto | Cmd+N, Cmd+O | Nuevo proyecto vacío, abrir proyecto |
| Proyecto | Cmd+S, Cmd+Shift+S | Guardar, guardar como |
| Ventana | Cmd+, | Ajustes \> General |
| Ventana | Alt+K | Ajustes \> Comandos de teclado |
{{| Ventana | Cmd+9 | Ventana de vídeo |
| Ventana | Cmd+Shift+B | Ventana de cabina |
}{}}| Ventana | Cmd+Shift+K | Capítulos |
| Prompter | Cmd+Más, Cmd+Menos, Cmd+0 | Tamaño de letra |
| Ayuda | Cmd+Shift+/ | Manual |

### B Glosario

| Término | Significado |
|---|---|
| AUTO MIX | Mezcla automática en el modo Assist |
| Bus AUX | Canal colector alimentado mediante envíos, por ejemplo para una reverb común |
| Bounce | Escribir la mezcla en un archivo tal como se oye |
| Clip gain | Volumen directamente en la toma, antes del channel strip |
| Fundido cruzado (crossfade) | Transición entre dos tomas |
| Ducking | Bajada automática de la música o el ambiente mientras se habla |
| Fader | Control deslizante del volumen |
| Grupo | Canal colector al que van las pistas a través de su salida, por ejemplo VOICE e IT |
{{| Insert | Ranura para un plug-in en el channel strip |
}{}}| IT (mezcla internacional) | Todos los componentes excepto el locutor: sonido directo, música, ambiente, efectos |
| Link | Unión de pistas cuyos faders, silencio, solo y armado para grabar reaccionan juntos |
| LRA | Rango de sonoridad, es decir, cuánto varía la sonoridad a lo largo del programa |
| LUFS, LU | Unidades de medida de la sonoridad percibida. -23 LUFS es la norma de televisión en Europa. |
| Sonido directo | Sonido original del vídeo, por ejemplo una entrevista |
| Polaridad | Orientación de la oscilación. Invertida, se anula con el original. |
| Pre-fader, post-fader | Toma de un envío antes o después del fader |
| Pre-roll, post-roll | Tiempo previo y posterior de una grabación |
| Punch | Grabación solo en un rango definido, para sustituir un pasaje |
| Reconform | Adaptación del proyecto a un montaje de imagen modificado |
| Rol | Tipo de contenido de una pista (voz, música, etc.); controla el automatismo |
| Armar | Preparar una pista para la grabación |
| Envío (send) | Derivación de una señal a un bus AUX, además de la salida |
| Sidechain | Señal ajena a la que reacciona {{un plug-in o una banda}{una banda}} de EQ |
| Stem | Componente individual de la mezcla como archivo aparte, por ejemplo solo la voz |
| Punto de sincronía | Punto marcado en una toma que es determinante al moverla y posicionarla |
| Toma, región | Fragmento de audio grabado o importado en una pista |
| True peak (dBTP) | Valor de pico máximo real de la señal |
| VCA | Fader sin audio propio que cambia a la vez el volumen de sus miembros |
| Grupo de regiones | Regiones que se seleccionan y editan juntas{{ (Cmd+G)}{}} |

### C Solución de problemas

| Problema | Solución |
|---|---|
| El control de nivel muestra "Sin señal" | {{Comprueba el micrófono en el control de nivel y en A/V... \> ENTRADA. Comprueba además si macOS permite el acceso al micrófono (Ajustes del Sistema \> Privacidad y seguridad \> Micrófono).}{Comprueba la conexión del micrófono y la entrada en la cabecera de pista. Comprueba además si iPadOS permite el acceso al micrófono (Ajustes \> Privacidad y seguridad \> Micrófono).}} |
| REC no inicia ninguna grabación | Debe haber una pista armada (R). Sin pista armada, la app muestra "Ninguna pista armada". Un proyecto nuevo debe guardarse primero. |
| La propia voz se oye por duplicado o con eco | La voz llega a la vez por la interfaz y por el software. En A/V..., activa Monitorización directa por hardware o desactiva el Direct Monitor en la interfaz. |
| AUTO MIX no se inicia | Desactiva el solo, termina la grabación en curso y pasa al modo Assist. Debe haber al menos una toma. |
| AUTO MIX se ilumina en azul | La mezcla guardada ya no corresponde al proyecto. Vuelve a ejecutar AUTO MIX. |
| Aviso de que la exportación saturaría (modo Manual) | Baja el fader del máster o activa "Normalizar" al exportar. |
{{| Falta un plug-in en la lista | En el menú de la ranura, elige Volver a escanear plug-ins... Los instrumentos no se ofrecen nunca. |
| Un plug-in hace que la app se cierre inesperadamente | El plug-in pasa a la lista de bloqueo en el siguiente inicio. Tras una actualización del plug-in, vuelve a escanear. |
}{}}| El prompter no sigue la voz | Permite el reconocimiento de voz {{en macOS}{(Ajustes \> Privacidad y seguridad \> Reconocimiento de voz)}} y activa el dictado. Con LANG ajusta el idioma del texto. |
| El editor de guion se queda vacío | Comprueba el rol de la pista: solo se transcriben las pistas de voz y de sonido directo. Un archivo importado suele tener "Sin rol"; en ese caso, elige **Sonido directo**. Después pulsa Transcribir si aparece el botón ([sección 5.2](#k5-2)). |
{{| La cámara virtual no aparece | La app debe estar en la carpeta Aplicaciones. Autoriza la extensión en Ajustes del Sistema, reinicia el Mac si es necesario y activa la cámara en A/V... |
| Falta voyzSESSION Send o Return | Instala el controlador en A/V... y reinicia la app. |
| El hardware de vídeo está en gris o no muestra imagen | El motivo se indica ahí: instala o actualiza Desktop Video (versión 16 o posterior), activa sus extensiones en Ajustes del Sistema y conecta el dispositivo con un cable Thunderbolt. Si otra aplicación está usando el dispositivo, detén allí la salida de vídeo ([sección 13.5](#k13-5)). |
}{| El modelo de voz no se puede cargar | Comprueba la conexión a Internet. En el iPad debe haber unos 720 MB libres. Después vuelve a tocar Transcribir. |
| La app no reconoce una suscripción | Abre Ajustes \> Suscripción... y toca Restaurar compras. En el iPad debe estar iniciada la sesión con la cuenta de Apple con la que se compró la suscripción. |
}}| La velocidad de fotogramas se muestra en rojo | El vídeo y el proyecto tienen velocidades de fotogramas distintas. En PROYECTO..., elige "Tomar del vídeo". |
| La exportación se cancela: destino no accesible | {{Conecta la unidad del servidor o elige otra carpeta en la ventana de exportación, en Destino.}{En la ventana de exportación, en Destino, vuelve a elegir la carpeta o selecciona "Preguntar en cada exportación".}} |
{{| Importación AAF: archivos multimedia no encontrados | Haz clic en **Elegir carpeta...** e indica la carpeta con los medios del montaje. La app busca también en las subcarpetas. |
}{}}| Una toma no se puede mover | Su posición está bloqueada (candado delante del nombre). Desactiva Bloquear posición con un clic derecho. |
| Insertar tiempo o Eliminar y desplazar no hace nada | Arrastra primero un rango de tiempo sobre las pistas. Si la app avisa de regiones bloqueadas, quita su bloqueo. |
| Pegar no lo pega todo | Bajo la pista de destino faltan pistas para el contenido de varias pistas. Crea pistas o pega más arriba. |
| Mover a la marca de tiempo original falta o está en gris | El archivo no tiene marca de tiempo BWF, o la marca de tiempo está antes del código de tiempo inicial del proyecto. Comprueba el código de tiempo inicial en PROYECTO... |
| Reconform: los tiempos no encajan con el código de tiempo inicial | Ajusta el código de tiempo inicial y la velocidad de fotogramas en PROYECTO... a la secuencia y vuelve a ejecutar Reconform. |
| Una pista ha desaparecido al abrir | Está oculta. Una línea azul bajo la pista anterior muestra el lugar. Clic derecho en una cabecera de pista, Mostrar todas las pistas. |
| Una pista queda en silencio tras eliminar un grupo | Su salida está en Sin salida. En el channel strip, elige un nuevo destino en SALIDA o deshaz la eliminación {{con Cmd+Z}{con Deshacer}}. |
| La app se ha cerrado inesperadamente | En el siguiente inicio, elige la recuperación. Cuando hay cambios, la app guarda una copia cada 30 segundos. |
{{| Soporte pide el registro | En el menú de la app voyzSESSION PRO, elige Mostrar el registro en el Finder. El Finder selecciona el archivo `voyzSESSION.log`. |
}{}}| Varias regiones se mueven juntas | Están agrupadas (eslabones delante del nombre). {{Cmd+Shift+G disuelve el grupo.}{Edición \> Desagrupar las separa.}} |
| Idioma de la interfaz incorrecto | Elige Ajustes \> General \> Idioma y reinicia la app. |

### D Marcas

Todos los nombres de productos y empresas mencionados en este manual son marcas o marcas registradas de sus respectivos propietarios. Solo se mencionan para indicar con qué funciona voyzSESSION PRO. Su mención no implica ninguna relación con estas empresas ni su respaldo.
