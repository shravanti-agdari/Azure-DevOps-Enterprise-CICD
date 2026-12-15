# Day 1 – Enterprise CI Pipeline Foundation

**Project:** ABC Financial Services – Enterprise CI/CD Automation  
**Repository:** [Azure-DevOps-Enterprise-CICD](https://github.com/shravanti-agdari/Azure-DevOps-Enterprise-CICD)  
**Date completed:** 15 December 2026  
**Pipeline run:** `20261215.2`  
**Branch:** `main`  
**Commit shown in Azure DevOps:** `8d198bba`  
**Result:** Succeeded – 2 tests passed, 0 failed

---

## 1. What you built

You created the first Continuous Integration (CI) workflow for a small Flask application representing a service used by ABC Financial Services.

A CI pipeline automatically checks application code whenever a change is pushed to the configured branch. In this lab, Azure Pipelines retrieves the code from GitHub, prepares a Python environment, installs dependencies, runs automated tests, and publishes the test results.

### Day 1 learning outcomes

By completing this lab, you practised how to:

- work with a GitHub repository and push local code;
- authenticate GitHub CLI using a browser-based device flow;
- connect a GitHub repository to an Azure DevOps project;
- create a YAML pipeline using the Azure Pipelines wizard;
- use a Microsoft-hosted Ubuntu build agent;
- select a Python version and install application dependencies;
- run pytest tests in an automated build;
- generate a JUnit XML test report; and
- publish test results to Azure DevOps.

## 2. Tools and components

| Component | Purpose in this lab |
|---|---|
| Git | Tracks source-code changes locally |
| GitHub | Hosts the application source repository |
| GitHub CLI (`gh`) | Authenticates the terminal with GitHub |
| Azure DevOps | Orchestrates and displays the CI pipeline |
| Azure Pipelines YAML | Defines the automated build and test steps |
| Microsoft-hosted Ubuntu agent | Provides a temporary Linux build machine |
| Python 3.12 | Runtime used by the pipeline |
| Flask | Python web application framework |
| pytest | Runs the automated application tests |
| JUnit XML | Standard test-results format published to Azure DevOps |

## 3. Repository structure

The project contained the following important files and folders during Day 1:

```text
Azure-DevOps-Enterprise-CICD/
├── app/
│   ├── __init__.py
│   └── routes.py
├── tests/
│   └── test_routes.py
├── .gitignore
├── azure-pipelines.yml
├── README.md
├── requirements.txt
└── run.py
```

**What each part does**

- `app/`: application package.
- `app/routes.py`: Flask route definitions, including the home and health endpoints.
- `tests/test_routes.py`: automated tests for the application endpoints.
- `.gitignore`: prevents selected local and generated files from being committed.
- `requirements.txt`: lists Python packages required by the application.
- `run.py`: application entry point.
- `azure-pipelines.yml`: instructions Azure Pipelines follows to build and test the project.
- `README.md`: repository introduction.

The local Python virtual environment (`.venv/`) is a development environment and should not be committed to GitHub.

## 4. Step-by-step implementation

### Step 1 – Prepare the application and tests

The Flask application exposes two endpoints:

- `/`: returns application information, including the name **ABC Financial Services** and version **1.0.0**.
- `/health`: returns a health response with status **healthy** and the application name.

The pytest test file contains two endpoint tests:

1. `test_home_endpoint` checks that the home endpoint responds successfully and returns the expected application name and version.
2. `test_health_endpoint` checks that the health endpoint responds successfully and returns the expected healthy status and application name.

These tests provide a repeatable way to check that the application behaves as expected.

### Step 2 – Install and verify GitHub CLI

GitHub CLI was installed in the WSL Ubuntu environment. Its version was verified with:

```bash
gh --version
```

The terminal displayed GitHub CLI version **2.46.0**.

### Step 3 – Authenticate GitHub CLI

The browser-based device authentication flow was started with:

```bash
gh auth login
```

The selections shown during setup were:

- Account: GitHub.com
- Git protocol: HTTPS
- Authenticate Git with credentials: Yes
- Authentication method: Login with a web browser

The terminal displayed a one-time device code and the device-login URL. The browser confirmed **“Congratulations, you're all set! Your device is now connected.”**

Authentication was verified with:

```bash
gh auth status
```

The terminal confirmed that the account was logged in and that Git operations used HTTPS. The token itself must never be copied into documentation, screenshots, or source control.

### Step 4 – Push the project to GitHub

The local project was pushed to the GitHub repository. The command used to publish the local `main` branch was:

```bash
git push -u origin main
```

The terminal confirmed that the `main` branch was set up to track `origin/main`.

After the pipeline YAML was added and committed, the local branch was updated from the remote and the change was pushed. The final YAML update was successfully pushed to GitHub.

### Step 5 – Create the Azure DevOps project and connect GitHub

An Azure DevOps organization and project were opened for **ABC Financial Services**.

In the project:

1. Open **Pipelines**.
2. Select **Create Pipeline**.
3. Choose **GitHub** under “Where is your code?”
4. Authorize the Azure Pipelines GitHub App.
5. Grant access only to the selected `Azure-DevOps-Enterprise-CICD` repository.
6. Select the repository and continue to pipeline configuration.

**Access-control note:** The GitHub App was authorized for the selected repository rather than all repositories. Keep permissions limited to what the integration needs.

Azure DevOps displayed a notice that the selected GitHub repository was public while the Azure DevOps project was private. These are separate visibility settings; the notice did not prevent the pipeline from running.

### Step 6 – Create the YAML pipeline

The **Starter pipeline** option was selected. The generated starter YAML was replaced with a Python CI workflow and saved as:

```text
azure-pipelines.yml
```

The file was committed to the `main` branch with the commit message:

```text
Set up CI with Azure Pipelines
```

The pipeline was then saved and run.

### Step 7 – Understand the pipeline configuration

The main parts of the YAML are explained below.

**Trigger**

```yaml
trigger:
- main
```

This tells Azure Pipelines to start a run when a change is pushed to the `main` branch.

**Build agent**

```yaml
pool:
  vmImage: 'ubuntu-latest'
```

This asks Azure Pipelines to run the job on a Microsoft-hosted Ubuntu agent. A separate virtual machine did not need to be created for this CI run.

**Python version**

```yaml
- task: UsePythonVersion@0
  inputs:
    versionSpec: '3.12'
    addToPath: true
  displayName: 'Set up Python 3.12'
```

This selects Python 3.12 and adds it to the agent's PATH so later commands can use it.

**Install dependencies**

```yaml
- script: |
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    pip install pytest
  displayName: 'Install Python dependencies'
```

This updates pip, installs the packages listed by the application, and ensures pytest is available.

**Run tests and create a JUnit report**

```yaml
- script: |
    python -m pytest -v --junitxml=test-results.xml
  displayName: 'Run Flask application tests'
```

The `-v` option gives verbose test output. The `--junitxml` option writes test results to `test-results.xml`, which can be consumed by the Azure DevOps test-publishing task.

**Publish test results**

```yaml
- task: PublishTestResults@2
  inputs:
    testResultsFormat: 'JUnit'
    testResultsFiles: '**/test-results.xml'
    failTaskOnFailedTests: true
    testRunTitle: 'ABC Financial Services - Flask Tests'
  condition: succeededOrFailed()
```

This publishes the JUnit report to the Azure DevOps Tests view. The condition allows the publishing step to run after the test step succeeds or fails, so test results can still be published when tests fail. The setting `failTaskOnFailedTests: true` makes failed tests fail the publishing task.

## 5. Pipeline execution and validation

The successful run shown in Azure DevOps was:

| Validation item | Observed result |
|---|---|
| Pipeline run | `20261215.2` |
| Pipeline description | Publish automated test results to Azure DevOps |
| Source branch | `main` |
| Commit | `8d198bba` |
| Overall pipeline result | Succeeded |
| Test runs completed | 1 |
| Total tests | 2 |
| Passed | 2 |
| Failed | 0 |
| Pass percentage | 100% |
| Test execution duration | 163 ms |
| Tests not reported | 0 |

The pipeline task log also showed both tests passing:

- `tests/test_routes.py::test_home_endpoint PASSED`
- `tests/test_routes.py::test_health_endpoint PASSED`

The test command reported **2 passed**. Azure DevOps displayed **100% passed** in the Tests tab.

## 6. Troubleshooting notes

### GitHub CLI could not open a browser automatically

The WSL terminal reported that it could not find a browser executable. This did not mean authentication was impossible.

**Resolution:** Copy the device-login URL from the terminal, open it manually in the normal browser, enter the one-time code, and approve the connection. Confirm the result with `gh auth status`.

### Where is the pipeline YAML file?

The pipeline file is stored in the root of the GitHub repository, alongside `README.md` and `requirements.txt`. It is named `azure-pipelines.yml`. It is also visible in the VS Code Explorer after the file is created or pulled from GitHub.

### Why use a Microsoft-hosted agent?

A Microsoft-hosted agent provides a temporary build environment managed by Azure DevOps. For this first CI pipeline, it avoids the cost and administration of maintaining a dedicated build VM.

## 7. Security and operational practices

- Never commit GitHub tokens, passwords, personal access tokens, or other secrets.
- Do not publish the contents of authentication files or credential stores.
- Keep GitHub App permissions restricted to the required repository.
- Keep local virtual environments and generated caches out of source control.
- Use a Microsoft-hosted agent for this lab rather than provisioning an unnecessary VM.
- Review pipeline logs before sharing them publicly to ensure they do not contain secrets.

## 8. Evidence

Upload the Day 1 screenshot evidence PDF to:

```text
evidence/day-01/day-01-evidence.pdf
```

The evidence pack contains the screenshots captured during the Day 1 workflow, arranged in chronological order. It documents the local setup, GitHub authentication and push, Azure DevOps project and GitHub connection, YAML pipeline creation, successful pipeline run, and test results.

## 9. Day 1 completion checklist

- [x] Flask application and endpoint tests prepared.
- [x] GitHub CLI installed and verified.
- [x] GitHub CLI authenticated.
- [x] Application source pushed to GitHub.
- [x] Azure DevOps project opened.
- [x] GitHub repository connected to Azure Pipelines.
- [x] `azure-pipelines.yml` created and committed.
- [x] Microsoft-hosted Ubuntu agent configured.
- [x] Python 3.12 configured.
- [x] Dependencies installed by the pipeline.
- [x] Automated pytest tests executed.
- [x] JUnit test results generated and published.
- [x] Successful pipeline run verified: 2 passed, 0 failed.

**Day 1 outcome:** A working GitHub-to-Azure-DevOps continuous integration pipeline has been implemented and validated. The next lab builds on this foundation with enterprise Git workflows, pull requests, branch policies, and pipeline quality controls.
