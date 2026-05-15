from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, stddev_pop, avg
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, TimestampType

schema = StructType([
    StructField("entity_id", StringType(), False),
    StructField("event_ts", TimestampType(), False),
    StructField("value", DoubleType(), False),
])

spark = SparkSession.builder.appName("risk-feature-pipeline").getOrCreate()

raw = (
    spark.readStream.format("kafka")
    .option("kafka.bootstrap.servers", "kafka:9092")
    .option("subscribe", "validated.market.events")
    .option("startingOffsets", "latest")
    .load()
)

parsed = raw.select(from_json(col("value").cast("string"), schema).alias("r")).select("r.*")

features = (
    parsed.withWatermark("event_ts", "2 minutes")
    .groupBy("entity_id")
    .agg(
        avg("value").alias("rolling_mean"),
        stddev_pop("value").alias("rolling_std"),
    )
)

query = (
    features.selectExpr("to_json(struct(*)) AS value")
    .writeStream.format("kafka")
    .option("kafka.bootstrap.servers", "kafka:9092")
    .option("topic", "features.online.market")
    .option("checkpointLocation", "/tmp/checkpoints/risk-feature-pipeline")
    .start()
)

query.awaitTermination()
