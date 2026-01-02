# ETL & Data Engineering Examples

This document demonstrates the ETL and data engineering capabilities of the Python Agent.

## 🚀 Overview

The agent includes a specialized ETL sub-agent with expertise in:
- **PySpark ETL pipelines**: Complete end-to-end data processing
- **SQL query generation**: Optimized queries for various patterns
- **Schema design**: Database architecture and optimization
- **Data engineering best practices**: Performance, scalability, maintainability

## ⚡ PySpark ETL Pipeline Generation

### Example 1: CSV to Parquet ETL

```
You: "Generate a PySpark ETL pipeline that reads customer data from CSV files, cleans it by removing duplicates and nulls, adds a timestamp, and writes to Parquet format partitioned by year and month"

Claude: [Uses generate_spark_etl tool]

Generated PySpark pipeline with:
- CSV reader with schema inference
- Data cleaning (deduplication, null handling)
- Timestamp column addition
- Parquet writer with partitioning
- Logging and error handling
- Validation checks
```

### Example 2: Database to Delta Lake ETL

```
You: "Create a Spark ETL job that extracts data from PostgreSQL, transforms it by joining with reference data and aggregating by region, then loads to Delta Lake format"

Claude: [Uses generate_spark_etl with JDBC source and Delta target]

Generated code includes:
- JDBC connection configuration
- Extract from PostgreSQL tables
- Transform with joins and aggregations
- Delta Lake writer with ACID properties
- Production-ready structure
```

### Example 3: JSON Streaming ETL

```
You: "Build a PySpark pipeline for processing streaming JSON data from Kafka, applying real-time transformations, and writing to both Parquet (batch) and another Kafka topic (streaming)"

Claude: [Uses generate_spark_etl with streaming considerations]

Pipeline features:
- Streaming JSON reader
- Real-time data transformations
- Dual output (batch + streaming)
- Checkpoint management
- Structured streaming best practices
```

## 📊 SQL Query Generation

### Example 1: Complex JOIN Query

```
You: "Write a SQL query that joins customers, orders, and products tables to find the top 10 customers by total purchase amount in the last 30 days"

Claude: [Uses generate_sql_query with type="join"]

Generated SQL:
```sql
-- Top 10 customers by purchase amount (last 30 days)
SELECT
    c.customer_id,
    c.customer_name,
    c.email,
    COUNT(DISTINCT o.order_id) as order_count,
    SUM(o.order_amount) as total_amount,
    AVG(o.order_amount) as avg_order_amount
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
WHERE
    o.order_date >= CURRENT_DATE - INTERVAL '30 days'
    AND o.status = 'completed'
GROUP BY c.customer_id, c.customer_name, c.email
ORDER BY total_amount DESC
LIMIT 10;
```
```

### Example 2: Window Functions for Analytics

```
You: "Create a SQL query using window functions to calculate running totals and moving averages of daily sales by product category"

Claude: [Uses generate_sql_query with type="window"]

Generated analytical SQL with:
- ROW_NUMBER, RANK, DENSE_RANK
- Running totals (cumulative sums)
- Moving averages (7-day, 30-day)
- Partition by category
- Performance-optimized window specs
```

### Example 3: Common Table Expressions (CTEs)

```
You: "Write a SQL query using CTEs to find customers who made purchases in all product categories and rank them by total spending"

Claude: [Uses generate_sql_query with type="cte"]

Multi-stage CTE query:
1. Base data filtering
2. Category coverage calculation
3. Spending aggregation
4. Ranking and final selection
```

### Example 4: UPSERT (Merge) Operation

```
You: "Generate a SQL UPSERT statement to sync customer data from a staging table to the main table, updating existing records and inserting new ones"

Claude: [Uses generate_sql_query with type="upsert"]

PostgreSQL UPSERT with:
- INSERT...ON CONFLICT
- Conditional UPDATE logic
- Timestamp tracking
- Conflict resolution
```

## 🗄️ Database Schema Design

### Example 1: E-commerce Platform Schema

```
You: "Design a database schema for an e-commerce platform with customers, products, orders, and inventory. Expected scale is 10 million orders per month"

Claude: [Uses analyze_data_schema with scale="massive"]

Recommendations include:
- Normalized table structure
- Surrogate and natural keys
- Appropriate data types
- Partitioning strategy (by date)
- Index recommendations
- Foreign key constraints
- Soft delete support
- Audit columns (created_at, updated_at)
```

### Example 2: Analytics Datawarehouse

```
You: "Create a star schema for a sales analytics datawarehouse with fact and dimension tables"

Claude: [Uses analyze_data_schema]

Generated schema with:
- Fact table (sales_fact)
- Dimension tables (date, product, customer, store)
- Slowly Changing Dimension (SCD) handling
- Columnar storage recommendations
- Materialized views for aggregations
- ETL staging tables
```

### Example 3: Time-Series Data Schema

```
You: "Design a schema for storing IoT sensor data from 100,000 devices sending data every 10 seconds"

Claude: [Uses analyze_data_schema with scale="massive"]

Optimized for time-series:
- TimescaleDB hypertable recommendations
- Partitioning by time + device
- Compression policies
- Retention policies
- Continuous aggregates
- Index on (device_id, timestamp)
```

## 🔄 Complete ETL Workflow Examples

### Example 1: Data Warehouse ETL

```
You: "I need to build a complete ETL pipeline for our data warehouse. Source is transactional PostgreSQL database, transform includes data quality checks and business logic, and target is Snowflake. Generate the code."

Claude: [Combines multiple tools]

1. [Uses analyze_data_schema] - Designs optimal warehouse schema
2. [Uses generate_sql_query] - Creates extraction queries
3. [Uses generate_spark_etl] - Builds complete PySpark pipeline

Deliverables:
- Source extraction queries
- PySpark transformation logic
- Data quality validation rules
- Snowflake loading strategy
- Error handling and logging
- Scheduling recommendations
```

### Example 2: Real-Time Analytics Pipeline

```
You: "Create an ETL system for real-time clickstream analytics. Data comes from Kafka, needs enrichment and aggregation, and goes to both Elasticsearch (real-time) and S3 (archive)"

Claude: [Uses generate_spark_etl]

Structured Streaming pipeline:
- Kafka source configuration
- Schema definition
- Enrichment logic (lookup tables)
- Windowed aggregations
- Dual sink (Elasticsearch + S3)
- Watermark handling
- Checkpointing strategy
```

### Example 3: Data Lake Migration

```
You: "Generate an ETL pipeline to migrate our on-prem data warehouse (5TB) to a cloud data lake on S3, converting everything to Parquet with optimal partitioning"

Claude: [Uses generate_spark_etl + analyze_data_schema]

Migration strategy:
- Incremental extraction approach
- Schema evolution handling
- Parquet optimization (compression, encoding)
- Partitioning strategy (by date + category)
- Data validation checks
- Rollback procedures
```

## 📈 Advanced Use Cases

### Data Quality Framework

```
You: "Create a PySpark data quality framework that validates schema, checks for nulls, validates data ranges, and generates quality reports"

Claude: [Uses generate_spark_etl with validation focus]

Framework includes:
- Schema validation
- Null checks
- Range validations
- Duplicate detection
- Outlier identification
- Quality metrics calculation
- HTML report generation
```

### Slowly Changing Dimensions (SCD)

```
You: "Generate SQL and Spark code to implement SCD Type 2 for customer dimension table"

Claude: [Uses generate_sql_query + generate_spark_etl]

Implementation:
- History tracking with effective dates
- Surrogate key generation
- Current flag management
- Merge logic for updates
- New record insertion
- Version numbering
```

### Data Lineage Tracking

```
You: "Build an ETL pipeline that tracks data lineage - where data came from, what transformations were applied, and where it went"

Claude: [Uses generate_spark_etl]

Lineage features:
- Source tracking metadata
- Transformation logging
- Destination recording
- Timestamp tracking
- Job execution metadata
- Audit trail generation
```

## 💡 Best Practices

Ask the agent for best practices:

```
You: "What are the best practices for ETL error handling in PySpark?"

Claude: Provides comprehensive guidance on:
- Try-catch blocks
- Dead letter queues
- Partial failure handling
- Retry logic
- Alerting mechanisms
- Logging strategies
```

```
You: "How should I optimize Spark jobs for large datasets?"

Claude: Recommends:
- Partitioning strategies
- Broadcast joins
- Caching appropriate DataFrames
- Avoiding shuffles
- Column pruning
- Predicate pushdown
- Adaptive query execution
```

## 🎯 Integration Examples

### ETL + Documentation

```
You: "Generate a Spark ETL pipeline for customer data processing, then create a Word document explaining how it works with diagrams and code snippets"

Claude:
1. [Uses generate_spark_etl] - Creates the pipeline
2. [Uses create_docx] - Generates documentation with:
   - Architecture overview
   - Data flow diagrams (text-based)
   - Code explanations
   - Usage instructions
   - Troubleshooting guide
```

### ETL + Schema + SQL

```
You: "I'm building a sales analytics system. Design the schema, create the ETL pipeline, and generate queries for common reports"

Claude:
1. [Uses analyze_data_schema] - Designs star schema
2. [Uses generate_spark_etl] - Creates data loading pipeline
3. [Uses generate_sql_query] - Generates reporting queries
4. [Uses create_docx] - Documents the complete system
```

## 🔧 Installation Notes

The ETL tools work out-of-the-box for SQL and schema generation. For PySpark code generation:

```bash
# Optional: Install PySpark if you'll execute the generated code
pip install pyspark>=3.5.0

# Or install with ETL extras
pip install -e ".[etl]"
```

**Note**: PySpark is not required to *generate* ETL code, only to *execute* it.

## 📚 Learning Resources

Ask Claude for learning resources:

```
You: "Explain the difference between Spark DataFrame and RDD"
You: "What's the best way to handle skewed data in Spark?"
You: "Show me examples of different join types in SQL"
You: "How do I choose between Delta Lake and Parquet?"
```

The ETL sub-agent provides expert explanations on data engineering concepts!

---

## Example Session

```
You: I need help building a data pipeline

Claude: I'd be happy to help! I have specialized ETL and data engineering capabilities. Let me understand your requirements:

1. What's your data source? (CSV, database, streaming, etc.)
2. What transformations do you need?
3. Where should the data go?
4. What's the expected data volume?

You: Source is PostgreSQL with customer and order tables, about 50GB. I need to join them, aggregate daily sales by region, and load to a data warehouse for analytics.

Claude: Perfect! I'll create a comprehensive solution for you:

[Uses generate_spark_etl] - Generates PySpark ETL pipeline
[Uses generate_sql_query] - Creates extraction and aggregation SQL
[Uses analyze_data_schema] - Recommends warehouse schema
[Uses create_docx] - Creates implementation documentation

Here's your complete ETL solution...
```

---

The ETL capabilities make your agent a powerful data engineering assistant!
