from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.master("local[*]").appName("explore-inpc").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.csv(
    "data/raw/conjunto_de_datos_inpc_mensual.csv",
    header=True,
    inferSchema=True,
    encoding="UTF-8",
)

print("Filas:", df.count())
df.printSchema()
df.select(F.min("FECHA").alias("fecha_min"), F.max("FECHA").alias("fecha_max")).show()

for c in ["COBERTURA", "PERIODICIDAD", "UNIDAD_MEDIDA", "ESTATUS"]:
    df.groupBy(c).count().orderBy(F.desc("count")).show(10, truncate=False)

print("VALOR nulos:", df.filter(F.col("VALOR").isNull()).count())
print("Conceptos distintos:", df.select("CONCEPTO").distinct().count())
df.select("CONCEPTO").distinct().orderBy("CONCEPTO").show(12, truncate=110)

spark.stop()
