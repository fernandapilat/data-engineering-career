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

### 2.3 Reading with `csv.reader`

- **Why `csv.reader` replaces `readlines()`:** Python's built-in `csv` module splits fields according to a configurable `delimiter` (`,`, `;`, tab, etc.) instead of leaving each line as a single unparsed string.
- **Iterable reader object:** `csv.reader(file, delimiter=',')` returns a `_csv.reader` iterator rather than materializing rows immediately, so iterating with `for row in spamreader:` yields one parsed row at a time.
- **Collecting Company B data (`dados_empresaB.csv`):**
  ```python
  import csv

  dados_csv = []
  with open(path_csv, 'r') as file:
      spamreader = csv.reader(file, delimiter=',')
      for row in spamreader:
          dados_csv.append(row)
  ```
- **Data representation & schema gap:** Produces a `list` of `list`s (e.g., `dados_csv[0]` is the header row and `dados_csv[0][0]` is `'Nome do Item'`), which differs from Company A's `list` of `dict`s (`dados_json`).
- **Next step:** Normalize both datasets into a consistent structure (such as `list` of `dict`s via `csv.DictReader` or dictionary mapping) before reconciling column names and merging.

### 2.4 Reading CSV with `DictReader`

- **Why standardize on `list` of `dict`s:** Unifying both datasets into the same structure lets you reuse functions across Company A and Company B; field access by key (`dados_json[0]['Quantidade em Estoque']`) is clearer and less error-prone than positional indexing (`dados_csv[1][3]`).
- **Loading Company B data (`dados_empresaB.csv`):**
  ```python
  import csv

  dados_csv = []
  with open(path_csv, 'r') as file:
      spamreader = csv.DictReader(file, delimiter=',')
      for row in spamreader:
          dados_csv.append(row)
  ```
- **Resulting structure & remaining gap:** Each entry in `dados_csv` is now a `dict` matching the outer container of `dados_json`, though values remain strings (e.g., `'55.17'`, `'62'`) and column names still differ from Company A (`'Nome do Item'` vs. `'Nome do Produto'`, `'Classificação do Produto'` vs. `'Categoria do Produto'`, `'Valor em Reais (R$)'` vs. `'Preço do Produto (R$)'`, `'Nome da Loja'` vs. `'Filial'`, plus `'Data da Venda'`).
- **Next step:** Inspect schemas and normalize column names and data types before merging the two sources.

### 2.5 To Learn More: Data Structures

- **Core Python structures for ETL:**
  - `list` (`[]`): ordered, indexed, mutable sequence — useful for holding collections of records (e.g., `dados_json` or `dados_csv`).
  - `dict` (`{key: value}`): key-value mapping — useful for named fields and nested JSON objects.
  - `tuple` (`()`): immutable ordered sequence — handy for fixed records or schema definitions.
  - `set` (`{}` / `set()`): unordered collection of unique values — helpful for deduplication or checking distinct keys/branches.
  - `str`: text sequence — suitable for raw payloads, labels, and unparsed CSV/JSON tokens prior to casting.
- **Format-to-structure mapping:**
  - **CSV:** naturally maps to a `list` of `list`s (rows and positional columns), though `csv.DictReader` converts it into a `list` of `dict`s to match JSON.
  - **JSON:** maps to nested `dict`s (objects) and `list`s (arrays).

  ## 3. Transforming Data

### 3.1 Comparing Fields

- **Extracting column names:** Convert `.keys()` views into lists and check schema counts with `len()`:
  ```python
  nome_colunas_json = list(dados_json[0].keys())
  nome_colunas_csv = list(dados_csv[0].keys())

  print(len(nome_colunas_json))  # 5
  print(len(nome_colunas_csv))   # 6
  ```
- **Field mapping & discrepancies:**
  - `'Nome do Produto'` ↔ `'Nome do Item'`
  - `'Categoria do Produto'` ↔ `'Classificação do Produto'`
  - `'Preço do Produto (R$)'` ↔ `'Valor em Reais (R$)'`
  - `'Quantidade em Estoque'` ↔ `'Quantidade em Estoque'`
  - `'Filial'` ↔ `'Nome da Loja'`
  - Extra column in CSV only: `'Data da Venda'`
- **Governance & next step:** Align canonical column names with the BI/analytics team (consulting schema docs when meanings are ambiguous) before renaming keys and handling the missing `'Data da Venda'` field during merge.

### 3.2 To Learn More: Python Dictionary Resources

- **Core `dict` views:** Built-in methods return dynamic view objects (convertible to `list` when needed) and remain mutable for adding, updating, or removing keys:
  - `.keys()`: view of keys (`dict_keys([...])`) — useful for schema checks and column comparisons.
  - `.values()`: view of values (`dict_values([...])`) — useful for inspecting record payloads.
  - `.items()`: view of `(key, value)` pairs (`dict_items([...])`) — useful for remapping keys or transforming fields during normalization.
- **Quick reference:**
  ```python
  meu_dicionario = {"nome": "João", "idade": 25, "cidade": "Rio de Janeiro"}

  chaves = list(meu_dicionario.keys())     # ['nome', 'idade', 'cidade']
  valores = list(meu_dicionario.values())  # ['João', 25, 'Rio de Janeiro']
  itens = list(meu_dicionario.items())     # [('nome', 'João'), ('idade', 25), ('cidade', 'Rio de Janeiro')]
  ```