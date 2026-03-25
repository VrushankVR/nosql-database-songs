-- cassandra_queries.sql
-- CQL operations for the Music Store — Amazon Keyspaces
-- All queries ran in the CQL editor in the AWS Console

USE music;

-- INSERT 10 songs
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S001', 'Shape of You', 'Ed Sheeran', 'Pop', '2017-01-06', 1.29);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S002', 'Blinding Lights', 'The Weeknd', 'Pop', '2019-11-29', 1.29);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S003', 'Bad Guy', 'Billie Eilish', 'Alternative', '2019-03-29', 1.29);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S004', 'Bohemian Rhapsody', 'Queen', 'Rock', '1975-10-31', 1.99);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S005', 'Imagine', 'John Lennon', 'Rock', '1971-10-11', 1.49);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S006', 'One More Time', 'Daft Punk', 'Electronic', '2000-11-30', 1.29);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S007', 'Hotel California', 'Eagles', 'Rock', '1976-12-08', 1.79);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S008', 'Smells Like Teen Spirit', 'Nirvana', 'Grunge', '1991-09-10', 1.29);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S009', 'Hey Jude', 'The Beatles', 'Rock', '1968-08-26', 1.49);
INSERT INTO music.songs (songid, title, artist, genre, releasedate, price) VALUES ('S010', 'Thriller', 'Michael Jackson', 'Pop', '1982-11-30', 1.99);

-- SELECT all records
SELECT * FROM music.songs;

-- SELECT one song by partition key (SongID)
SELECT * FROM music.songs WHERE songid = 'S004';

-- SELECT by non-key column (requires ALLOW FILTERING)
SELECT * FROM music.songs WHERE artist = 'Queen' ALLOW FILTERING;

-- SELECT another song by ID
SELECT * FROM music.songs WHERE songid = 'S006';

-- UPDATE a record (change price of S006)
UPDATE music.songs SET price = 1.49 WHERE songid = 'S006';

-- DELETE one record
DELETE FROM music.songs WHERE songid = 'S010';

-- Verify final table contents (should show 9 records)
SELECT * FROM music.songs;
