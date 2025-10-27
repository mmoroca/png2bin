# 💾 png2bin

***

## 🇪🇸 Español

## Conversor PNG ↔ BIN (ASCII)

Herramienta bidireccional en Python para codificar imágenes PNG puramente en blanco y negro tal y como diseñó MrTalida (https://x.com/MrTalida) a archivos binarios (ASCII) y decodificar archivos binarios de vuelta a imágenes PNG cuadradas, con control de Endianness y tamaño de bloque ASCII (7 u 8 bits).

### 📌 Características

* **Bidireccionalidad:** Permite convertir de `.png` a `.bin` (codificación ASCII) y de `.bin` a `.png` (decodificación a B/N).
* **Agnóstico a Tonos de Gris:** Al codificar un PNG, **ignora** automáticamente cualquier píxel que no sea **Negro (0)** o **Blanco (255)**, procesando solo los datos binarios puros.
* **Relleno de Carácter:** Completa el último carácter de la codificación con **ceros ('0')** si no hay suficientes píxeles para completar un bloque de 7 u 8 bits.
* **Control de Endianness:** Soporte para `little-endian` (por defecto) y `big-endian` para definir el orden de los bits dentro de cada carácter.
* **Bloque ASCII Personalizable:** Permite usar 7 bits (ASCII estándar) u 8 bits (Byte/ASCII extendido) por carácter.
* **Formato Cuadrado de Salida:** La imagen PNG de salida siempre será **cuadrada**, rellenando los píxeles faltantes con **Gris (127)** para completar las dimensiones.

### 🚀 Uso

Asegúrate de tener Python 3 y la librería **Pillow** instalados:
1.  **Instalación:** `pip install Pillow`

El script se ejecuta desde la línea de comandos con el siguiente formato:
`python conversor.py <archivo_origen> <archivo_destino> [OPCIONES]`

#### Parámetros

| Parámetro | Descripción | Valores | Por Defecto |
| :--- | :--- | :--- | :--- |
| `<origen>` | Ruta del archivo de entrada (`.png` o `.bin`). | | |
| `<destino>` | Ruta del archivo de salida (`.bin` o `.png`). | | |
| `-e`, `--endian` | Define el orden de los bits. | `little` \| `big` | `little` |
| `-b`, `--ascii-bits` | Define el tamaño del bloque para cada carácter. | `7` \| `8` | `8` |

### Ejemplos de Funcionamiento

1.  **Codificar (PNG → BIN) con 7 bits y Big Endian**
    `python conversor.py mi_imagen.png salida.bin -e big -b 7`

2.  **Decodificar (BIN → PNG) con 8 bits y Little Endian (por defecto)**
    `python conversor.py datos.bin imagen_reconstruida.png`

***

## 🇬🇧 English

## PNG ↔ BIN (ASCII) Converter

Bi-directional Python tool to encode purely black and white PNG images as designed by MrTalida (https://x.com/MrTalida) to binary (ASCII) files and decode binary files back to square PNG images, with control of Endianness and ASCII block size (7 or 8 bits).

### 📌 Features

* **Bidirectionality:** Allows conversion from `.png` to `.bin` (ASCII encoding) and from `.bin` to `.png` (B/W decoding).
* **Gray-Tone Agnostic:** When encoding a PNG, it automatically **ignores** any pixel that isn't **Black (0)** or **White (255)**, processing only the pure binary data.
* **Character Padding:** Pads the last character in the encoding with **zeros ('0')** if there are not enough pixels to complete a 7 or 8-bit block.
* **Endianness Control:** Supports `little-endian` (default) and `big-endian` to define the order of bits within each character.
* **Customizable ASCII Block:** Allows using 7 bits (standard ASCII) or 8 bits (Byte/extended ASCII) per character.
* **Square Output Format:** The output PNG image will always be **square**, padding the missing pixels with **Gray (127)** to complete the dimensions.

### 🚀 Usage

Ensure you have Python 3 and the **Pillow** library installed:
1.  **Installation:** `pip install Pillow`

The script is executed from the command line using the following format:
`python converter.py <source_file> <destination_file> [OPTIONS]`

#### Parameters

| Parameter | Description | Values | Default |
| :--- | :--- | :--- | :--- |
| `<source>` | Path to the input file (`.png` or `.bin`). | | |
| `<destination>` | Path to the output file (`.bin` or `.png`). | | |
| `-e`, `--endian` | Defines the bit order (Endianness). | `little` \| `big` | `little` |
| `-b`, `--ascii-bits` | Defines the block size for each character. | `7` \| `8` | `8` |

### Usage Examples

1.  **Encode (PNG → BIN) with 7 bits and Big Endian**
    `python converter.py my_image.png output.bin -e big -b 7`

2.  **Decode (BIN → PNG) with 8 bits and Little Endian (default)**
    `python converter.py data.bin reconstructed_image.png`
