# Data Pipeline: Combining Python and Object-Oriented Programming

## 1. Project Development

### 1.1 Course Introduction

- **Course goal:** Learn core **data engineering fundamentals** by building a reusable **ETL pipeline** (Extract, Transform, Load) using pure **Python**.
- **Scope & approach:**
  - Focuses on foundational principles and understanding *why* tools make certain design decisions—without relying on heavy Big Data frameworks yet.
  - Emphasizes **software engineering applied to data engineering**, using **Object-Oriented Programming (OOP)** to structure the solution.
  - Builds on prerequisite programming logic (loops such as `for` and conditionals such as `if`).
- **Project scenario (Company Merger):**
  - Two large companies merged and maintain separate databases with different sources and potentially different schemas/structures.
  - The BI and Analytics teams need consolidated data to generate reports on post-merger performance (e.g., whether sales increased, decreased, or are concentrated in Company A vs. Company B).
  - **Deliverable:** A reproducible, reusable pipeline that extracts data from both sources, applies the required transformations, and outputs unified data for recurring monthly runs.

### 1.2 Starting the Project

- **Business context:** Retail merger between Company A and Company B requiring a recurring monthly consolidation to report category-level sales to Analytics and BI teams.
  - **Company A (`dados_empresaA.json`):** JSON format (likely API-derived).
  - **Company B (`dados_empresaB.csv`):** CSV format (likely database export).
- **Environment setup:** Standardized Linux environment for team reproducibility via **WSL** (preferred on Windows), native Linux, or **Google Colab** (cloud fallback, though less suited for full local folder scaffolding).
- **Project directory structure (`pipeline_dados`):**

```text
  pipeline_dados/
  ├── data_raw/       # Immutable source backups (JSON, CSV)
  ├── data_processed/ # Consolidated, transformed outputs
  ├── notebooks/      # Exploratory analysis (Jupyter Notebooks + Markdown)
  └── scripts/        # Reusable Python pipeline scripts
```

### 1.3 Preparing the Environment: Dataset

- **Raw source downloads (`data_raw/`):** Fetch both files directly from the raw GitHub endpoints using `wget` so the files are saved cleanly without HTML wrapper markup:
  - **Company B (CSV):**
    ```bash
    wget [https://raw.githubusercontent.com/alura-cursos/Pipeline-de-dados-combinando-Python-e-orientcao-a-objeto/main/data_raw/dados_empresaB.csv](https://raw.githubusercontent.com/alura-cursos/Pipeline-de-dados-combinando-Python-e-orientcao-a-objeto/main/data_raw/dados_empresaB.csv)
    ```
  - **Company A (JSON):**
    ```bash
    wget [https://raw.githubusercontent.com/alura-cursos/Pipeline-de-dados-combinando-Python-e-orientcao-a-objeto/main/data_raw/dados_empresaA.json](https://raw.githubusercontent.com/alura-cursos/Pipeline-de-dados-combinando-Python-e-orientcao-a-objeto/main/data_raw/dados_empresaA.json)
    ```
- **Verification:** Confirm both `dados_empresaA.json` and `dados_empresaB.csv` exist inside `pipeline_dados/data_raw/` before starting exploratory analysis.

### 1.4 Preparing the Environment: Python and Virtual Environment

- **System updates & Python check (WSL/Linux):**
  - Update OS packages: `sudo apt-get update` and `sudo apt-get upgrade -y`.
  - Verify Python: `python3 --version` or `python3 -V` (course baseline: `3.10.6`; install `python3.10` via `sudo apt install python3.10` if needed).
  - Install package/environment tooling: `sudo apt install python3-pip -y` and `sudo apt install python3-venv -y`.
- **Virtual environment (`venv`):** Isolates project dependencies from the system Python installation so packages do not conflict across projects.
  - Inside `pipeline_dados/`:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
- **Project dependencies:** Pin exact versions inside the active virtual environment for reproducibility:
  ```bash
  pip install requests==2.28.2
  pip install pandas==2.0.0
  ```
### 1.5 To Learn More: The `wget` Command

- **Overview:** `wget` ("Web Get") is a Unix/Linux CLI utility for downloading files, scripts, pages, or mirrors over HTTP/HTTPS—useful for scripted ingestion into `data_raw/`.
- **Syntax:** `wget [options] [URL]`
- **Common flags:**
  - `-O` / `--output-document <file>`: save the response under a custom filename (e.g., `wget -O arquivo.txt https://www.exemplo.com/arquivo.txt`).
  - `-P` / `--directory-prefix <dir>`: write downloads into a target directory (e.g., `wget -P data_raw <url>`).
  - `-r` / `--recursive`: recursively download linked site assets.
  - `-nc` / `--no-clobber`: skip re-downloading files that already exist locally unless newer.
  - `-q` / `--quiet`: suppress verbose progress output (ideal for logs/CI).
  - `-b` / `--background`: detach long downloads to run in the background.