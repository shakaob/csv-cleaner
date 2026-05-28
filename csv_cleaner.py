import os
import csv
import unicodedata
import chardet
import pandas as pd
from tkinter import Tk, filedialog, messagebox
from datetime import datetime


# ==========================================
# FUNCIONES DE UTILIDAD
# ==========================================

def reparar_texto(valor):
    """Intenta reparar texto con encoding latin1 mal interpretado."""
    if isinstance(valor, str):
        try:
            return valor.encode('latin1').decode('utf-8')
        except (UnicodeDecodeError, UnicodeEncodeError):
            return valor
    return valor


def normalizar_columna(col):
    """
    Limpia el nombre de una columna:
    - Repara encoding
    - Elimina espacios y tildes
    - Convierte a lowercase con guiones bajos
    """
    col = reparar_texto(col)
    col = col.strip()
    col = ''.join(
        c for c in unicodedata.normalize('NFD', col)
        if unicodedata.category(c) != 'Mn'
    )
    col = col.lower().replace(' ', '_')
    return col


# ==========================================
# LECTURA DEL ARCHIVO
# ==========================================

def detectar_encoding(ruta_archivo):
    """Detecta el encoding del archivo. Fallback a latin1."""
    with open(ruta_archivo, 'rb') as f:
        resultado = chardet.detect(f.read(100000))
    encoding = resultado.get('encoding') or 'latin1'
    print(f'Encoding detectado: {encoding}')
    return encoding


def detectar_separador(ruta_archivo, encoding):
    """Detecta el separador del CSV. Fallback a coma."""
    try:
        with open(ruta_archivo, 'r', encoding=encoding) as f:
            muestra = f.read(5000)
        separador = csv.Sniffer().sniff(muestra).delimiter
    except Exception:
        separador = ','
    print(f'Separador detectado: {repr(separador)}')
    return separador


def leer_csv(ruta_archivo, encoding, separador):
    """Lee el CSV y retorna un DataFrame."""
    return pd.read_csv(
        ruta_archivo,
        encoding=encoding,
        sep=separador
    )


# ==========================================
# TRANSFORMACIONES
# ==========================================

def limpiar_dataframe(df):
    """Repara el texto solo en columnas de tipo string."""
    cols_string = df.select_dtypes(include='object').columns
    df[cols_string] = df[cols_string].apply(
        lambda col: col.map(reparar_texto)
    )
    return df


def normalizar_columnas(df):
    """Normaliza los nombres de todas las columnas."""
    df.columns = [normalizar_columna(col) for col in df.columns]
    return df


# ==========================================
# EXPORTACION
# ==========================================

def generar_ruta_salida(ruta_entrada):
    """
    Genera la ruta del archivo de salida en la misma
    carpeta que el archivo original.
    """
    carpeta = os.path.dirname(ruta_entrada)
    fecha = datetime.now().strftime('%Y%m%d_%H%M%S')
    nombre = f'{fecha}_archivo_corregido.csv'
    return os.path.join(carpeta, nombre)


def exportar_csv(df, ruta_salida, separador):
    """Exporta el DataFrame a CSV en UTF-8 con BOM."""
    df.to_csv(
        ruta_salida,
        index=False,
        encoding='utf-8-sig',
        sep=separador
    )


# ==========================================
# FLUJO PRINCIPAL
# ==========================================

def seleccionar_archivo():
    """Abre el diálogo para seleccionar el archivo CSV."""
    archivo = filedialog.askopenfilename(
        title='Selecciona un archivo CSV',
        filetypes=[('CSV files', '*.csv')]
    )
    return archivo


def procesar(ruta_archivo):
    """Ejecuta el pipeline completo sobre el archivo seleccionado."""
    encoding = detectar_encoding(ruta_archivo)
    separador = detectar_separador(ruta_archivo, encoding)

    df = leer_csv(ruta_archivo, encoding, separador)
    df = limpiar_dataframe(df)
    df = normalizar_columnas(df)

    ruta_salida = generar_ruta_salida(ruta_archivo)
    exportar_csv(df, ruta_salida, separador)

    messagebox.showinfo(
        'Proceso completado',
        (
            f'Archivo generado correctamente\n\n'
            f'Encoding: {encoding}\n'
            f'Separador: {repr(separador)}\n\n'
            f'Guardado en:\n{ruta_salida}'
        )
    )


def main():
    root = Tk()
    root.withdraw()

    archivo = seleccionar_archivo()

    if not archivo:
        messagebox.showwarning('Aviso', 'No seleccionaste ningún archivo.')
        return

    try:
        procesar(archivo)
    except Exception as e:
        messagebox.showerror(
            'Error',
            f'Ocurrió un error:\n\n{str(e)}'
        )


if __name__ == '__main__':
    main()
