# Data Engineering: Cloud Computing for Data Engineering

## 1. Cloud Fundamentals and Project Architecture

### 1.1 Presentation
* **Instructor & Context:**
  * Taught by **Henrique Frizzo** (Microsoft Certified Trainer with hands-on experience in data and AWS), following the platform/community format with a forum for Q&A and troubleshooting.
  * Introductory course designed for beginners to AWS, with no prior SQL, Python, or other technology prerequisites required (all necessary code and files are provided).
* **Scope & Core Services:**
  * Creating and using a free AWS account (Free Tier) to study without unnecessary costs.
  * Object storage with **Amazon S3** and managed databases with **Amazon RDS**.
  * Security and access control with **AWS IAM** (roles, policies, and permissions).
  * Cost monitoring to track spending throughout the training.

O problema da DataRetail Por que migrar para Cloud
Discutir no fórum

Avançar
Transcrição
Introduzindo a AWS e a computação em nuvem
Não podemos falar de computação em nuvem sem mencionar a AWS. AWS é a sigla de Amazon Web Services. Essa Amazon, na qual estamos acostumados a comprar diariamente livros e diversos produtos, é uma das empresas do Grupo Amazon. O Grupo Amazon é composto por várias outras empresas e serviços, e acredito que um dos principais desse grupo é a AWS, que é o sistema de computação em nuvem da Amazon.

Ainda vamos explicar em detalhes o que é literalmente a computação em nuvem, para que serve e quando a utilizamos. Até lá, vamos entender mais sobre como devemos abordar o caso da empresa Data Retail. Esta empresa também é do setor de varejo e está buscando migrar seus dados de máquinas locais, de servidores locais, para a nuvem.

Explorando o caso da empresa Data Retail
Veja que interessante a solicitação que recebemos e que vamos desenvolver juntos. "Veja, Henrique, temos um grande problema aqui. Nossa empresa, Data Retail, ainda armazena dados em servidores locais."

O que é um servidor local? Bem, tenho certeza de que, se por acaso não vimos pessoalmente, provavelmente já vimos em algum lugar da vida: aqueles computadores pretos que estão dentro de armários, dentro das empresas, com um monte de cabos e luzes piscando. Isso é um servidor local. Os servidores servem para armazenar dados de clientes, dados de funcionários, dados da empresa como um todo e são refrigerados por ar-condicionado, consumindo um volume gigantesco de energia.

Discutindo a transição para a nuvem
Falaremos mais sobre isso mais adiante também, mas entendamos que o servidor local não é mais do que um grande computador que se encontra nas instalações, dentro das empresas, e que a empresa utiliza para armazenar os dados. Nossa empresa ainda armazena dados em servidores locais, e isso está começando a limitar nossa capacidade de crescer, por muitos motivos que discutiremos em breve. Precisamos começar a migrar nossa infraestrutura para a nuvem. Queremos criar um ambiente inicial na AWS onde possamos armazenar nossos dados, organizar os arquivos da empresa, criar um banco de dados e garantir que tudo seja seguro e monitorado. Comecemos estruturando a base dessa infraestrutura na nuvem e, depois, avançaremos gradualmente.

Compreendendo a evolução dos servidores locais para a nuvem
Agora, vamos nos aprofundar em um universo que, não diríamos que é tão recente, mas também não é muito antigo. É muito mais comum que as empresas tenham servidores locais, como ocorria no início da Internet e da informatização das empresas. Ter aquelas máquinas, a sala do servidor, e agora essa sala está deixando de existir porque as empresas estão migrando para a nuvem. Mas, como é isso? Olhamos para o céu e vemos essa nuvem? Estão lá nossos dados? Não tem nada a ver. O termo "nuvem" foi um nome dado, cloud (nuvem), dependendo do idioma que estamos falando, porque realmente os dados já não estão conosco, por assim dizer, mas explicaremos isso com calma mais adiante, principalmente os pontos positivos e negativos de implementar a nuvem nas organizações.

Se estamos aqui para entender mais sobre como isso funciona, estamos no lugar certo, pois a partir de agora vamos compreender mais sobre o que é a nuvem e por que ela está ajudando tantas empresas atualmente.

### 1.3 Creating Your AWS Account and Exploring the Console
* **AWS Free Tier Overview:**
  * Provides hands-on access to AWS products and services, with the instructor noting up to $200 in credits for new customers and a 6-month free plan option (no contract or commitment, though terms must be accepted).
  * Always tear down/deactivate resources after labs, as cloud platforms charge based on usage and compute.
  * Tip: The AWS website/console can be switched to Portuguese in the top-center/top-right menu if preferred during initial learning.
* **Account Registration Steps:**
  * **Email & Account Name:** Use any email (e.g., Gmail or Outlook) and pick a simple account name without special formatting (e.g., `treinamento-alura-aws`). Verify the email using the 6-digit code sent to your inbox.
  * **Password:** Must meet AWS complexity rules (minimum 8 characters, uppercase/lowercase letters, numbers).
  * **Plan & Personal Details:** Explicitly select the **Free Plan** and fill in country, address, city, postal code, and accept the terms.
  * **Credit Card Requirement:** AWS requires an **international credit card** (even with a low limit, such as from a digital bank) to complete registration and run hands-on labs. Note that AWS does not allow two free-tier accounts linked to the same card.
  * **Identity Verification:** Complete SMS verification via phone number.
* **Security & Logging In (MFA & Root User):**
  * **Root User:** The primary account owner with full administrative privileges over everything in the account.
  * **Two-Factor Authentication (MFA):** Set up an authenticator app (e.g., **Google Authenticator** on Play Store/App Store) linked to your email/account.
  * **Accessing the Console:** Select **Root user** login, enter your email and password, and supply the 6-digit MFA code from your app to enter the **AWS Management Console** (where remaining credits and trial days can be monitored).

### 1.4 Modeling Our Cloud Architecture
* **What "The Cloud" Actually Is:**
  * Everyday examples include **iCloud** (Apple) and **Google Drive / Google Photos** (Google).
  * In simple terms, the cloud is someone else's computer: massive industrial **data centers** owned by providers like AWS, Google, and Microsoft, equipped with enterprise hardware (RAM, SSDs, CPUs, GPUs) distributed globally (e.g., AWS data center in São Paulo).
  * Protected by both **digital security** (cybersecurity, firewalls) and **physical security** (armed guards).
* **On-Premises Servers vs. Cloud:**
  * Local servers act like small in-house data centers, which are expensive to maintain (infrastructure/network security staff, high electricity and cooling costs) and carry physical risks (e.g., fire causing data loss).
  * Migrating to AWS offloads physical infrastructure to Amazon's data centers, allowing teams to store, query, process data, and run virtual machines over the internet.
* **DataRetail Initial Cloud Architecture & Workflow:**
  * DataRetail works with daily **CSV files** (system-generated or manual). The planned pipeline stores them in **S3**, processes them using **Docker**, loads structured data into **RDS**, controls access with **IAM**, and monitors resources/costs via **CloudWatch**.
  * **Amazon S3:** Object storage acting as a digital cabinet for **raw data**, organized/structured files, and ETL staging.
  * **Amazon RDS (Relational Database Service):** Managed relational database for structured data queried via SQL (`SELECT`, `UPDATE`, `DELETE`) and connected to analytics tools.
  * **AWS IAM (Identity and Access Management):** Manages authentication and authorization through **roles** and permissions—defining who can access and manipulate each resource.
  * **Docker:** Used to containerize and run the data processing application—building an image integrated with AWS to read CSVs from S3, process the data, and insert it into RDS.
  * **Amazon CloudWatch:** Monitors AWS resources, usage metrics, alerts, and cost tracking.

## 2. Object Storage (Amazon S3)

### 2.1 Creating Our First S3 Bucket
* **Business Context (DataRetail):**
  * CSV files are currently scattered across local folders, making access and organization difficult.
  * **Goal:** Centralize and securely store these files in **Amazon S3** as the foundation of the cloud data architecture.
* **What Amazon S3 Is:**
  * Object storage service designed to store and retrieve any amount of data from anywhere.
  * Every object (file/folder) in S3 lives inside a **bucket**; navigate to **Search** -> **S3** -> **Create bucket** in the AWS Console.
* **Bucket Configuration Choices:**
  * **AWS Region:** Where data is physically stored (e.g., *US East (N. Virginia)* or *South America (São Paulo)*). Impacts latency; *N. Virginia* is widely used and fine for these labs.
  * **Bucket Type:**
    * **General purpose** (selected/recommended): Standard access patterns, supports mixing storage classes, and suits most use cases including data storage and streaming.
    * **Directory:** Recommended for low-latency use cases, restricted to the *S3 Express* storage class.
  * **Bucket Naming:** Use lowercase letters separated by hyphens (e.g., `dados-data-retail-<your-name>`).
* **Security, Versioning & Defaults:**
  * **Object Ownership:** Left disabled for now.
  * **Block Public Access:** Keep **all public access blocked** as the default best practice to prevent unauthorized external access (especially in study environments).
  * **Bucket Versioning:** Keeps multiple versions of the same object (similar to *time travel* in Snowflake). Left **disabled** to avoid extra storage consumption.
  * **Tags & Encryption:** Tags are optional and skipped; default encryption and advanced settings are kept as-is for now.
* **Exploring the Created Bucket:**
  * Inside the bucket view, key tabs include **Objects** (upload files/view metadata), **Properties**, **Permissions** (critical for access control later), and **Metrics** (bucket size/volume and total object count).

### 2.2 Data Upload and Organization
* **Data Lake Concept:**
  * Centralizing scattered CSV files (sales, customers, and products) into S3 marks the first step toward building a **data lake**—a centralized repository for storing large volumes of data for downstream access and analytics.
* **Directory Structure (Prefixes):**
  * Top-level separation created inside the bucket:
    * `raw/` — stores original, unprocessed incoming files.
    * `processed/` — reserved for cleaned and transformed data produced later in the pipeline.
  * Subdirectories created inside `raw/`:
    * `raw/vendas/` (sales CSV)
    * `raw/clientes/` (customers CSV)
    * `raw/produtos/` (products CSV)
* **Uploading Files in the AWS Console:**
  * Navigate into the target prefix (e.g., `raw/vendas/`), click **Upload** -> **Add files** (or drag and drop), select the local CSV file, and confirm with **Upload**.
  * Recommended navigation: use the bucket breadcrumb path at the top (e.g., `dados-data-retail-<name>` -> `raw/`) rather than the browser's Back button.
* **Key Concept: S3 Doesn't Have Real Folders:**
  * Unlike a local Windows filesystem, Amazon S3 is **flat object storage** and has no true folders.
  * What the console displays as "folders" are actually **prefixes/routes** (key name separators) used to logically organize objects and make them easier to reference later from databases or tables.
* **Verification & Monitoring:**
  * Uploaded objects appear inside their respective prefixes, and bucket **Metrics** and management stats update over time as more data is added.

  ### 2.3 S3 Permissions and Access Control
* **Why Access Control Matters:**
  * Data breaches happen both from external attacks and from misconfigured permissions exposing sensitive files (such as customer records or payment data) publicly on the internet.
  * Defense in depth combines account-level authentication (like **MFA** via Google Authenticator) with resource-level authorization on buckets and objects.
* **Bucket Permissions Tab in the AWS Console:**
  * Navigate to the bucket (`dados-data-retail-<name>`) -> **Permissions**.
  * **Block Public Access:** Primary safeguard against public exposure via ACLs, bucket policies, or access points. Keeping all four block settings enabled is the default recommendation for data lakes and study environments.
  * **Bucket Policies:** JSON-based permission documents defining allowed or denied actions on the bucket (covered more deeply with **IAM**).
  * **ACLs (Access Control Lists):** Legacy AWS access control mechanism; still present, though IAM policies and Block Public Access are preferred for modern management.
* **Bucket ARN:**
  * Uniquely identifies the bucket across AWS: `arn:aws:s3:::dados-dataretail-henrique` (replace with your own bucket name in practice).

### 2.4 Going Deeper: Access Control Lists (ACLs) in AWS S3
* **Fundamentals of ACLs:**
  * A legacy Amazon S3 access control mechanism that maps identities (an AWS account, group, or user) to specific permissions on buckets and objects.
  * Allows granting selective access to specific files without writing broader policies.
* **How ACLs Work:**
  * Can be applied at both the **bucket level** and the **object level** for granular control.
  * Core permissions include:
    * **Read:** View object contents or list objects in a bucket.
    * **Write:** Modify or delete contents.
  * Requires careful configuration so rules do not conflict or become overly permissive.
* **ACLs vs. Bucket Policies & IAM:**
  * **Scope:** Bucket policies and IAM support complex conditions, variables, and rules beyond what ACLs can express.
  * **Management:** IAM centralizes identity and permission management across the account, reducing the need to maintain rules scattered across individual objects.
  * **Granularity:** ACLs remain useful for targeting a small set of specific objects, though they require extra care to avoid overlapping rules.
* **Advantages & Limitations:**
  * *Advantages:* Simplicity and backward compatibility with legacy applications built before IAM and bucket policies became standard.
  * *Limitations:* Error-prone and hard to manage at scale (large numbers of buckets/objects), and static/less flexible than condition-based IAM/bucket policies.
  * **Recommendation:** Use **IAM and bucket policies** for new implementations; reserve ACLs for legacy/backward-compatibility scenarios.

## 3. Managed Database (Amazon RDS)

### 3.1 What is RDS and Why Use a Managed Database
* **Business Context (DataRetail):**
  * With raw CSV files now stored in **Amazon S3**, DataRetail's analysts need to query structured data (sales, customers, products) using **SQL**.
  * S3 is ideal for storing files (similar to an enterprise-grade cloud drive), whereas querying requires a dedicated database engine (**PostgreSQL**, **MySQL**, **SQLite**, etc.) fed by the S3 data.
* **Relational Databases Basics:**
  * Data is organized in a strict **tabular format** (each column holds a single data type—e.g., dates under a date column, customer names under a name column), unlike matrix-style spreadsheets in Excel.
  * Tables connect to one another using **Primary Keys** and **Foreign Keys**—unique identifier columns present in both tables (such as a sequential/random `customer_id` or a unique national ID like CPF).
* **What Amazon RDS Is:**
  * **Amazon RDS (Relational Database Service)** is AWS's managed service for creating and operating relational databases in the cloud.
  * **Why Managed?** Without RDS, teams would have to provision servers, install the database engine, configure security, manage backups, apply version upgrades, and monitor infrastructure—typically requiring a dedicated DBA.
  * With **RDS**, AWS handles the underlying infrastructure and operational overhead, letting you focus solely on the database schema and the data inside it.

### 3.2 Provisioning Our RDS (MySQL or PostgreSQL)
* **Business Context & Login:**
  * With CSV files already stored in S3, DataRetail analysts need a reliable database to store structured data (customers, products, sales) and run SQL queries.
  * Access the AWS Management Console as the **Root user** (account owner) using email, password, and MFA (**Google Authenticator**).
  * **Root vs. IAM Users (Preview):** While the root user owns everything, **IAM users** are created to grant scoped access to teammates (e.g., an analyst connecting from Power BI) using an account ID, username, and password.
* **Creating the Database:**
  * Search for **RDS** (labeled **Aurora and RDS** in the console) and click **Create database**.
  * Choose **Easy create** for a streamlined setup.
  * **Engine:** Select **MySQL** (chosen over PostgreSQL and SQL Server for beginner simplicity).
  * **Template / Free Tier:** Select **Free tier** (1 GB RAM, 20 GB storage). *Cost note:* Even on the free tier setup shown, the instance incurs a small hourly cost (~$0.02/hour), consuming account credits—always delete resources after completing the course.
* **Identifiers & Credentials:**
  * **DB Instance Identifier:** `database_project`
  * **Master Username:** `admin`
  * **Credentials Management:** Choose **Self managed** to define your own password (meeting AWS password length and character restrictions) rather than using AWS Secrets Manager/auto-generation.
  * Skip optional EC2 connectivity adjustments for now and click **Create database**.
* **Provisioning & Behind the Scenes:**
  * Creation takes roughly 5 minutes (status transitions from *Creating* to a green success banner).
  * Behind the scenes, AWS automatically configures backup networks, database security, automated backups, and the underlying infrastructure/architecture.

### 3.3 Connecting and Loading Data
* **Preparing the RDS Instance:**
  * Confirm the instance status is **Available** before changing settings.
  * In RDS -> select the database -> **Modify** -> expand **Additional connectivity configuration** -> enable **Publicly accessible** (keep port `3306`), then confirm with **Continue** and modify the instance.
* **Security Group Inbound Rules:**
  * Open the associated EC2 security group from the DB details page -> **Inbound rules** -> **Edit inbound rules**.
  * Add a **MySQL/Aurora** rule (`TCP`, port `3306`). The course uses open source (`0.0.0.0/0`) for quick testing, though restricting to your specific IP is safer in real environments.
* **MySQL Workbench Setup & Connection:**
  * Install **MySQL Workbench** (Linux/macOS/Windows as applicable) and copy the RDS instance **Endpoint** (`*.rds.amazonaws.com`).
  * Create a new connection (`AWS Data Retail`), set **Hostname** to the endpoint, **Port** to `3306`, **Username** to `admin`, store the master password in the vault, test the connection (ignore version warnings if prompted), and open the SQL editor.
* **Creating Database & Tables:**

```sql
CREATE DATABASE dataretail;
USE dataretail;
-- Alternative if name collision occurs: awsdataretail

CREATE TABLE clientes (
    cliente_id INT PRIMARY KEY,
    nome VARCHAR(100),
    cidade VARCHAR(100),
    data_cadastro DATE
);

CREATE TABLE produtos (
    produto_id INT PRIMARY KEY,
    produto VARCHAR(100),
    categoria VARCHAR(100),
    preco DECIMAL(10,2)
);

CREATE TABLE vendas (
    venda_id INT PRIMARY KEY,
    cliente_id INT,
    produto_id INT,
    quantidade INT,
    data_venda DATE
);
```

* **mporting CSV Data & Validating:**
  * Right-click each table (clientes, produtos, vendas) in Schemas (refresh if needed) -> Table Data Import Wizard -> select the matching CSV -> map to the existing table -> finish.
  * Verify row loads with:

```sql
SELECT * FROM clientes;
SELECT * FROM produtos;
SELECT * FROM vendas;
```

### 3.4 Going Deeper: Configuring an RDS Instance for Public Access
* **What Public Access Means:**
  * Setting an RDS instance to **Publicly accessible** allows applications and clients outside the private cloud network (e.g., MySQL Workbench) to connect directly over the Internet using its endpoint.
  * Useful for testing, development, and external integrations not restricted to an internal network.
* **How It Works:**
  * Changing the setting in the AWS Console (**Modify** instance) assigns a **public IP address** to the RDS instance.
  * Requires matching **Security Group** inbound rules to allow traffic on the database port (e.g., port `3306` for MySQL) from authorized sources.
* **Security Implications & Risks:**
  * **External Exposure:** A public IP with open ports makes the database a target for scans and attacks. Restrict inbound rules to a specific set of trusted IP addresses.
  * **Security Group Rules (`0.0.0.0/0`):** Allowing all IPs simplifies initial testing but compromises security in production. Always prefer specific IP ranges.
  * **Continuous Monitoring:** Publicly exposed instances require active tracking of connections and traffic using tools like **Amazon CloudWatch** to detect anomalies and respond quickly to incidents.
* **Best Practices & Safer Alternatives:**
  * **VPNs:** Create a secure encrypted tunnel between internal environments and the cloud instead of exposing the database directly to the Internet.
  * **Bastion Hosts:** Use an intermediary jump machine as a controlled gateway to reach private RDS instances.
  * **Granular Security Groups:** Even when public access is enabled, strictly limit inbound rules to the exact IP ranges of authorized clients.

## 4. Security and IAM

### 4.1 Understanding IAM Users, Roles, and Policies

- **IAM (Identity and Access Management)** controls authentication and authorization across AWS accounts—defining who can access resources and which actions they can perform (analogous to badges, turnstiles, and security guards in physical offices, or workspace permissions in Power BI Service).
- **Core IAM elements:**
  - **Users:** Represent a human or system identity with specific permissions (e.g., Data Engineer restricted to S3, Data Analyst restricted to read-only MySQL/RDS queries, Root/Admin with full account control).
  - **Policies:** JSON/rule documents that define allowed or denied actions on specific AWS resources (e.g., reading S3 objects or creating RDS instances).
  - **Roles:** Temporary permission sets assumed by services, instances, or applications (e.g., an app or AWS service accessing S3) rather than long-term human credentials.
- **Classic IAM vs. IAM Identity Center:** IAM Identity Center offers broader centralized/multi-account capabilities (with some paid features), while standard IAM is the foundational console service used here for Users, Roles, and Policies.
- **Console navigation & security baseline:**
  - Search for **IAM** in the AWS top search bar and open the classic IAM console.
  - Left sidebar includes **Users**, **Roles**, and **Policies**.
  - Check initial security recommendations: keep **MFA** enabled on the `root` user, avoid unnecessary active access keys, and apply least privilege when setting up **Data Retail**'s IAM.

## 4. Security and IAM

### 4.2 Creating a Custom Policy for S3 and RDS

- **Creation order:** Policies can be created before or after IAM users; creating them first makes assignment cleaner when provisioning users or teams (and can be updated later).
- **Console workflow:** In **IAM -> Policies -> Create policy**, you can use the **Visual editor** or switch to **JSON** (commonly preferred in teams for sharing and version control).
- **JSON policy structure:**
  - `Version`: Policy language version (`"2012-10-17"`).
  - `Statement`: Array of rule objects containing `Effect` (`Allow` or `Deny`), `Action` (operations), and `Resource` (target ARNs or wildcard `*`).
- **Custom policy example (`Data Retail S3 RDS Access`):**
```json
    {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Effect": "Allow",
          "Action": [
            "s3:ListBucket",
            "s3:GetObject",
            "s3:PutObject"
          ],
          "Resource": "*"
        },
        {
          "Effect": "Allow",
          "Action": [
            "rds:DescribeDBInstances"
          ],
          "Resource": "*"
        }
      ]
    }
```
- **Naming & filtering tips:**
  - Policy names/descriptions must follow AWS character rules (avoid unsupported characters such as tildes).
  - AI assistants can help draft or review JSON policies, though you should still scope `Resource` ARNs to specific buckets/instances in production rather than `"*"` (least privilege).
  - After creation, filter the Policies list by **Customer managed** to locate `Data Retail S3 RDS Access` before attaching it to a user or role.

### 4.3 Creating an IAM User and Applying Permissions

- **Creating a user:** In **IAM -> Users -> Create user**, enter a descriptive name (e.g., `data-engineer` / `engenheiro de dados`), then proceed to permissions.
- **Attaching policies:**
  - You can add users to a group (recommended best practice at scale, e.g., a Data Engineers group), copy existing permissions, or attach policies directly.
  - For a single user flow, filter policies from **All types** to **Customer managed**, select `Data Retail S3 RDS Access`, review details/password settings, and create the user.
- **Security & management practices:**
  - Avoid using the `root` account for routine tasks; work through scoped IAM users or roles instead.
  - Review user details after creation (creation timestamp, attached permissions, access activity, group membership) and manage credentials/access keys carefully—avoid sharing passwords or secrets.
  - Similar permission scoping exists across platforms (e.g., SharePoint), though no control eliminates human-sharing risks completely.

### 4.4 To Learn More: IAM Roles

- **Concept:** IAM roles are identities not tied to a single user. Instead, they provide a set of permissions that can be temporarily assumed by AWS services, applications, or users in specific situations—generating short-lived, scoped credentials rather than permanent ones.
- **Common scenarios:**
  - **EC2 accessing S3:** Instead of storing static access keys on an instance, EC2 assumes a role to read and write objects in S3.
  - **Cross-account & service-to-service access:** Enables dynamic interactions between AWS services or across different AWS accounts.
  - **Distributed applications:** Different components use the **assume role** flow to receive time-limited permissions only while executing specific tasks.
- **Benefits & considerations:**
  - **Enhanced security:** Temporary credentials reduce exposure risk because they expire quickly.
  - **Less credential management:** Eliminates distributing, storing, and rotating static access keys.
  - **Access flexibility:** Multiple services and applications share a consistent authentication mechanism without dedicated IAM users for every case.
  - **Regular review:** Misconfigured roles can cause access issues; review attached policies regularly to enforce the **principle of least privilege**.

## 5. Containers and Processing with Docker

### 5.1 What Docker Is and Why It Is Essential in Cloud

- **Why containers matter:** Solves the *"works on my machine"* problem across local, test, and production environments where OS differences, Python versions, libraries, or network setups cause drift.
- **Containers vs. images:**
  - **Image:** Packaged blueprint containing the application, runtime, dependencies, and configuration (analogous to a standardized shipping container with furniture already fitted).
  - **Container:** Running instance created from an image, isolated yet portable across machines.
- **Docker:** Platform for building, shipping, and running containers; widely used for microservices, ephemeral test databases, and data processing jobs connecting to S3, RDS, and IAM.
- **Core cloud benefits:**
  - **Portability:** Run identically on a laptop, on-premises server, or cloud instance.
  - **Standardization:** Keep dev, staging, and production environments consistent.
  - **Scalability:** Replicate identical workloads quickly as processing demand grows.

### 5.2 Running Our First Application with Docker

- **Installation:** Download and install **Docker Desktop** from `docker.com` (choose the appropriate version for Mac, Windows, or Linux, such as AMD64) and restart the computer to finalize setup.
- **Verifying installation:**
  - `docker --version` checks that Docker is installed and prints the active version (e.g., `Docker version 28.5.1`).
- **Docker Desktop interface:** Provides a visual dashboard to inspect **Containers**, **Images**, **Kubernetes**, and other resources—useful for running isolated environments like a PostgreSQL database across different machines without manual local setup.
- **Running the first container:**
  - `docker run hello-world` tests the installation by pulling the `hello-world` image from Docker Hub and executing it.
  - **What happens under the hood:**
    1. The Docker client contacts the Docker daemon.
    2. The Docker daemon pulls the `hello-world` image from Docker Hub.
    3. The daemon creates a new container from that image and runs the executable.
    4. Output (`Hello from Docker!`) is streamed back to the client terminal.
- **Inspecting containers:**
  - `docker ps -a` lists all containers created so far (both running and stopped), showing container ID, image name, command, creation time, status, ports, and auto-generated or custom names.
  - Once an image (such as `hello-world` or `postgres:17.5`) is pulled, it stays cached locally and can be reused to launch multiple containers.

### 5.3 Using Docker to Process DataRetail Data

- **Adminer overview:** Lightweight browser-based database management tool run via Docker (referred to as Webminer/Adminer in the lecture), avoiding local client installations.
- **Pulling and running the container:**
  - In **Docker Desktop -> Images**, search for `adminer` and pull the image.
  - Click **Run** (play icon) and configure:
    - Container name: `dataretail-adminer` (referred to as `DataRetailAdminer`)
    - Host port: `8080`
  - Verify startup in container logs (`PHP ... Development Server (http://[::]:8080) started`) and open `http://localhost:8080` in the browser.
  - Monitor or stop the running container under **Containers**.
- **Connecting to the AWS RDS MySQL database:**
  - System/Server: RDS endpoint (e.g., `database-dataretail.cuzkeo88svla.us-east-1.rds.amazonaws.com`)
  - Username: `admin`
  - Password: database password configured for the instance
  - Database: `dataretail`
- **Capabilities:** Inspect tables and sizes, run SQL operations, and create tables or views from any machine with container access.

### 5.4 To Learn More: Docker Images — Layers and Cache

- **Layered structure:** Docker images are built in stacked layers. Each `Dockerfile` instruction (`FROM`, `COPY`, `RUN`) creates a new layer on top of the previous one.
- **Cache optimization:** Unchanged layers are reused from cache to avoid reprocessing and drastically speed up builds.
  - **Best practice:** Copy dependency manifests and install packages *before* copying source code so frequent code edits do not invalidate the dependency-installation layer.
- **Example `Dockerfile`:**

```docker
    FROM python:3.10
    WORKDIR /app

    # Install dependencies first
    COPY requirements.txt .
    RUN pip install -r requirements.txt

    # Copy the rest of the source code
    COPY . .

    CMD ["python", "app.py"]

```
- **Multi-stage builds:** Use an intermediate stage to compile and test, copying only the final artifact into the production image—producing smaller, cleaner, and more secure images without unnecessary build dependencies.

## 6. Monitoring and Costs

### 6.1 Understanding Billing and Cost Explorer

- **Why cost monitoring matters:** With services like S3, RDS, and containers running, tracking spend and usage trends helps prevent unexpected charges and catch anomalies early (e.g., sudden spikes caused by misconfigurations, wrong workloads, or leaked credentials).
- **AWS Console overview:** On the main AWS Console home page, the **Cost and usage** widget shows remaining trial/free-tier days, available credits, total spend so far, and a service breakdown chart (in this setup, RDS accounts for the largest share, followed by networking/VPC and S3).
- **Billing and Cost Management:**
  - Accessed from the top-right account menu (**Billing and Cost Management**).
  - Displays **Month-to-date** summary costs, free-tier/credit coverage, and a **Cost Breakdown** per service with descriptions.
- **Cost Explorer:**
  - Available in the left sidebar of Billing and Cost Management.
  - Allows detailed root-cause analysis and month-over-month cost comparisons to see which services drive spend.
- **Role in data engineering:** Deep billing management is often owned by Cloud Engineers, Network Engineers, or Finance teams, but Data Engineers should still monitor cost spikes when granted access—a jump from `$100` to `$1,500` in S3 is a strong signal to investigate.

### 6.2 Creating Cost Alerts

- **Why cost alerts matter:** Even when running few resources, automated alerts prevent billing surprises and help catch usage anomalies early (e.g., unexpected traffic or misconfigurations in applications or databases).
- **Navigating to AWS Budgets:** Inside **Billing and Cost Management**, scroll to **Budgets and planning** and select **Budgets** (note: AWS Budgets is free for standard usage, charging only for action-enabled budgets beyond the free tier).
- **Configuring a monthly budget:**
  - Use the **simplified template** and choose a **Monthly** budget.
  - Set a budget name (e.g., `Custos de Território` or any descriptive project name).
  - Define the budgeted amount (e.g., `$10` USD).
  - Add the recipient email address for notifications.
- **Default alert thresholds:**
  - **Actual spend reaches 85%** of the budget.
  - **Actual spend reaches 100%** of the budget.
  - **Forecasted spend reaches 100%** of the budget.
- **Monitoring:** Once created, the **Budgets** dashboard tracks spend against the limit (e.g., `$2` spent out of `$10`, or `20%` used). When an `85%` alert arrives, jump into **Billing and Cost Management** to identify whether S3, RDS, or another service drove the increase and adjust accordingly.

### 6.3 Monitoring Resources with CloudWatch

- **What CloudWatch is for:** Beyond tracking costs, **Amazon CloudWatch** monitors the operational health and usage metrics of AWS resources and applications (e.g., memory, CPU, storage, and database behavior).
- **Accessing CloudWatch:** Search for `CloudWatch` in the top AWS Console search bar and select **Monitoring resources and applications**.
- **Exploring metrics:**
  - In the left sidebar, go to **Metrics -> All metrics** to inspect billing, logs, S3, RDS, and general **Usage** metrics.
  - Selecting **RDS -> View automatic dashboard** reveals key performance indicators such as average CPU utilization, database connections, storage usage, and memory.
- **Why it matters:** Acts as a centralized health dashboard to test application performance and ensure resources are neither overloaded nor over-provisioned alongside Billing/Cost Explorer.
- **Closing an AWS account (safety option):**
  - If you want zero risk of unexpected charges after finishing studies, open the top-right account menu -> **Account** -> **Close Account**.
  - Confirm by entering the Account ID (a closed account stops billing, and a new account can be created later if needed).

### 6.4 To Learn More: Cost Variance Analysis in AWS

- **Consumption behavior:** Service costs usually follow a predictable baseline; sharp fluctuations signal a change in usage patterns.
- **Warning signs:** Sudden spikes can point to unintentional usage, misconfigurations, or security incidents such as leaked credentials—requiring comparison against historical baselines.
- **Investigation workflow:** Use **Cost Explorer**, detailed **Billing and Cost Management** reports (segmented by service and period), and automated budget alerts to pinpoint anomalies.
- **Risk reduction & optimization:** Root-cause analysis supports infrastructure tuning, policy reviews, and sustainable balance between performance and spend.