# NoSQL Database Comparison — DynamoDB, MongoDB Atlas & Amazon Keyspaces

A hands-on comparison of three NoSQL database systems using a **Music Store** dataset.  
Each system is evaluated across architecture, data modeling, query language, and supported data types.  
Implemented as part of ENTS649B (Cloud Computing) at the University of Maryland.

---

## Project Overview

This project implements the same Music Store database in three NoSQL systems:

| Database | Service Used | Interface |
|---|---|---|
| **DynamoDB** | AWS DynamoDB (EC2 + boto3) | Python scripts |
| **MongoDB** | MongoDB Atlas (free tier) | pymongo + Atlas UI |
| **Cassandra** | Amazon Keyspaces | CQL editor (AWS Console) |

The dataset contains **10 songs** with fields: `SongID`, `Title`, `Artist`, `Genre`, `ReleaseDate`, `Price`.

---

## Repository Structure

```
nosql-music-store/
├── songs.csv                        # Shared dataset (10 songs)
├── requirements.txt                 # Python dependencies
│
├── dynamodb/
│   ├── dynamodb_api.py              # CRUD functions (add/get/update/delete/query)
│   ├── dynamodb_songs.py            # Bulk load songs.csv into DynamoDB
│   └── test_crud.py                 # End-to-end CRUD test script
│
├── mongodb/
│   ├── mongodb_songs.py             # Insert songs + CRUD demo (pymongo)
│   └── mongodb_test_crud.py         # CRUD test script
│
├── cassandra/
│   ├── cassandra_setup.sql          # CREATE KEYSPACE + CREATE TABLE (CQL)
│   └── cassandra_queries.sql        # INSERT, SELECT, UPDATE, DELETE (CQL)
│
└── screenshots/
    ├── dynamodb/                    # DynamoDB AWS Console + EC2 terminal screenshots
    ├── mongodb/                     # MongoDB Atlas UI + EC2 terminal screenshots
    └── cassandra/                   # Amazon Keyspaces CQL editor screenshots
```

---

## Setup & Usage

### Prerequisites
```bash
pip install -r requirements.txt
```

### DynamoDB

1. Launch an EC2 instance and attach an IAM role with **AmazonDynamoDBFullAccess**.
2. SSH into the EC2 instance and upload files:
   ```bash
   scp -i key.pem dynamodb_api.py dynamodb_songs.py test_crud.py songs.csv ec2-user@<ip>:~
   ```
3. Create the `Songs` table in the AWS Console (Partition key: `SongID`, type: String, billing: On-demand).
4. Load data and run tests:
   ```bash
   python3 dynamodb_songs.py
   python3 test_crud.py | tee crud_test_output.txt
   ```

### MongoDB

1. Create a free cluster on [MongoDB Atlas](https://www.mongodb.com/atlas).
2. Set your connection URI as an environment variable:
   ```bash
   export MONGO_URI="mongodb+srv://<user>:<pass>@cluster0.xxxxx.mongodb.net/?appName=Cluster0"
   ```
3. Run:
   ```bash
   python3 mongodb_songs.py
   python3 mongodb_test_crud.py
   ```

### Cassandra (Amazon Keyspaces)

1. Open the [Amazon Keyspaces Console](https://console.aws.amazon.com/keyspaces/).
2. Open the **CQL editor** and run `cassandra/cassandra_setup.sql` to create the keyspace and table.
3. Run `cassandra/cassandra_queries.sql` to insert data and test all operations.

---

## Comparison Summary

| Criteria | DynamoDB | MongoDB | Cassandra |
|---|---|---|---|
| **Architecture** | Fully managed, auto-scales, regional replication | Flexible document store, replica sets | Built for high write throughput, multi-node rings |
| **Data Model** | Key-value / document; requires partition key | Schema-free JSON documents | Wide-column; table design driven by query patterns |
| **Query Language** | AWS API + PartiQL / FilterExpression | MQL (JSON-style filters) | CQL (SQL-like syntax) |
| **Data Types** | String, Number, Binary, Boolean, List, Map, Set | All JSON types + ObjectId, Date, Binary | text, int, bigint, double, boolean, uuid, list, map, set |
| **Ease of Use** | Moderate | Easiest | Hardest |
| **Best For** | Fast key lookups, serverless, AWS-native apps | Flexible schemas, rapid development | Large-scale distributed write-heavy workloads |

### Recommendation for Music Store

- **MongoDB Atlas** — best fit for this use case due to schema flexibility and ease of querying by any field.
- **DynamoDB** — best for serverless, AWS-native, or high-throughput key-value lookup applications.
- **Cassandra / Keyspaces** — best for large-scale distributed systems with heavy write workloads; overkill at this dataset size.

---

## Screenshots

See the `screenshots/` folder for proof of:
- Table creation and data population in each system
- CRUD operations (add, read, update, delete)
- EC2 terminal output for Python scripts
- AWS Console / Atlas UI verification

---

## Author

**Vrushank** — University of Maryland, ENTS649B Cloud Computing
