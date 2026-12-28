# DevOps: Working with Repositories on GitHub

## 1. Course Overview & Case Study Setup

### 1.1 Course Scope & Objectives
* **Focus:** Applying `Git` and `GitHub` workflows within a DevOps lifecycle.
* **Core Topics Covered:**
  * **Version Control & Branching:** Managing branches and resolving merge conflicts.
  * **Collaboration & Code Review:** Structuring `Issues` and `Pull Requests (PRs)`.
  * **Continuous Integration (CI):** Automating validation workflows using `GitHub Actions`.
  * **Repository Security:** Automating dependency vulnerability checks and updates with `Dependabot`.
* **Case Study:** **All Books** — an e-commerce platform specializing in book sales, using its back-end API repository as the practical environment.

### 1.2 Environment Setup: Git Installation & GitHub Identity
* **Git Installation by OS:**
  * **Windows:** Download the `64-bit Git for Windows Setup` (`.exe`) installer and complete setup with default options.
  * **Linux:** Install via the distribution's native package manager (e.g., `apt`, `dnf`).
  * **macOS:** Install via Homebrew (`brew install git`) after adding Homebrew to the shell `PATH` in `~/.zprofile`.
  * **Verification:** Confirm installation with `git --version`.
* **Local Git Identity Configuration:**
  * Link local commits to your GitHub account using global configuration flags:
    ```bash
    git config --global user.name "Your Name"
    git config --global user.email "your.email@example.com"
    ```

### 1.3 Course Project Setup: All Books API
* **Prerequisites:**
  * `Git` installed, GitHub account created, and local `user.name` / `user.email` configured.
  * `Node.js` (including `npm`) installed locally to run JavaScript/Node commands.
* **Project Setup & Execution:**
  * Download and extract the starter `.zip` archive of the **All Books** API project, then open the folder in an IDE (such as `VSCode`).
  * Install project dependencies:
    ```bash
    npm install
    ```
  * Start the API application:
    ```bash
    npm run start
    ```

### 1.4 Initializing a Local Git Repository & Connecting to GitHub
* **Git vs. GitHub:**
  * **Git:** Distributed version control system that tracks code changes locally.
  * **GitHub:** Web-based hosting platform built on top of Git for remote storage, sharing, and team collaboration.
* **Project Structure (`allbooks`):**
  * Contains `src/` (`config/`, `data/`, `middleware/`, `routes/`, `services/`), `server.js`, `package.json`, `package-lock.json`, `.gitignore`, and `README.md`.
* **Workflow to Initialize & Link a Remote Repository:**
  1. **Create Remote Repository on GitHub:** Create a new repository (e.g., `allbooks`) via **Your Repositories → New** and copy its HTTPS URL.
  2. **Initialize Local Repository:** Creates the hidden `.git` tracking directory in the project root:
     ```bash
     git init
     ```
  3. **Rename Default Branch to `main`:**
     ```bash
     git branch -M main
     ```
  4. **Link Local Repository to Remote (`origin`):**
     ```bash
     git remote add origin [https://github.com/](https://github.com/)<username>/allbooks.git
     ```
  5. **Verify Remote Connection:** Lists configured remote aliases (`origin`):
     ```bash
     git remote
     ```
* **Key Takeaway:**
  * Linking `origin` establishes the connection between the local project and GitHub, though files remain local until staged, committed, and pushed.

### 1.5 Staging, Committing, and Pushing Changes to GitHub
* **File Tracking Status:**
  * Newly created or copied project files appear as **Untracked (`U`)** until added to Git's staging area.
  * Inspect current working directory and staging state:
    ```bash
    git status
    ```
* **Core Commit & Push Workflow:**
  1. **Stage Files (`git add`):**
     * Stage individual files (`git add README.md`) or stage all modified/untracked files at once:
       ```bash
       git add .
       ```
  2. **Record a Snapshot (`git commit`):**
     * Save staged changes to the local repository history with a descriptive message:
       ```bash
       git commit -m "Adiciona projeto inicial"
       ```
  3. **Inspect Commit History (`git log`):**
     * View commit hashes, authors, timestamps, and messages on the active branch (`HEAD -> main`):
       ```bash
       git log
       ```
  4. **Publish to Remote Repository (`git push`):**
     * Upload local commits from `main` to the remote `origin` repository on GitHub:
       ```bash
       git push origin main
       ```
### 1.6 Supplemental Reading: Commit Message Best Practices
* **Purpose:**
  * Commit messages document the project's change history so collaborators (and future maintainers) understand *what* changed and *why* without needing external context.
* **Key Guidelines:**
  * **Keep Subject Lines Concise:** Limit the first line to **72 characters**; if extra context is needed, leave a blank line before adding a detailed body.
  * **Start with an Action Verb (Infinitive/Imperative):** Begin with a clear action verb describing the change (e.g., *"Adicionar"*, *"Corrigir"*, *"Atualizar"* / *"Add"*, *"Fix"*, *"Update"*).
  * **Focus on Intent Over Low-Level Implementation:** Keep messages readable and descriptive without stuffing complex technical details that belong in code comments or documentation.


### 1.7 Supplemental Reading: Understanding `.gitignore`
* **Purpose:**
  * Prevents Git from tracking or committing temporary files, build artifacts, log files, or local environment configuration files (such as `.env` secrets or local credentials).
* **Syntax & Pattern Rules:**
  * Lines starting with `#` are comments.
  * Each rule line defines a pattern—matching exact file/directory names or wildcards/extensions (e.g., `*.tmp`, `*.log`, `.env`):
    ```gitignore
    # Comments start with a hash (#)

    # Ignore temporary files
    *.tmp

    # Ignore log files
    *.log

    # Ignore environment-specific configuration files
    .env
    ```
* **Template Generation:**
  * Tools like `gitignore.io` generate baseline `.gitignore` templates tailored to specific languages, frameworks, and environments.

### 1.8 Pulling Remote Changes to the Local Repository
* **Remote-to-Local Sync Scenario:**
  * When a teammate commits changes directly on GitHub (or through another clone), the local repository falls behind `origin/main` until fetched and merged locally.
* **Pulling Changes (`git pull`):**
  * Downloads remote commits from `origin` on branch `main` and integrates them into the local working tree and commit history:
    ```bash
    git pull origin main
    ```
  * Run `git log` afterward to verify that the remote commits now appear in local history and inspect the updated working files (e.g., `README.md`).
* **Standard Push / Pull Collaboration Loop:**
  * **Push (`git push origin main`):** Publish local commits from your machine to the remote GitHub repository.
  * **Pull (`git pull origin main`):** Fetch and integrate remote updates from GitHub back into your local repository to keep both environments synchronized.

## 2. Working with Branches

### 2.1 Creating a Branch & Pushing Changes to GitHub
* **Why Branches Matter:**
  * Branches create isolated lines of development so new features, experiments, or tests do not destabilize the `main` branch (which typically holds production-ready code).
* **Inspecting & Creating Branches:**
  * List local branches and highlight the active one:
    ```bash
    git branch
    ```
  * Create a new branch and switch to it immediately (e.g., `testes` for adding test files):
    ```bash
    git checkout -b testes
    ```
* **Adding Tests, Committing & Pushing a New Branch:**
  1. Add test files (such as `src/test/` and `src/data/teste.json`) and run the test suite to verify behavior:
     ```bash
     npm test
     ```
  2. Stage, commit, and push the new branch to `origin`:
     ```bash
     git add .
     git commit -m "Adiciona testes"
     git push origin testes
     ```
  3. On GitHub, switch branches using the branch selector (`main` → `testes`) to inspect the pushed files in isolation.

### 2.2 Merging Branches & Deleting Merged Branches
* **Merging a Branch into `main`:**
  * **Merge:** Integrates commits and changes from a source branch into a target branch (such as merging `testes` back into `main` once tests pass).
  1. Switch to the target branch (`main`):
     ```bash
     git checkout main
     ```
  2. Merge the source branch (`testes`) into `main`:
     ```bash
     git merge testes
     ```
  3. Inspect history (`git log`) and working files (e.g., `src/test/`) to confirm integration, then push the updated `main` branch to GitHub:
     ```bash
     git push origin main
     ```
* **Cleaning Up Obsolete Branches:**
  * Deleting finished branches locally and remotely keeps repositories organized and avoids stale branches.
  * Delete the branch locally:
    ```bash
    git branch -D testes
    ```
  * Delete the remote branch on `origin`:
    ```bash
    git push origin testes --delete
    ```

### 2.3 Branching Strategies: GitFlow vs. Trunk Based Development
* **GitFlow Model:**
  * Designed for larger teams and complex software lifecycles with structured branch roles.
  * **Long-Lived Branches:**
    * `main`: Holds production-ready, stable code; releases are typically marked with version tags (e.g., `0.1`, `1.0`).
    * `develop`: Serves as the integration base for ongoing development and new branches.
  * **Short-Lived Supporting Branches:**
    * **Feature branches:** Created from `develop` to build isolated features in parallel (e.g., book review image upload in All Books), then merged back into `develop`.
    * **Release branches:** Created from `develop` to run final stabilization/testing before shipping; fixes loop back to `develop` and updates `release`, then merge into `main` (and `develop`).
    * **Hotfix branches:** Created from `main` strictly for critical production bugs blocking users (such as database access or security failures), merged back into both `main` and `develop`.
* **Trunk Based Development:**
  * Centers development around a single main branch (`main` / trunk), with occasional very short-lived branches when needed.
  * Well suited to smaller teams or projects and pairs closely with **Continuous Integration (CI)** and **Continuous Deployment (CD)**.
  * Relies on a strong automated test suite on every integration so `main` stays stable and deployable at all times.
* **GitFlow vs. Trunk Based Comparison:**

| Aspect | GitFlow | Trunk Based Development |
| :--- | :--- | :--- |
| **Team / Project Scale** | Larger teams, complex release cycles | Smaller teams, faster continuous delivery |
| **Main Integration Flow** | `feature` → `develop` → `release` → `main` | Direct integration to `main` (with short-lived branches) |
| **Critical Production Fixes** | Dedicated `hotfix` branch merged into `main` & `develop` | Fast fix integrated directly into `main` with test coverage |
| **Testing & Automation** | Heavy validation on `release` branches | Automated tests run continuously on every change to `main` |

## 3. Conflicts, Issues, and Pull Requests

### 3.1 Handling Merge Conflicts
* **When a Merge Conflict Happens:**
  * Occurs when two branches or local and remote histories modify overlapping lines of the same file (or create incompatible changes) and Git cannot auto-merge them during `git pull` or `git merge`.
  * Trying `git push` when the remote branch has newer commits is rejected until you pull and integrate those remote updates locally.
* **Reading Conflict Markers in VS Code:**
  * Conflicting files are highlighted in VS Code (e.g., `src/server.js`) and contain conflict markers:
    * `<<<<<<< HEAD` (Current Change): Your local changes.
    * `=======`: Divider separating local and incoming changes.
    * `>>>>>>> <commit-hash>` (Incoming Change): Changes coming from the remote branch or merged branch.
* **Resolution Options & Workflow:**
  1. Choose how to resolve the block—accept current change, accept incoming change, accept both, or edit manually—and make sure no marker lines (`<<<`, `===`, `>>>`) remain.
  2. Stage the resolved file:
     ```bash
     git add .
     ```
  3. Finalize the merge commit (Git can open the editor with a pre-filled merge message; save and exit to confirm it):
     ```bash
     git commit
     ```
  4. Push the resolved history to the remote repository:
     ```bash
     git push origin main
     ```

### 3.2 Organizing Work with GitHub Issues
* **Purpose of Issues:**
  * Help structure and track project tasks—such as new features, bug fixes, documentation, and environment setup—with clear context and history.
* **Creating an Issue (`Issues → New Issue`):**
  * **Title (`Add a title`):** Short summary of the task (e.g., `"alteração de rota"` in AllBooks).
  * **Description (`Add a description`):** Context, expected changes, and details such as acceptance criteria that define when the task is complete.
  * **Assignees:** Assigns who is responsible for working on the issue.
  * **Labels:** Categorizes the issue (such as bug, feature, documentation, or a custom label like `"Modificação"` with custom color and description).
  * **Submission & ID (`#`):** Submitting creates the issue with a unique `#<number>` identifier.
* **Discussion & Documentation via Comments:**
  * Team members can ask questions, clarify requirements, and keep decision context documented directly in the issue thread.

### 3.3 Creating & Merging a Pull Request (PR)
* **Resolving an Issue in an Isolated Branch:**
  * Create and switch to a dedicated branch from the terminal (e.g., `altera-rota`):
    ```bash
    git checkout -b altera-rota
    ```
  * Apply the requested change in code (such as updating `/registrar` to `/cadastrar` in `publicRoutes.js`), stage, commit, and push the branch to `origin`:
    ```bash
    git status
    git add .
    git commit -m "Altera rota"
    git push origin altera-rota
    ```
* **What a Pull Request Is:**
  * A request on GitHub to merge changes from a compare branch (e.g., `altera-rota`) into a base branch (e.g., `main` or `master`), enabling code review, discussion, and conflict checks before integration.
* **Opening, Linking & Merging a Pull Request:**
  1. Go to **Pull requests → New pull request** (or click **Compare & pull request** after pushing), select **base** (`main` / `master`) and **compare** (`altera-rota`), and verify there are no conflicts (`Able to merge`).
  2. Fill in the title, description, **Assignees**, **Labels** (e.g., `Modificação`), and **Reviewers** if collaborating with others.
  3. Link the PR to an issue in the description using closing keywords like `fix #<issue-number>` (e.g., `fix #1`), so merging the PR automatically closes that issue.
  4. Click **Create pull request**, complete review/comments if needed, click **Merge pull request → Confirm merge**, and optionally click **Delete branch** to clean up the merged branch on GitHub.

### 3.4 Issue and Pull Request Templates
* **Why Templates Help:**
  * Standardize the information contributors provide when opening Issues or Pull Requests so context, reproduction steps, and testing details are consistent across the repository.
* **Issue Templates (`.github/ISSUE_TEMPLATE/`):**
  1. Create a `.github` folder at the repository root (if it does not already exist) and an `ISSUE_TEMPLATE` subfolder inside it.
  2. Add Markdown files for specific issue types (e.g., `bug_report.md`, `feature_request.md`) with clear sections and instructions such as problem description, steps to reproduce, expected vs. actual behavior, screenshots, and additional context.
  3. Include frontmatter metadata (`name`, `about`) at the top of the template file (with proper line breaks in YAML frontmatter).
* **Pull Request Templates (`.github/PULL_REQUEST_TEMPLATE/`):**
  1. Inside `.github`, create a `PULL_REQUEST_TEMPLATE` subfolder and add Markdown file(s) such as `pull_request_template.md`.
  2. Include structured sections like description, related issue reference, proposed changes, test steps, and screenshots.
  3. Use closing keywords like `Fixes #123` or `Resolves #456` (alongside `fix #<number>`) in the PR description to automatically link and close the referenced issue when merged.

## 4. Continuous Integration with GitHub Actions

### 4.1 Configuring a GitHub Actions Workflow
* **What Continuous Integration (CI) Does:**
  * Automates checks (such as running `npm test`) whenever code is integrated or targeted at a main branch, reducing the risk of human error or breaking existing functionality.
* **Creating a Node.js Workflow (`Actions → Node.js → Configure`):**
  * Saved in `.github/workflows/workflow-ci.yml` (keeping the `.yml` extension).
  * **Structure & Key Fields:**
    * `name`: Human-readable name for the workflow (e.g., `Workflow de Integração Contínua`).
    * `on`: Triggers that start the workflow (such as `push` or `pull_request` events targeting specific branches like `main`, `master`, or `develop`).
    * `jobs`: Groups of tasks to execute, each with a job ID/name, runner environment (`runs-on: ubuntu-latest`), and sequential `steps`.
    * `steps`: Individual actions (`uses: actions/checkout@v3`, `uses: actions/setup-node@v3` with `node-version`) and shell commands (`run: npm install`, `run: npm test`).
* **Matching Your Local Environment:**
  * Check your local Node.js version with `node --version` and align `node-version` in the workflow with your project's target version (and adjust branch names like `main` vs. `master` to match your repository).

### 4.2 Testing a GitHub Actions Workflow via Pull Request
* **Triggering & Validating CI on a PR:**
  * Create a feature/fix branch locally (e.g., `git checkout -b altera-server`), apply the change (such as updating the `console.log` text in `server.js`), verify branch/status (`git status`, `git branch`), commit (`git add .`, `git commit -m "Altera o server"`), and push (`git push origin altera-server`).
  * Open a Pull Request targeting the base branch (`main` or `master`) from the new branch (`altera-server`), which triggers the configured CI workflow.
* **Checking Workflow Execution & Merging:**
  * Inspect execution progress and logs via **details** on the PR (note that test suites can take longer as a project grows).
  * A green check (`✓`) indicates the CI checks passed, allowing you to merge the PR (**Merge pull request → Confirm merge**) and clean up the branch (**Delete branch**).
* **CI/CD Context & Next Step (Branch Protection):**
  * Pairing Continuous Integration (CI) with Continuous Delivery (CD) helps keep production code reliable.
  * Because direct pushes/changes to the main branch could still bypass checks if left unrestricted, branch protection rules are the natural next step to enforce workflow checks before merging.

### 4.3 Protecting the Main Branch
* **Why Branch Protection Matters:**
  * Keeps the main branch (`main` or `master`) reserved for tested, production-ready code by blocking direct commits/pushes and forcing changes through Pull Requests where reviews and CI checks can run.
* **Configuring a Branch Protection Rule (`Settings → Branches → Add branch protection rule`):**
  1. Open the repository on GitHub and go to **Settings → Branches**.
  2. Click **Add branch protection rule** and set **Branch name pattern** to the target branch name (e.g., `main`—or `master` if that is your primary branch).
  3. Enable **Require a pull request before merging** (and optionally uncheck **Require approvals** when working solo or testing initially).
  4. Click **Create** to save the protection rule.

## 5. Dependabot

### 5.1 Enabling Dependabot Alerts
* **Dependency Risk & Visibility:**
  * Even a compact project like the AllBooks API brings in a large number of direct and transitive dependencies (shown in **Insights → Dependency Graph**), any of which can introduce security vulnerabilities.
* **Enabling Dependabot Alerts (`Settings → Code security and analysis`):**
  1. Open the repository on GitHub and go to **Settings**.
  2. In the left sidebar under **Security**, select **Code security and analysis** (or **Code security** depending on GitHub UI updates).
  3. Locate **Dependabot alerts** and click **Enable**.
* **Viewing & triaging alerts (`Security → Vulnerability alerts → Dependabot`):**
  * Open the top **Security** tab and go to **Dependabot** alerts in the sidebar.
  * Each alert provides vulnerability details, severity level (such as moderate or high), and remediation guidance—which can be applied manually or automated in subsequent steps.

### 5.2 Automating Security Updates with Dependabot
* **What Dependabot Security Updates Does:**
  * Automatically opens Pull Requests (using dedicated branches and dependency labels) with patched dependency versions to resolve reported security alerts without manual edits for every vulnerability.
* **Enabling Dependabot Security Updates (`Settings → Code security and analysis`):**
  1. Go to **Settings** in the repository, then open **Code security and analysis** (or **Code security**) under **Security**.
  2. Find **Dependabot security updates** and click **Enable**.
* **Reviewing & Merging Dependabot Pull Requests:**
  1. Open the **Pull requests** tab to inspect PRs generated by Dependabot (for example, version bumps such as `Bump jsonwebtoken from 8.5.1 to 9.0.0` or grouped updates).
  2. Check the PR summary for which Dependabot alerts it resolves and their severity level (such as moderate), along with any CI checks running on the PR.
  3. Click **Merge pull request → Confirm merge** to apply the fix and close the related security alerts.

### 5.3 Automating Dependency Version Updates with Dependabot
* **What Dependabot Version Updates Does:**
  * Periodically checks whether project dependencies have newer versions available and automatically opens Pull Requests to keep packages up to date, even without active security advisories.
* **Enabling & Configuring `.github/dependabot.yml` (`Settings → Code security and analysis`):**
  1. Go to **Settings → Code security and analysis** (or **Code security**) under **Security**, find **Dependabot version updates**, and click **Enable**.
  2. GitHub opens a starter `.github/dependabot.yml` configuration file where you define:
     * `version: 2`: Configuration schema version.
     * `package-ecosystem`: The YAML identifier for the package manager (e.g., `"npm"` for Node.js/NPM projects).
     * `directory`: Path to the package manifest files (e.g., `"/"`).
     * `schedule.interval`: Check frequency such as `"daily"`, `"weekly"`, or `"monthly"`.
  3. Example configuration:
     ```yaml
     version: 2
     updates:
       - package-ecosystem: "npm"
         directory: "/"
         schedule:
           interval: "weekly"
     ```
* **Committing Under Branch Protection Rules:**
  * Because direct commits to the protected main branch (`main` or `master`) are blocked, select **Create a new branch for this commit and start a pull request**, click **Propose changes**, open and merge the PR (**Create pull request → Merge pull request → Confirm merge**), and delete the temporary branch.