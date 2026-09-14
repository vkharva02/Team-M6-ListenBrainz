# Technical Investigation

## 1. Download Result

Following Section 4 of `data_overview_listenbrainz.md`, the ListenBrainz data was downloaded and unpacked successfully.

The download contained two compressed files totaling approximately 469 MB. Both files passed the SHA256 checksum and unpacked successfully.

The downloaded data includes:
- one large `.listens` file containing nested JSON records
- three metadata `.jsonl` files
- six popularity `.csv` files
- thirteen `.parquet` reference files

The main listens file is approximately 2.6 GB after unpacking.

## 2. File Access Tests

Several file types were tested to confirm that the data can be opened successfully.

### Listens file
The nested `.listens` file was read line-by-line and flattened using `pandas.json_normalize`.

The first 200,000 records loaded successfully with shape:

`(200000, 83)`

The full 2.6 GB file should not be loaded into pandas at once. If the entire file needs to be processed, it should be read incrementally and summarized during processing.

### Parquet files
A Parquet reference table was opened successfully using pandas and PyArrow.

`release_group_metadata.parquet` had shape:

`(27652, 8)`

### Popularity CSV
`top_recording.csv` opened successfully using pandas with shape:

`(1124225, 4)`

Three CSV files in the popularity folder contain headers but no rows:
- `recording.csv`
- `mlhd_recording.csv`
- `mlhd_release_group.csv`

According to the data documentation, this is expected and is not a download error.

### Sample CSV
The repository's sample listens file opened successfully with shape:

`(21276, 56)`

Date and numeric fields require explicit type conversion. Numeric conversion should use `errors="coerce"` because some fields contain non-numeric values.

## 3. Blockers and Technical Considerations

No major download or file-opening blockers were encountered.

The main technical consideration is the size and structure of the listens data. The full listens file is approximately 2.6 GB and contains around 4.4 million nested JSON records, so loading the entire dataset into memory with pandas is not recommended.

The nested structure also means some preprocessing will be needed before analysis. Fields inside `track_metadata` and `additional_info` may need to be flattened and cleaned.

Some columns may not appear consistently across all records because different applications provide different metadata.

## 4. Flat Files vs. PostgreSQL

Flat files are likely sufficient for initial exploration and development because:
- the reference tables are already available as CSV or Parquet
- Parquet is compressed and efficient for analytical reads
- much of the project may involve read-only analysis
- sample data can be used for development without a database

However, PostgreSQL may be worth investigating if:
- the team repeatedly needs to combine several related tables
- multiple teammates need shared access to processed data
- repeated queries across millions of listening records become slow or inconvenient
- the final application needs to query data dynamically

At this stage, no database needs to be installed and no final storage choice has been made.

## 5. Potential Tools

Relevant tools that may be useful later include:

- **pandas** — for reading, cleaning, and transforming the tabular and nested data
- **PyArrow** — for reading Parquet files
- **PostgreSQL** — potentially useful if repeated relational queries or shared database access become necessary
- **Supabase** — could provide hosted PostgreSQL if the final application needs a shared database
- **Streamlit** — could be useful if the final project includes an interactive data application
- **plotting libraries** — for visualizing listening patterns and other analysis
- **scikit-learn** — only if the final project requires predictive or machine-learning methods

No database, cloud service, deployment environment, or machine-learning model has been set up at this stage.

## 6. What the Team Should Investigate Next

The team should investigate:
- which fields from the 83-column flattened listens data are actually relevant to the project question
- whether the full 4.4 million listening records are necessary or whether aggregation/sample data is sufficient
- which identifiers can be used to connect listens, recordings, artists, release groups, and popularity tables
- whether repeated joins and queries justify PostgreSQL or whether Parquet/CSV files are sufficient
- how much preprocessing will be required for inconsistent or missing metadata
- what data will need to be available to the final application, if an application is built