# EcoBin IA

Clasificador de residuos con cámara y ESP32. La computadora reconoce el objeto frente a la cámara y le avisa al ESP32 por USB:

- **Reciclable:** enciende el LED verde.
- **No reciclable:** enciende el LED rojo.
- **Nada o duda:** apaga los dos.

```
Cámara de la PC -> página web (reconocimiento) -> USB -> ESP32 -> LEDs
```

## Materiales

- Placa ESP32 DevKit (`esp32dev`) y cable USB **de datos**
- 1 LED verde y 1 LED rojo
- 2 resistencias de 220 a 330 Ω
- Protoboard y cables
- Computadora con cámara

## Conexiones

| LED | Pin del ESP32 |
|---|---|
| Verde | GPIO 26 |
| Rojo | GPIO 25 |

En cada LED: **pin del ESP32 -> resistencia -> pata larga del LED**, y la **pata corta -> GND**.

## Instalación

Las instrucciones son para Windows y PowerShell.

### 1. Programas

- [Python](https://www.python.org/downloads/) (marca "Add Python to PATH" al instalar)
- [Git](https://git-scm.com/downloads)
- Google Chrome o Microsoft Edge (otros navegadores no permiten usar el puerto USB)

### 2. Driver USB del ESP32

Muchas placas usan el chip CP2102:

1. Descarga **CP210x Universal Windows Driver** desde [Silicon Labs](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers).
2. Descomprime el archivo.
3. Haz clic derecho en `silabser.inf` y elige **Instalar**.
4. Conecta la placa y busca su puerto en el Administrador de dispositivos, en **Puertos (COM y LPT)**. Por ejemplo, `COM5`.

Si tu placa usa el chip CH340, instala el driver de ese chip.

### 3. Descargar el proyecto

```powershell
git clone https://github.com/Shooukoo/EcoBin-IA.git
```

```powershell
cd EcoBin-IA
```

### 4. PlatformIO

[PlatformIO](https://docs.platformio.org/en/latest/core/installation/index.html) compila y carga el programa del ESP32.

```powershell
python -m pip install platformio
```

También puedes usar la extensión **PlatformIO IDE** de [VS Code](https://code.visualstudio.com/).

## Programar el ESP32

Cambia `COM5` por tu puerto:

```powershell
python -m platformio run -t upload --upload-port COM5
```

La primera vez descarga las herramientas del ESP32 (varios cientos de MB). No lo interrumpas; termina cuando dice `SUCCESS`.

### Probar los LEDs

```powershell
python -m platformio device monitor -p COM5
```

Escribe una letra en **mayúscula**. Sal con `Ctrl+C`.

| Letra | Efecto |
|---|---|
| `R` | LED verde (reciclable) |
| `N` | LED rojo (no reciclable) |
| `I` | Apaga los dos (incierto) |
| `X` | Apaga los dos (reinicio) |

La configuración de la placa está en [`platformio.ini`](platformio.ini) y el programa en [`src/main.cpp`](src/main.cpp). La comunicación es a 115200 baudios.

## Usar el reconocimiento

Cierra el monitor serie antes de seguir: solo un programa puede usar el puerto a la vez.

### 1. Descargar el dataset (una sola vez)

```powershell
python preparar_dataset.py
```

### 2. Encender el servidor local

```powershell
python -m http.server 8000 --bind 127.0.0.1 -d web
```

Deja esa ventana abierta. Se necesita internet, porque las páginas descargan TensorFlow.js y MobileNet.

### 3. Entrenar tu modelo

1. Abre <http://localhost:8000/entrenar.html> y permite el uso de la cámara.
2. Toma fotos en los tres botones. Cada clic toma 30; conviene hacer al menos 3 clics por botón con objetos distintos.
   - **Reciclable:** botellas, latas, cartón, papel.
   - **No reciclable:** cáscaras, servilletas usadas, envolturas.
   - **Nada:** el fondo vacío.
3. Pulsa **Entrenar y guardar** y deja la pestaña a la vista hasta que diga "Modelo guardado".

El modelo se guarda en tu navegador. Usa siempre el mismo navegador y la dirección `localhost:8000`. Las fotos no se guardan: para volver a entrenar hay que tomarlas otra vez.

### 4. Clasificar

1. Abre <http://localhost:8000>.
2. Pulsa **Conectar ESP32** y elige tu puerto.
3. Prueba los botones **Verde** y **Rojo**.
4. Pulsa **Iniciar cámara** y acerca un objeto.

Si no has entrenado, la página usa un modelo genérico, menos preciso.

## Solución de problemas

| Problema | Solución |
|---|---|
| No aparece ningún puerto COM | Instala el driver o cambia el cable por uno de datos |
| La carga se queda en `Connecting.....` | Mantén presionado el botón **BOOT** de la placa hasta que empiece |
| "No se pudo conectar" en la página | Cierra el monitor serie y otras pestañas que usen el puerto |
| `MissingPackageManifestError` | Una descarga quedó incompleta: borra esa carpeta en `%USERPROFILE%\.platformio\packages` y compila otra vez |
| Error al entrenar | Ejecuta antes `python preparar_dataset.py` |
| Reconoce mal los objetos | Entrena de nuevo con la misma luz y fondo que usarás |

## Créditos

- Dataset [TrashNet](https://github.com/garythung/trashnet), de Gary Thung y Mindy Yang ([descarga en Hugging Face](https://huggingface.co/datasets/garythung/trashnet), licencia MIT)
- [TensorFlow.js](https://www.tensorflow.org/js) y [MobileNet](https://github.com/tensorflow/tfjs-models/tree/master/mobilenet)
