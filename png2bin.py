# --- png2bin: convierte archivos PNG con diseño de MrTalida (https://x.com/MrTalida) a binario, y viceversa ---
# --- @mmoroca + Gemini ---
# --- 27 OCT 2025 ---

from PIL import Image
import os
import argparse
import math

# --- Constantes de Píxel ---
BLANCO = 255
NEGRO = 0
GRIS_RELLENO = 127 # Usado sólo para rellenar en la decodificación BIN -> PNG

# --- Lógica de Conversión ---

def procesar_archivo(ruta_origen, ruta_destino, endian, ascii_bits):
    """Maneja la conversión bidireccional basada en la extensión de los archivos."""
    ext_origen = os.path.splitext(ruta_origen)[1].lower()
    ext_destino = os.path.splitext(ruta_destino)[1].lower()

    if ext_origen == '.png' and ext_destino == '.bin':
        # Caso 1: PNG a BIN (Codificación ASCII)
        png_a_bin(ruta_origen, ruta_destino, endian, ascii_bits)
    elif ext_origen == '.bin' and ext_destino == '.png':
        # Caso 2: BIN a PNG (Decodificación a B/N)
        bin_a_png(ruta_origen, ruta_destino, endian, ascii_bits)
    else:
        print("❌ Error: Extensiones de archivo no soportadas. Debe ser .png -> .bin o .bin -> .png.")

# ----------------------------------------------------------------------
## PNG a BIN (Codificación a ASCII)
# ----------------------------------------------------------------------

def png_a_bin(ruta_png, ruta_bin, endian, ascii_bits):
    """
    Lee un PNG, IGNORA los píxeles no B/N, y convierte los píxeles B/N
    restantes a un archivo .BIN, rellenando con CEROS el último carácter.
    """
    print(f"🔄 Codificando PNG a BIN (Modo: {endian}-endian, ASCII de {ascii_bits} bits)...")

    try:
        img = Image.open(ruta_png).convert('L')
        ancho, alto = img.size

        bits_totales = ""

        # 1. Extraer los bits: IGNORANDO cualquier valor que no sea 0 o 255
        for y in range(alto):
            for x in range(ancho):
                pixel_valor = img.getpixel((x, y))

                if pixel_valor == NEGRO:
                    bits_totales += '0' # Negro = 0
                elif pixel_valor == BLANCO:
                    bits_totales += '1' # Blanco = 1
                # ELSE: IGNORAR cualquier otro valor (gris)

        # Si no se encontró ningún píxel B/N, abortar.
        if not bits_totales:
            print("❌ Error: La imagen no contiene píxeles negros (0) ni blancos (255) válidos para codificar.")
            return

        # 2. Agrupar bits en bloques de ascii_bits (7 u 8)
        bytes_o_caracteres_ascii = bytearray()

        for i in range(0, len(bits_totales), ascii_bits):
            bloque_bits = bits_totales[i:i + ascii_bits]

            # **SIMPLIFICACIÓN CLAVE**: Rellenar con '0' a la derecha si es el último bloque
            if len(bloque_bits) < ascii_bits:
                bloque_bits = bloque_bits.ljust(ascii_bits, '0')

            # Aplicar Endianness
            bloque_bits_ordenado = bloque_bits[::-1] if endian == 'little' else bloque_bits

            # Convertir binario a entero decimal (ASCII)
            byte_valor = int(bloque_bits_ordenado, 2)
            bytes_o_caracteres_ascii.append(byte_valor)

        # 3. Escribir el Archivo .BIN
        with open(ruta_bin, 'wb') as f:
            f.write(bytes_o_caracteres_ascii)

        print(f"✅ Codificación completada. {len(bytes_o_caracteres_ascii)} bloques ({ascii_bits} bits) escritos en {ruta_bin}.")

    except FileNotFoundError:
        print(f"❌ Error: El archivo PNG no se encontró en la ruta: {ruta_png}")
    except Exception as e:
        print(f"❌ Ocurrió un error al codificar: {e}")

# ----------------------------------------------------------------------
## BIN a PNG (Decodificación B/N)
# ----------------------------------------------------------------------
# NOTA: La lógica de decodificación permanece igual a la última versión, ya que
#       solo lee los datos reales del BIN y añade relleno GRIS (127) solo para
#       asegurar la imagen cuadrada, ignorando así el relleno en el BIN.

def bin_a_png(ruta_bin, ruta_png, endian, ascii_bits):
    """
    Lee un .BIN, extrae los bits, y los convierte en una imagen PNG **cuadrada**,
    rellenando con gris 127 solo para el formato cuadrado.
    """
    print(f"🔄 Decodificando BIN a PNG (Modo: {endian}-endian, ASCII de {ascii_bits} bits)...")

    try:
        # 1. Leer el archivo .BIN y extraer todos los bits (DATOS REALES)
        with open(ruta_bin, 'rb') as f:
            datos_binarios = f.read()

        bits_imagen = ""
        for byte_valor in datos_binarios:
            byte_bits = bin(byte_valor)[2:].zfill(ascii_bits)

            # Aplicar Endianness
            bits_restaurados = byte_bits[::-1] if endian == 'little' else byte_bits
            bits_imagen += bits_restaurados

        # El número de bits reales a dibujar
        num_bits_reales = len(bits_imagen)

        # 2. Determinar las dimensiones cuadradas y calcular el relleno
        lado = math.ceil(math.sqrt(num_bits_reales))
        num_bits_cuadrado = lado * lado

        bits_faltantes = num_bits_cuadrado - num_bits_reales

        if bits_faltantes > 0:
            print(f"⚠️ Aviso: Se añadirán {bits_faltantes} píxeles grises ({GRIS_RELLENO}) de relleno para formar una imagen cuadrada de {lado}x{lado}.")

        ancho = lado
        alto = lado

        img_nueva = Image.new('L', (ancho, alto))
        pixels = img_nueva.load()

        # 3. Mapear los bits a píxeles y aplicar relleno GRIS al final
        indice_bit = 0
        for y in range(alto):
            for x in range(ancho):
                if indice_bit < num_bits_reales:
                    # Datos de la fuente BIN (solo Blanco/Negro)
                    bit = bits_imagen[indice_bit]
                    pixels[x, y] = BLANCO if bit == '1' else NEGRO
                    indice_bit += 1
                else:
                    # El resto es relleno GRIS_RELLENO para la visualización cuadrada
                    pixels[x, y] = GRIS_RELLENO

        # 4. Guardar la imagen PNG
        img_nueva.save(ruta_png)

        print(f"✅ Decodificación completada. Imagen cuadrada de {ancho}x{alto} guardada en {ruta_png}.")

    except FileNotFoundError:
        print(f"❌ Error: El archivo BIN no se encontró en la ruta: {ruta_bin}")
    except Exception as e:
        print(f"❌ Ocurrió un error al decodificar: {e}")

# ----------------------------------------------------------------------
## Interfaz de Línea de Comandos
# ----------------------------------------------------------------------

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description="Herramienta bidireccional para convertir PNG <-> BIN (ASCII) con control de Endianness, ignorando píxeles grises en PNG y rellenando el último carácter con ceros."
    )
    parser.add_argument('origen', help="Ruta del archivo de origen (.png o .bin)")
    parser.add_argument('destino', help="Ruta del archivo de destino (.bin o .png)")
    parser.add_argument('-e', '--endian',
                        choices=['little', 'big'],
                        default='little',
                        help="Orden de bits (Endianness): 'little' (por defecto) o 'big'.")
    parser.add_argument('-b', '--ascii-bits',
                        choices=[7, 8],
                        type=int,
                        default=8,
                        help="Tamaño del bloque ASCII en bits: 7 (ASCII estándar) u 8 (ASCII extendido/Byte). Por defecto es 8.")

    args = parser.parse_args()

    procesar_archivo(args.origen, args.destino, args.endian, args.ascii_bits)
