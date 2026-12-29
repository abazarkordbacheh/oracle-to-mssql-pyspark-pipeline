# ⚡ Oracle to MS SQL Server PySpark ETL Pipeline

A high-performance, memory-efficient data pipeline engineered to ingest, aggregate, and sync massive datasets (billions of records) from an enterprise Oracle database to a Microsoft SQL Server reporting database using **PySpark**.

## 📌 Overview
Processing large-scale enterprise tables via standard Python drivers often leads to Out-Of-Memory (OOM) bottlenecks. This project harnesses Apache Spark's distributed computation, pushdown query predicates, parallel JDBC partition streaming, and window aggregations on a standalone/clustered environment.

## 🛠️ Tech Stack & Prerequisites
- **Language:** Python 3.10+ / PySpark 3.5.x
- **Runtime:** OpenJDK 11
- **Source Database:** Oracle Database (via `ojdbc8.jar`)
- **Sink Database:** Microsoft SQL Server (via `mssql-jdbc.jar`)
- **Architecture Patterns:** Watermarking, Partition Chunking, Incremental Sync.

## 🚀 Key Features
- **Parallel Partition Ingestion:** Reads large Oracle partitions/synonyms concurrently using Spark JDBC partitioning bounds.
- **Pushdown Optimizations:** Pushes heavy filtering logic into the Oracle engine before ingestion.
- **Resource Management:** Optimized for single-node standalone execution with zero-copy and spill-to-disk handling.
- **Decoupled Architecture:** Clean separation of configuration, JDBC extractors, transformations, and loaders.
