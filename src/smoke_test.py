from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[*]").appName("smoke-test").getOrCreate()
df = spark.createDataFrame([(1, "a"), (2, "b"), (3, "c")], ["id", "letra"])
print("Filas:", df.count())
df.show()
print("Spark version:", spark.version)
spark.stop()
