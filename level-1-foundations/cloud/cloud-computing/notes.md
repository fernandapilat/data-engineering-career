# Data Engineering: Cloud Computing for Data Engineering

## Module 1: Cloud Fundamentals and Project Architecture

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

