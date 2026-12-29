# Diagrams

## Database

```mermaid
erDiagram
    sites ||--o{ devices : has
    sites ||--o{ vlans : has
    roles ||--o{ devices : classifies
    manufacturers ||--o{ devices : makes
    devices ||--o{ interfaces : has
    vlans ||--o{ interfaces : carries
    vlans ||--o{ prefixes : contains
    prefixes ||--o{ ip_addresses : contains
    interfaces ||--o{ ip_addresses : has
    ip_addresses |o--o| devices : "primary IP of"
    interfaces ||--o| links : "end A"
    interfaces ||--o| links : "end B"
```

An interface can be in only one link, whether as end A or end B (enforced by triggers).

## Application layers

```mermaid
flowchart TD
    user[User command] --> main[main.py]
    main --> services[services: validation, errors, provisioning]
    main --> repos[repositories]
    services --> repos
    repos --> models[models]
    repos --> queries[queries.py]
    queries --> sql[CRUD query file]
    repos --> db[(MySQL)]
```