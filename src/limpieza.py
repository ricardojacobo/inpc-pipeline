import pandas as pd
from pyspark.sql import SparkSession, Window, functions as F

spark = SparkSession.builder.master("local[*]").appName("limpieza-inpc").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.csv(
    "data/raw/inpc_vigente.csv",
    header=True,
    inferSchema=False,
    encoding="UTF-8",
)

df = df.withColumn("FECHA", F.to_date("FECHA", "dd/MM/yyyy")).withColumn("VALOR", F.col("VALOR").cast("double"))

jerarquia = F.split(F.regexp_replace("CONCEPTO", "^.*complementarios, ", ""), ", ")
nombre = F.element_at(jerarquia, -1)

limpio = df.select(
    F.col("FECHA").alias("fecha"),
    F.year("FECHA").alias("anio"),
    F.month("FECHA").alias("mes"),
    F.when(nombre == "Precios al Consumidor (INPC)", "INPC general").otherwise(nombre).alias("concepto"),
    F.size(jerarquia).alias("nivel"),
    F.col("VALOR").alias("indice"),
)

w = Window.partitionBy("concepto").orderBy("fecha")
limpio = (
    limpio
    .withColumn("var_mensual_pct", F.round((F.col("indice") / F.lag("indice", 1).over(w) - 1) * 100, 3))
    .withColumn("var_anual_pct", F.round((F.col("indice") / F.lag("indice", 12).over(w) - 1) * 100, 3))
    .orderBy("concepto", "fecha")
)

print("Filas:", limpio.count())
limpio.groupBy("concepto", "nivel").count().orderBy("nivel", "concepto").show(truncate=False)
limpio.filter(F.col("concepto") == "INPC general").orderBy(F.desc("fecha")).show(6)

pdf = pd.DataFrame([r.asDict() for r in limpio.collect()])
pdf.to_parquet("data/clean/inpc_limpio.parquet", index=False)
print("Parquet guardado:", pdf.shape)

spark.stop()

