from databricks.connect import DatabricksSession

# spark = DatabricksSession.builder.getOrCreate() # this picks from databricks.yaml config file
# alternatively use .remote to specify cluster id directly
# initialize spark with remote cluster id

spark = DatabricksSession.builder.remote(cluster_id="1224-105254-ejqwxh23").getOrCreate()
spark.sql("select 1").show()
