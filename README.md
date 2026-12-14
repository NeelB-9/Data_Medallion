# 🏏 IPL Data Medallion Pipeline

A Python-based data engineering project that applies the **Medallion Architecture** to IPL cricket data. The pipeline is organized into modular stages for data collection, processing, and visualization.

## 📌 Project Overview

This project aims to transform raw IPL match data into structured and analysis-ready datasets using a Bronze, Silver, and Gold architecture.

The codebase separates data collection, data processing, and visualization into dedicated modules, making the pipeline easier to maintain and extend.

## 🏗️ Medallion Architecture

```text
       IPL Match Data
              |
              ▼
      🥉 BRONZE LAYER
        Raw Data
              |
              ▼
      🥈 SILVER LAYER
    Cleaned & Processed Data
              |
              ▼
       🥇 GOLD LAYER
   Aggregated & Analytical Data
              |
              ▼
       Visualizations
```

### 🥉 Bronze Layer — Data Collection
- Collects raw IPL match data.
- Handles data extraction and ingestion.
- Stores the raw data for further processing.

### 🥈 Silver Layer — Data Processing
- Processes raw match data into structured datasets.
- Contains separate modules for batting and bowling analysis.
- Prepares data for analytical use.

### 🥇 Gold Layer — Analytics
- Stores processed, analysis-ready outputs.
- Supports the generation of meaningful cricket statistics.

## 📂 Project Structure

```text
Data_Medallion/
│
├── data_collection/
│   ├── data.py
│   └── extract.py
│
├── data_processing/
│   ├── batting.py
│   └── bowling.py
│
├── data_visuals/
│   ├── batting_v.py
│   └── bowling_v.py
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

**Generated directories** (not tracked by Git):

```text
bronze/
silver/
gold/
```

## ⚙️ Tech Stack

- **Python** — Core programming language
- **Pandas** — Data manipulation and processing
- **Selenium** — Browser automation and data extraction
- **JSON** — Raw data handling
- **CSV** — Structured data storage
- **Matplotlib** — Data visualization
- **UV** — Python dependency and project management
- **Git & GitHub** — Version control

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/NeelB-9/Data_Medallion.git
cd Data_Medallion
```

### 2. Install UV

If UV is not already installed, follow the instructions at:

https://docs.astral.sh/uv/getting-started/installation/

### 3. Install dependencies

```bash
uv sync
```

### 4. Run the pipeline

```bash
uv run python main.py
```

## 📊 Project Goals

- Implement the Medallion Architecture for cricket data.
- Build modular data collection and processing workflows.
- Generate batting and bowling statistics.
- Create visual representations of cricket performance.
- Develop a maintainable and scalable data engineering pipeline.

## 🔮 Future Improvements

- Expand analytics across all IPL teams and seasons.
- Add more advanced batting and bowling metrics.
- Introduce data quality checks and validation.
- Automate pipeline execution.
- Explore cloud-based data storage and orchestration.

## 👨‍💻 Author
Neel Bharambe



