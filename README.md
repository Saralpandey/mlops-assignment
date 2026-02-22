MLOps Engineering Internship – Technical Assessment
Overview

This project implements a deterministic, containerized batch pipeline following core MLOps principles:

Reproducibility via configuration management

Structured logging

Machine-readable metrics output

Dockerized execution

Robust error handling

The application processes cryptocurrency OHLCV data, computes a rolling mean on the close column, generates binary signals, and outputs structured metrics.

Project Structure
run.py
config.yaml
data.csv
requirements.txt
Dockerfile
README.md
metrics.json
run.log
Setup Instructions
Install Dependencies (Local Environment)
pip install -r requirements.txt
Local Execution Instructions

Run the batch job locally using:

python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log

This will:

Load configuration from config.yaml

Process the dataset data.csv

Generate rolling mean and trading signals

Produce metrics.json

Write execution logs to run.log

Docker Instructions
Build the Docker Image
docker build -t mlops-task .
Run the Container
docker run --rm mlops-task

The container will:

Execute the batch job automatically

Generate metrics.json

Generate run.log

Print final metrics to stdout

Exit with code 0 on success

Expected Output (metrics.json)

Example successful output:

{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4989,
    "latency_ms": 89,
    "seed": 42,
    "status": "success"
}
Configuration File (config.yaml)
seed: 42
window: 5
version: "v1"
Dependencies

The project uses the following Python packages:

pandas

numpy

pyyaml

All other modules used (json, logging, argparse, sys, os, time) are part of Python’s standard library.

Error Handling

The application gracefully handles:

Missing input file

Invalid CSV format

Empty dataset

Missing required columns

Invalid configuration structure

On failure, the output JSON follows this structure:

{
    "version": "v1",
    "status": "error",
    "error_message": "Description of what went wrong"
}
Reproducibility

The pipeline is deterministic:

Controlled via config.yaml

Random seed set using numpy.random.seed(seed)

Produces identical signal_rate across multiple executions

Logging

Logs are written to the file specified by --log-file and include:

Job start

Configuration verification

Data ingestion details

Processing steps

Metrics summary

Completion status

Error reporting (if any)

Final Submission Checklist

Before submitting, confirm:

Docker build succeeds

Docker run succeeds

Exit code is 0

metrics.json is present

run.log is present

No hardcoded file paths

All required files are included