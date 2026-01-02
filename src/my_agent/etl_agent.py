"""
ETL Agent - Specialized sub-agent for data engineering and analytics

This module provides a specialized agent focused on:
- ETL pipeline generation (PySpark and SQL)
- Data engineering best practices
- Data analytics and transformations
- Schema design and optimization
"""

from claude_agent_sdk import tool


@tool("generate_spark_etl", "Generate PySpark ETL pipeline code", {
    "description": str,
    "source_type": str,
    "target_type": str,
    "transformations": str
})
async def generate_spark_etl(args):
    """
    Generate a complete PySpark ETL pipeline based on requirements

    Args:
        args: Dictionary containing:
            - description: Overall description of the ETL job
            - source_type: Source data type (csv, parquet, json, jdbc, etc.)
            - target_type: Target data type (csv, parquet, delta, jdbc, etc.)
            - transformations: Description of transformations needed

    Returns:
        Dictionary with generated PySpark code
    """
    description = args.get("description", "ETL Pipeline")
    source_type = args.get("source_type", "csv").lower()
    target_type = args.get("target_type", "parquet").lower()
    transformations = args.get("transformations", "")

    # Generate PySpark ETL template
    code = f'''"""
{description}

ETL Pipeline using PySpark
Source: {source_type}
Target: {target_type}
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ETLPipeline:
    """ETL Pipeline for {description}"""

    def __init__(self, app_name="{description.replace(" ", "_")}"):
        """Initialize Spark session"""
        self.spark = SparkSession.builder \\
            .appName(app_name) \\
            .config("spark.sql.adaptive.enabled", "true") \\
            .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \\
            .getOrCreate()

        logger.info(f"Spark session created: {{app_name}}")

    def extract(self, source_path):
        """
        Extract data from source

        Args:
            source_path: Path to source data

        Returns:
            DataFrame: Extracted data
        """
        logger.info(f"Extracting data from {{source_path}}")

'''

    # Add source-specific read logic
    if source_type == "csv":
        code += '''        df = self.spark.read \\
            .option("header", "true") \\
            .option("inferSchema", "true") \\
            .csv(source_path)
'''
    elif source_type == "parquet":
        code += '''        df = self.spark.read.parquet(source_path)
'''
    elif source_type == "json":
        code += '''        df = self.spark.read \\
            .option("multiLine", "true") \\
            .json(source_path)
'''
    elif source_type == "jdbc":
        code += '''        # Configure JDBC connection
        jdbc_url = "jdbc:postgresql://localhost:5432/database"
        jdbc_properties = {
            "user": "username",
            "password": "password",
            "driver": "org.postgresql.Driver"
        }

        df = self.spark.read \\
            .jdbc(url=jdbc_url, table=source_path, properties=jdbc_properties)
'''
    else:
        code += f'''        df = self.spark.read.format("{source_type}").load(source_path)
'''

    code += '''
        logger.info(f"Extracted {{df.count()}} records")
        return df

    def transform(self, df):
        """
        Apply transformations to the data

        Args:
            df: Input DataFrame

        Returns:
            DataFrame: Transformed data
        """
        logger.info("Starting transformations...")

'''

    # Add transformation suggestions based on description
    if transformations:
        code += f'''        # {transformations}

'''

    code += '''        # Data cleaning
        df = df.dropDuplicates()
        df = df.na.drop()  # or use .fillna() with appropriate values

        # Example transformations (customize as needed):
        # 1. Add timestamp
        df = df.withColumn("processed_timestamp", current_timestamp())

        # 2. Type conversions
        # df = df.withColumn("amount", col("amount").cast("double"))

        # 3. Derived columns
        # df = df.withColumn("year", year(col("date")))
        # df = df.withColumn("month", month(col("date")))

        # 4. Filtering
        # df = df.filter(col("status") == "active")

        # 5. Aggregations
        # df = df.groupBy("category").agg(
        #     sum("amount").alias("total_amount"),
        #     count("*").alias("record_count")
        # )

        # 6. Joins (if multiple sources)
        # df = df.join(other_df, on="key", how="left")

        # 7. Window functions
        # from pyspark.sql.window import Window
        # window_spec = Window.partitionBy("category").orderBy(desc("amount"))
        # df = df.withColumn("rank", row_number().over(window_spec))

        logger.info(f"Transformed data: {{df.count()}} records")
        return df

    def validate(self, df):
        """
        Validate data quality

        Args:
            df: DataFrame to validate

        Returns:
            bool: True if validation passes
        """
        logger.info("Validating data quality...")

        # Check for nulls in critical columns
        # critical_columns = ["id", "timestamp", "amount"]
        # for col_name in critical_columns:
        #     null_count = df.filter(col(col_name).isNull()).count()
        #     if null_count > 0:
        #         logger.error(f"Found {{null_count}} nulls in {{col_name}}")
        #         return False

        # Check record count
        if df.count() == 0:
            logger.error("No records to process")
            return False

        # Check schema
        logger.info(f"Schema: {{df.schema}}")

        # Add custom validation rules here

        logger.info("Validation passed")
        return True

    def load(self, df, target_path, mode="overwrite"):
        """
        Load data to target

        Args:
            df: DataFrame to load
            target_path: Path to target location
            mode: Write mode (overwrite, append, error, ignore)
        """
        logger.info(f"Loading data to {{target_path}}")

'''

    # Add target-specific write logic
    if target_type == "parquet":
        code += '''        df.write \\
            .mode(mode) \\
            .partitionBy("year", "month") \\
            .parquet(target_path)
'''
    elif target_type == "csv":
        code += '''        df.write \\
            .mode(mode) \\
            .option("header", "true") \\
            .csv(target_path)
'''
    elif target_type == "delta":
        code += '''        df.write \\
            .format("delta") \\
            .mode(mode) \\
            .save(target_path)
'''
    elif target_type == "jdbc":
        code += '''        # Configure JDBC connection
        jdbc_url = "jdbc:postgresql://localhost:5432/database"
        jdbc_properties = {
            "user": "username",
            "password": "password",
            "driver": "org.postgresql.Driver"
        }

        df.write \\
            .jdbc(url=jdbc_url, table=target_path, mode=mode, properties=jdbc_properties)
'''
    else:
        code += f'''        df.write.format("{target_type}").mode(mode).save(target_path)
'''

    code += '''
        logger.info(f"Successfully loaded {{df.count()}} records")

    def run(self, source_path, target_path):
        """
        Execute the complete ETL pipeline

        Args:
            source_path: Source data path
            target_path: Target data path
        """
        try:
            # Extract
            df = self.extract(source_path)

            # Transform
            df = self.transform(df)

            # Validate
            if not self.validate(df):
                raise ValueError("Data validation failed")

            # Load
            self.load(df, target_path)

            logger.info("ETL pipeline completed successfully")

        except Exception as e:
            logger.error(f"ETL pipeline failed: {{str(e)}}")
            raise

        finally:
            self.spark.stop()
            logger.info("Spark session stopped")


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description="{description}")
    parser.add_argument("--source", required=True, help="Source data path")
    parser.add_argument("--target", required=True, help="Target data path")

    args = parser.parse_args()

    # Run ETL pipeline
    pipeline = ETLPipeline()
    pipeline.run(args.source, args.target)


if __name__ == "__main__":
    main()
'''

    result = f"✓ Generated PySpark ETL Pipeline\n\n"
    result += f"Pipeline: {description}\n"
    result += f"Source: {source_type}\n"
    result += f"Target: {target_type}\n\n"
    result += "=" * 60 + "\n"
    result += "Generated Code:\n"
    result += "=" * 60 + "\n"
    result += code

    return {
        "content": [
            {"type": "text", "text": result}
        ]
    }


@tool("generate_sql_query", "Generate optimized SQL query for data analysis", {
    "description": str,
    "tables": str,
    "query_type": str
})
async def generate_sql_query(args):
    """
    Generate SQL queries for data extraction and analysis

    Args:
        args: Dictionary containing:
            - description: What the query should accomplish
            - tables: Tables involved (comma-separated or description)
            - query_type: Type (select, join, aggregate, window, cte, etc.)

    Returns:
        Dictionary with generated SQL code
    """
    description = args.get("description", "Data Query")
    tables = args.get("tables", "table_name")
    query_type = args.get("query_type", "select").lower()

    result = f"✓ Generated SQL Query\n\n"
    result += f"Purpose: {description}\n"
    result += f"Tables: {tables}\n"
    result += f"Type: {query_type}\n\n"
    result += "=" * 60 + "\n"
    result += "SQL Code:\n"
    result += "=" * 60 + "\n\n"

    if query_type == "select":
        result += f"""-- {description}
SELECT
    column1,
    column2,
    column3
FROM {tables}
WHERE
    condition1 = value1
    AND date_column >= CURRENT_DATE - INTERVAL '30 days'
ORDER BY column1 DESC
LIMIT 1000;
"""

    elif query_type == "join":
        result += f"""-- {description}
SELECT
    t1.id,
    t1.name,
    t2.value,
    t2.created_at
FROM table1 t1
INNER JOIN table2 t2
    ON t1.id = t2.table1_id
WHERE
    t1.status = 'active'
    AND t2.created_at >= CURRENT_DATE - INTERVAL '7 days'
ORDER BY t2.created_at DESC;
"""

    elif query_type == "aggregate":
        result += f"""-- {description}
SELECT
    category,
    COUNT(*) as record_count,
    SUM(amount) as total_amount,
    AVG(amount) as avg_amount,
    MIN(amount) as min_amount,
    MAX(amount) as max_amount,
    STDDEV(amount) as stddev_amount
FROM {tables}
WHERE
    date_column >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY category
HAVING COUNT(*) > 100
ORDER BY total_amount DESC;
"""

    elif query_type == "window":
        result += f"""-- {description} using window functions
SELECT
    id,
    category,
    amount,
    date_column,
    -- Ranking functions
    ROW_NUMBER() OVER (PARTITION BY category ORDER BY amount DESC) as row_num,
    RANK() OVER (PARTITION BY category ORDER BY amount DESC) as rank,
    DENSE_RANK() OVER (PARTITION BY category ORDER BY amount DESC) as dense_rank,

    -- Aggregate functions
    SUM(amount) OVER (PARTITION BY category) as category_total,
    AVG(amount) OVER (PARTITION BY category) as category_avg,

    -- Running totals
    SUM(amount) OVER (PARTITION BY category ORDER BY date_column
                      ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) as running_total,

    -- Moving averages
    AVG(amount) OVER (PARTITION BY category ORDER BY date_column
                      ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) as moving_avg_7day
FROM {tables}
WHERE date_column >= CURRENT_DATE - INTERVAL '90 days';
"""

    elif query_type == "cte":
        result += f"""-- {description} using Common Table Expressions (CTEs)
WITH
-- CTE 1: Filter and prepare base data
base_data AS (
    SELECT
        id,
        category,
        amount,
        date_column
    FROM {tables}
    WHERE
        date_column >= CURRENT_DATE - INTERVAL '30 days'
        AND status = 'active'
),

-- CTE 2: Calculate aggregates
category_stats AS (
    SELECT
        category,
        COUNT(*) as record_count,
        SUM(amount) as total_amount,
        AVG(amount) as avg_amount
    FROM base_data
    GROUP BY category
),

-- CTE 3: Rank categories
ranked_categories AS (
    SELECT
        *,
        ROW_NUMBER() OVER (ORDER BY total_amount DESC) as rank
    FROM category_stats
)

-- Final query
SELECT
    category,
    record_count,
    total_amount,
    avg_amount,
    rank
FROM ranked_categories
WHERE rank <= 10
ORDER BY rank;
"""

    elif query_type == "insert":
        result += f"""-- {description}
INSERT INTO {tables} (
    column1,
    column2,
    column3,
    created_at
)
SELECT
    source_column1,
    source_column2,
    source_column3,
    CURRENT_TIMESTAMP
FROM source_table
WHERE condition = value;
"""

    elif query_type == "upsert":
        result += f"""-- {description} (PostgreSQL UPSERT)
INSERT INTO {tables} (
    id,
    column1,
    column2,
    updated_at
)
SELECT
    id,
    column1,
    column2,
    CURRENT_TIMESTAMP
FROM source_table
ON CONFLICT (id)
DO UPDATE SET
    column1 = EXCLUDED.column1,
    column2 = EXCLUDED.column2,
    updated_at = EXCLUDED.updated_at;
"""

    else:
        result += f"""-- {description}
-- Custom query template
SELECT
    *
FROM {tables}
WHERE condition = value;
"""

    result += "\n\n-- Performance tips:\n"
    result += "-- 1. Add indexes on columns used in WHERE, JOIN, and ORDER BY\n"
    result += "-- 2. Avoid SELECT * - specify only needed columns\n"
    result += "-- 3. Use EXPLAIN ANALYZE to check query performance\n"
    result += "-- 4. Consider partitioning for large tables\n"
    result += "-- 5. Use appropriate data types to minimize storage\n"

    return {
        "content": [
            {"type": "text", "text": result}
        ]
    }


@tool("analyze_data_schema", "Analyze and suggest optimal data schema design", {
    "description": str,
    "data_description": str,
    "scale": str
})
async def analyze_data_schema(args):
    """
    Analyze data requirements and suggest optimal schema design

    Args:
        args: Dictionary containing:
            - description: Purpose of the data schema
            - data_description: Description of data to be stored
            - scale: Expected data scale (small, medium, large, massive)

    Returns:
        Dictionary with schema recommendations
    """
    description = args.get("description", "Data Schema")
    data_desc = args.get("data_description", "")
    scale = args.get("scale", "medium").lower()

    result = f"✓ Data Schema Analysis\n\n"
    result += f"Purpose: {description}\n"
    result += f"Data: {data_desc}\n"
    result += f"Scale: {scale}\n\n"
    result += "=" * 60 + "\n"
    result += "Schema Recommendations:\n"
    result += "=" * 60 + "\n\n"

    result += "## 1. Recommended Table Structure\n\n"
    result += "```sql\n"
    result += f"-- Main table for {description}\n"
    result += "CREATE TABLE main_table (\n"
    result += "    id BIGSERIAL PRIMARY KEY,\n"
    result += "    -- Business keys\n"
    result += "    business_key VARCHAR(255) NOT NULL UNIQUE,\n"
    result += "    \n"
    result += "    -- Data columns (customize based on requirements)\n"
    result += "    name VARCHAR(255) NOT NULL,\n"
    result += "    category VARCHAR(100),\n"
    result += "    status VARCHAR(50) DEFAULT 'active',\n"
    result += "    amount DECIMAL(18, 2),\n"
    result += "    \n"
    result += "    -- Metadata\n"
    result += "    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n"
    result += "    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n"
    result += "    created_by VARCHAR(100),\n"
    result += "    updated_by VARCHAR(100),\n"
    result += "    \n"
    result += "    -- Soft delete support\n"
    result += "    is_deleted BOOLEAN DEFAULT FALSE,\n"
    result += "    deleted_at TIMESTAMP\n"
    result += ");\n\n"

    # Add indexes based on scale
    result += "-- Indexes for optimal query performance\n"
    result += "CREATE INDEX idx_main_table_business_key ON main_table(business_key);\n"
    result += "CREATE INDEX idx_main_table_category ON main_table(category);\n"
    result += "CREATE INDEX idx_main_table_status ON main_table(status) WHERE is_deleted = FALSE;\n"
    result += "CREATE INDEX idx_main_table_created_at ON main_table(created_at);\n\n"

    if scale in ["large", "massive"]:
        result += "-- Partitioning for large-scale data\n"
        result += "-- Partition by date range (monthly)\n"
        result += "CREATE TABLE main_table_partitioned (\n"
        result += "    LIKE main_table INCLUDING ALL\n"
        result += ") PARTITION BY RANGE (created_at);\n\n"
        result += "-- Create partitions\n"
        result += "CREATE TABLE main_table_2024_01 PARTITION OF main_table_partitioned\n"
        result += "    FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');\n\n"

    result += "```\n\n"

    result += "## 2. Best Practices\n\n"
    result += "### Normalization\n"
    result += "- ✓ Use surrogate keys (id) for primary keys\n"
    result += "- ✓ Store natural/business keys separately\n"
    result += "- ✓ Normalize repeating data into separate tables\n"
    result += "- ✓ Use foreign keys to maintain referential integrity\n\n"

    result += "### Indexing Strategy\n"
    if scale == "small":
        result += "- Create indexes on frequently queried columns\n"
        result += "- Avoid over-indexing (impacts write performance)\n"
    elif scale == "medium":
        result += "- Index all foreign keys\n"
        result += "- Create composite indexes for common query patterns\n"
        result += "- Use partial indexes for filtered queries\n"
    else:  # large or massive
        result += "- Implement partitioning strategy (by date/region/category)\n"
        result += "- Use covering indexes for read-heavy queries\n"
        result += "- Consider columnstore indexes for analytics\n"
        result += "- Implement table partitioning\n"

    result += "\n### Data Types\n"
    result += "- Use appropriate precision (DECIMAL for money, not FLOAT)\n"
    result += "- VARCHAR with reasonable limits (not VARCHAR(MAX))\n"
    result += "- TIMESTAMP WITH TIME ZONE for dates\n"
    result += "- Consider JSONB for semi-structured data\n\n"

    result += "### Performance Optimization\n"
    if scale in ["large", "massive"]:
        result += "- Implement table partitioning by date/category\n"
        result += "- Use materialized views for complex aggregations\n"
        result += "- Consider read replicas for analytics workloads\n"
        result += "- Implement archival strategy for old data\n"
    else:
        result += "- Regular VACUUM and ANALYZE operations\n"
        result += "- Monitor and optimize slow queries\n"
        result += "- Use EXPLAIN ANALYZE for query planning\n"

    result += "\n## 3. PySpark Schema Definition\n\n"
    result += "```python\n"
    result += "from pyspark.sql.types import *\n\n"
    result += "schema = StructType([\n"
    result += "    StructField('id', LongType(), False),\n"
    result += "    StructField('business_key', StringType(), False),\n"
    result += "    StructField('name', StringType(), False),\n"
    result += "    StructField('category', StringType(), True),\n"
    result += "    StructField('status', StringType(), True),\n"
    result += "    StructField('amount', DecimalType(18, 2), True),\n"
    result += "    StructField('created_at', TimestampType(), False),\n"
    result += "    StructField('updated_at', TimestampType(), False),\n"
    result += "    StructField('is_deleted', BooleanType(), False)\n"
    result += "])\n"
    result += "```\n"

    return {
        "content": [
            {"type": "text", "text": result}
        ]
    }


# Export ETL tools
ETL_TOOLS = [
    generate_spark_etl,
    generate_sql_query,
    analyze_data_schema,
]
