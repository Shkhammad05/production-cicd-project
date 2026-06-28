```mermaid
graph TD
    Client[🌐 Client Request] -->|HTTPS / Port 443| AppService[☁️ Azure App Service]
    
    subgraph AppServiceContainer [Linux Web App for Containers Workspace]
        direction TB
        Router[🛣️ API Router Middleware] --> Schemas[📐 Pydantic Validation Schemas]
        Schemas --> CRUD[🗄️ CRUD Operations Layer]
        CRUD --> ORM[🧬 SQLAlchemy ORM Models]
    end

    AppService -->|Runs Production Image| Router
    ORM -->|Persistent Transactions| SQLite[(💾 SQLite DB Volume)]
    AppServiceContainer -->|Telemetry Stream| Monitor[📊 Azure Monitor & App Insights]

    classDef azure fill:#0078d4,stroke:#033,color:#fff,stroke-width:2px;
    classDef app fill:#1f2328,stroke:#333,color:#fff,stroke-width:1px;
    classDef data fill:#2ea44f,stroke:#222,color:#fff,stroke-width:1px;
    
    class AppService,Monitor azure;
    class Router,Schemas,CRUD,ORM app;
    class SQLite data;