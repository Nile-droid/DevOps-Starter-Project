# 🚀 DevOps Starter Project – Linux + Git + Docker + GitHub

This project demonstrates a modern DevOps workflow involving local development, version control with Git, containerization with Docker, and pushing the source code to GitHub.

## 🏗️ Architecture & Workflow Diagram

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'background': '#0d1117',
    'primaryColor': '#161b22',
    'primaryTextColor': '#c9d1d9',
    'primaryBorderColor': '#30363d',
    'lineColor': '#58a6ff',
    'secondaryColor': '#0d1117',
    'tertiaryColor': '#21262d',
    'clusterBkg': '#161b22',
    'clusterBorder': '#30363d',
    'fontSize': '15px',
    'edgeLabelBackground': '#0d1117'
  }
}}%%
flowchart LR
    classDef linux fill:#21262d,stroke:#f5a91a,stroke-width:2px,color:#c9d1d9,rx:8px,ry:8px
    classDef docker fill:#21262d,stroke:#0db7ed,stroke-width:2px,color:#c9d1d9,rx:8px,ry:8px
    classDef git fill:#21262d,stroke:#f14e32,stroke-width:2px,color:#c9d1d9,rx:8px,ry:8px
    classDef github fill:#21262d,stroke:#ffffff,stroke-width:2px,color:#c9d1d9,rx:8px,ry:8px

    subgraph LocalMachine ["🖥️ LOCAL MACHINE"]
        direction TB
        Dev["👩‍💻 Write Code<br/><i>Python/Flask App</i>"]:::linux
        Docker["🐳 Containerize<br/><i>Dockerfile build & run</i>"]:::docker
        
        Dev --> Docker
    end

    subgraph GitRepo ["🗃️ GIT"]
        direction TB
        Init["⚙️ git init"]:::git
        Track["📝 git add ."]:::git
        Commit["💾 git commit"]:::git
        
        Init --> Track --> Commit
    end

    subgraph RemoteGithub ["☁️ GITHUB"]
        direction TB
        GitHub["🐙 Remote Repo<br/><i>Code + Dockerfile</i>"]:::github
    end
    
    Docker -.-> Init
    Commit -. "git push" .-> GitHub
```

## 📂 Project Structure

* **`app.py`**: A Python Flask application that returns a JSON response containing the server's OS, hostname, and health status.
* **`requirements.txt`**: Specifies the Python dependencies (`Flask`).
* **`Dockerfile`**: Instructions to containerize the application.
* **`README.md`**: Project documentation.

## 🚀 How to Run Locally

### 1. Run with Python
Ensure you have Python installed.
```bash
pip install -r requirements.txt
python app.py
```
The app will be available at `http://localhost:5000/`.

### 2. Run with Docker
Ensure you have Docker installed on your machine.
```bash
# Build the Docker image
docker build -t devops-starter-app .

# Run the Docker container
docker run -p 5000:5000 devops-starter-app
```
Then visit `http://localhost:5000/` or `http://localhost:5000/health` in your browser.
