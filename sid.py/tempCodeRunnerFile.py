from pyspark.sql import SparkSession

# Create SparkSession
spark = ( 
    SparkSession.builder
         .appName('hello')
         .getOrCreate()
         )

# Create RDD
rdd = spark.sparkContext.parallelize([1,2,3,4])

# Transformation
result = rdd.map(lambda x: x * x)

# Action
print(result.collect())

# Stop Spark
spark.stop()