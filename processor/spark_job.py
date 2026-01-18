
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StringType, IntegerType, DoubleType
import os

spark = SparkSession.builder.appName("LogProcessor").getOrCreate()
spark.sparkContext.setLogLevel("WARN")

broker = os.getenv('KAFKA_BROKER', 'kafka:29092')

schema = StructType().add("id", IntegerType()).add("latency_ms", DoubleType()).add("status", StringType()).add("timestamp", DoubleType())

print("Starting Stream...")
df = spark.readStream.format("kafka").option("kafka.bootstrap.servers", broker).option("subscribe", "logs-topic").load()

parsed = df.select(from_json(col("value").cast("string"), schema).alias("data")).select("data.*")

# Filter only ERROR logs
query = parsed.filter(col("status") == "ERROR").writeStream.outputMode("append").format("console").start()

query.awaitTermination()
