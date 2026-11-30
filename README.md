# Pipeline de datos del INPC (México)

Pipeline de datos y dashboard interactivo sobre la inflación en México. Procesa el Índice Nacional de Precios al Consumidor (INPC) del INEGI con PySpark y lo presenta en una app de Streamlit.

![Dashboard del INPC](docs/dashboard.png)

## Qué hace

1. **Ingesta:** lee el CSV mensual del INPC publicado por el INEGI (formato largo, una fila por concepto y mes).
2. **Limpieza con PySpark:** separa la jerarquía del campo `CONCEPTO`, extrae año y mes y calcula la variación mensual y anual con funciones de ventana.
3. **Almacenamiento:** guarda el resultado en Parquet.
4. **Dashboard:** app de Streamlit con filtros por concepto, medida y periodo, e indicadores del último mes disponible.

## Datos

- Fuente: [INEGI, INPC base 2ª quincena de julio 2018](https://www.inegi.org.mx/programas/inpc/2018a/), conjunto de datos abiertos mensual.
- Cobertura nacional, de enero de 2003 a octubre de 2026: 7 conceptos × 286 meses = 2,002 filas. Desde agosto de 2024 el INEGI actualizó la canasta con índices encadenados y mantiene la misma base, por lo que la serie es continua (agosto 2024: 4.99 % anual, igual que lo publicado).
- Conceptos: INPC general, Subyacente, No subyacente, Mercancías, Servicios, Agropecuarios, Energéticos y tarifas autorizadas por el gobierno.
- El diccionario de datos del INEGI describe `VALOR` como variación porcentual anual, pero los datos traen el índice. El pipeline usa el índice y calcula las variaciones por su cuenta. La variación anual de julio 2024 sale en 5.57 %, coherente con la cifra publicada por el INEGI.

## Estructura

```text
inpc-pipeline/
├── data/
│   ├── raw/        CSV original del INEGI (no se sube al repo)
│   └── clean/      Parquet generado por el pipeline (no se sube al repo)
├── docs/           Diccionario de datos y captura del dashboard
├── src/
│   ├── smoke_test.py   Prueba de que Spark funciona
│   ├── explore.py      Exploración del dataset
│   ├── limpieza.py     Limpieza y cálculo de variaciones
│   └── app.py          Dashboard de Streamlit
├── env.ps1         Configura Java 17 y PySpark en PowerShell
└── requirements.txt
```

## Cómo ejecutarlo (Windows, PowerShell)

Requisitos: Python 3.11 y Java 17 (PySpark 3.5 no funciona bien con versiones más nuevas de Java).

```powershell
git clone https://github.com/ricardojacobo/inpc-pipeline.git
cd inpc-pipeline
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
mkdir data\raw, data\clean
```

1. Descarga el CSV mensual del INPC desde la página del INEGI (pestaña "Datos abiertos") y coloca el archivo `conjunto_de_datos_inpc_mensual.csv` en `data\raw` con el nombre `inpc_vigente.csv`.
2. Ajusta la ruta de Java 17 en `env.ps1` y cárgalo:

```powershell
. .\env.ps1
```

3. Ejecuta la limpieza y abre el dashboard:

```powershell
python src\limpieza.py
streamlit run src\app.py
```

## Stack

Python · PySpark 3.5 · pandas · Parquet · Streamlit · Altair

## Pendientes

- Automatizar la descarga del CSV.
- Resumen en lenguaje natural del último dato generado con IA.

