-- cassandra_setup.sql
-- Amazon Keyspaces (Apache Cassandra) setup
-- Run these statements in the CQL editor in the AWS Console

-- Step 1: Create the keyspace
CREATE KEYSPACE IF NOT EXISTS music
    WITH REPLICATION = {'class': 'SingleRegionStrategy'};

-- Step 2: Switch to the keyspace
USE music;

-- Step 3: Create the songs table
-- Primary key is songid (partition key)
-- all other columns are text except price (double)
CREATE TABLE music.songs (
    songid text,
    title text,
    artist text,
    genre text,
    releasedate text,
    price double,
    PRIMARY KEY (songid)
);
