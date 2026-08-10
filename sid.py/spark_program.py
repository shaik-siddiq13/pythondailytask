from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RDD Examples") \
    .master("local[*]") \
    .getOrCreate()

sc = spark.sparkContext

##################################################################
from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[*]").appName("RDD").getOrCreate()
sc = spark.sparkContext

data = [10, 20, 30, 40, 50]

rdd = sc.parallelize(data)

print(rdd.collect())

spark.stop()

##################################################################
from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[*]").appName("RDD").getOrCreate()
sc = spark.sparkContext

data = [1,2,3,4,5,6,7,8]

rdd = sc.parallelize(data, 4)

print("Data :", rdd.collect())
print("Partitions :", rdd.getNumPartitions())

spark.stop()

############################################################
from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[*]").appName("RDD").getOrCreate()
sc = spark.sparkContext

rdd = sc.textFile("students.txt")

print(rdd.collect())

spark.stop()

################################
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("RDD").getOrCreate()

rdd = spark.sparkContext.parallelize([1,2,3,4,5])

result = rdd.map(lambda x:x*10)

print(result.collect())

################################
# Square every number 
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("RDD Practice") \
    .master("local[*]") \
    .getOrCreate()

rdd = spark.sparkContext.parallelize([1,2,3,4])

print(rdd.collect())

spark.stop()


################################

rdd = spark.sparkContext.parallelize([1,2,3,4])

result = rdd.map(lambda x:x*x)

print(result.collect())

######################################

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


###################################

