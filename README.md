# CSV Cleaner 🧹

App de escritorio local para limpiar y normalizar archivos CSV con problemas de encoding, separadores inconsistentes o nombres de columnas sucios.

---

## ¿Qué hace?

- Detecta automáticamente el **encoding** del archivo (UTF-8, latin1, etc.)
- Detecta automáticamente el **separador** (`,` `;` `|` etc.)
- **Repara texto** con caracteres mal interpretados (latin1 → UTF-8)
- **Normaliza nombres de columnas**: sin tildes, en minúsculas, con guiones bajos
- Exporta el resultado como **UTF-8 con BOM** (compatible con Excel)
- Guarda el archivo corregido en la **misma carpeta** que el original

---

## Uso

### Opción A — Ejecutable (sin instalar Python)

1. Clona el repositorio y sigue los pasos de **Compilar el ejecutable** para generar el `.exe` en tu equipo
2. Ejecuta `csv_cleaner.exe` desde la carpeta `dist/csv_cleaner/`
3. Selecciona tu archivo CSV
4. El archivo corregido se genera automáticamente en la misma carpeta

### Opción B — Desde Python

```bash
pip install -r requirements.txt
python csv_cleaner.py
```

---

## Ejemplo

**Antes:**
| NombrÃ© | FechaÂ de Nacimiento | PaÃ­s |
|--------|---------------------|------|
| JosÃ© | 01/01/1990 | PerÃº |

**Después:**
| nombre | fecha_de_nacimiento | pais |
|--------|---------------------|------|
| José | 01/01/1990 | Perú |

---

## Privacidad y seguridad

- ✅ 100% local — no envía datos a ningún servidor
- ✅ No almacena historial ni logs
- ✅ No requiere conexión a internet
- ✅ El archivo procesado se guarda solo donde tú lo indicas

---

## Requisitos (solo para Opción B)

- Python 3.8+
- pandas
- chardet

```bash
pip install -r requirements.txt
```

---

## Compilar el ejecutable

```bash
pip install pyinstaller
pyinstaller --onedir --windowed --hidden-import chardet csv_cleaner.py
```

El ejecutable queda en `dist/csv_cleaner/csv_cleaner.exe`.

---

## Estructura del proyecto

```
csv-cleaner/
├── csv_cleaner.py       # Script principal
├── requirements.txt     # Dependencias
├── .gitignore
└── README.md
```

---

## Licencia

MIT — libre para usar, modificar y distribuir.
