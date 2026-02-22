import argparse
import pandas as pd
import numpy as np
import yaml
import json
import logging
import time
import sys
import os


METRIC_NAME = "signal_rate"


def parse_args():
    parser = argparse.ArgumentParser(description="Mini MLOps Batch Pipeline")
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--config", required=True, help="Path to config YAML file")
    parser.add_argument("--output", required=True, help="Path to output metrics JSON file")
    parser.add_argument("--log-file", required=True, help="Path to log file")
    return parser.parse_args()


def setup_logging(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def load_config(config_path):
    if not os.path.exists(config_path):
        raise FileNotFoundError("Config file not found.")

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    if not all(k in config for k in ["seed", "window", "version"]):
        raise ValueError("Invalid configuration file structure.")

    return config


def load_data(input_path):
    if not os.path.exists(input_path):
        raise FileNotFoundError("Input CSV file not found.")

    df = pd.read_csv(input_path)

    if df.empty:
        raise ValueError("Input CSV file is empty.")

    if "close" not in df.columns:
        raise ValueError("Missing required 'close' column in dataset.")

    return df


def process_data(df, window):
    df["rolling_mean"] = df["close"].rolling(window=window).mean()
    df["signal"] = np.where(df["close"] > df["rolling_mean"], 1, 0)
    return df


def compute_metrics(df, version, seed, start_time):
    rows_processed = len(df)
    signal_rate = df["signal"].mean()
    latency_ms = int((time.time() - start_time) * 1000)

    metrics = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": METRIC_NAME,
        "value": round(float(signal_rate), 4),
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }

    return metrics


def write_metrics(output_path, metrics):
    with open(output_path, "w") as f:
        json.dump(metrics, f, indent=4)

    print(json.dumps(metrics, indent=4))


def write_error(output_path, version, message):
    error_payload = {
        "version": version,
        "status": "error",
        "error_message": message
    }

    with open(output_path, "w") as f:
        json.dump(error_payload, f, indent=4)

    print(json.dumps(error_payload, indent=4))


def main():
    start_time = time.time()

    try:
        args = parse_args()
        setup_logging(args.log_file)

        logging.info("Job started")

        config = load_config(args.config)
        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

        np.random.seed(seed)

        df = load_data(args.input)
        logging.info(f"Data loaded: {len(df)} rows")

        df = process_data(df, window)
        logging.info(f"Rolling mean calculated with window={window}")
        logging.info("Signals generated")

        metrics = compute_metrics(df, version, seed, start_time)
        logging.info(
            f"Metrics: signal_rate={metrics['value']}, rows_processed={metrics['rows_processed']}"
        )

        write_metrics(args.output, metrics)

        logging.info(f"Job completed successfully in {metrics['latency_ms']}ms")
        sys.exit(0)

    except Exception as e:
        logging.error(str(e))

        version = "v1"
        if 'config' in locals() and "version" in config:
            version = config["version"]

        write_error(args.output, version, str(e))
        sys.exit(1)


if __name__ == "__main__":
    main()