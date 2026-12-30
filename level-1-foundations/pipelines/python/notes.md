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

### 1.6 Exploring the Data

- **Reproducible Python environment (`.venv`):**
  - Navigate up to the project root (`cd ..`) and isolate dependencies with a hidden virtual environment (`python3 -m venv .venv`).
  - If `venv` or `pip` are missing on WSL/Ubuntu, update packages first (`sudo apt-get update`, `sudo apt-get upgrade -y`) and install `python3-pip` and `python3-venv` (course reference checks `python3 --version` around `3.10.x`).
  - Activate with `source .venv/bin/activate` (prompt shows `(.venv)`) and pin libraries such as `pip install notebook==7.0.3`.
- **VS Code + WSL workflow:**
  - Launch from the project directory via `code .` and verify the `WSL: Ubuntu-...` connection in the bottom-left corner.
  - Ensure the Python and Jupyter extensions are installed in the WSL environment, then select `.venv` as the kernel.
  - Create `notebooks/exploracao.ipynb` using Markdown cells for documentation and code cells for exploration.
- **Initial JSON inspection:**
  - Reference the raw file relatively from `notebooks/` (`../data_raw/dados_empresaA.json`) and read a sample line to inspect keys and encoding (note: Unicode escapes like `\u00f3` appear in raw text):
    ```python
    path_json = '../data_raw/dados_empresaA.json'
    with open(path_json, 'r') as file:
        print(file.readline())
    ```
- **Next step:** Parse the raw JSON and CSV files into structured data representations (e.g., Python dicts/lists or DataFrames) so schemas, columns, and types can be analyzed and reconciled.

### 1.7 Reading Data with `readline`

- **Storing vs. printing:** Using `with open(path_json, 'r') as file:` with `dados = file.readline()` captures the first line in memory instead of only printing it, allowing inspection across notebook cells.
- **Why raw `str` is limiting:**
  - `type(dados)` returns `str` (delimited by quotes, with Unicode escapes like `\u00f3`).
  - Indexing (`dados[1]`, `dados[10]`) returns individual characters (e.g., `'"'`, `'P'`) rather than records or fields.
- **Takeaway:** Plain text reading does not expose rows, columns, or typed attributes; the next step is parsing JSON into structured Python objects (such as lists/dicts) or tabular structures for transformation.

## 2. Extracting Data

### 2.1 Reading Data with JSON

- **Why `json` replaces `readline`:** Built-in `json.load()` parses the file stream into structured Python objects rather than leaving the entire payload as a single raw `str`.
- **Loading Company A data (`dados_empresaA.json`):**
  ```python
  import json

  with open(path_json, 'r') as file:
      dados_json = json.load(file)
  ```
- **Data representation:**
  - `type(dados_json)` is `list`, where each item is a record (enabling slicing, indexing, and `len()` checks).
  - Each record (`dados_json[0]`, `dados_json[1]`) is a `dict` mapping column names to values (e.g., `'Nome do Produto'`, `'Categoria do Produto'`, `'Preço do Produto (R$)'`, `'Quantidade em Estoque'`, `'Filial'`).
- **Next step:** `json` only handles JSON; Company B's `dados_empresaB.csv` requires a CSV-specific reader (such as Python's built-in `csv` module) to parse rows and headers cleanly.

### 2.2 Reading the CSV File

- **Initial attempt with `open()` + `readlines()`:**
  ```python
  path_csv = '../data_raw/dados_empresaB.csv'

  with open(path_csv, 'r') as file:
      dados_csv = file.readlines()
  ```
- **What `readlines()` gets right:** Splits the file by line breaks into a `list` of strings—index `0` is the header (`Nome do Item,Classificação do Produto,Valor em Reais (R$),Quantidade em Estoque,Nome da Loja,Data da Venda`) and index `1` is the first data row.
- **Limitation:** Each element is still a plain `str` rather than parsed columns, so indexing `dados_csv[1][0]` returns `'L'` instead of `'Lápis de sobrancelha'`. Comma-separated delimiters are not automatically split into fields.
- **Next step:** Use a dedicated CSV parser (such as Python's built-in `csv` module) to read rows and columns as structured records.