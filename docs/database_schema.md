# Enterprise Knowledge Intelligence Engine

## Database Entity Relationship Diagram

This diagram represents the initial PostgreSQL database schema.

```mermaid
erDiagram
    TEAMS {
        varchar team_id PK
        varchar team_name
        text description
    }

    SERVICES {
        varchar service_id PK
        varchar service_name
        varchar owner_team_id FK
        service_status status
        service_criticality criticality
    }

    SERVICE_DEPENDENCIES {
        varchar dependency_id PK
        varchar source_service_id FK
        varchar target_service_id FK
    }

    INCIDENTS {
        varchar incident_id PK
        varchar title
        incident_severity severity
        incident_status status
    }

    INCIDENT_AFFECTED_SERVICES {
        varchar incident_id PK, FK
        varchar service_id PK, FK
        text impact_description
    }

    DOCUMENTS {
        varchar document_id PK
        varchar title
        document_type document_type
        text storage_uri
        document_access_level access_level
    }

    DOCUMENT_RELATED_SERVICES {
        varchar document_id PK, FK
        varchar service_id PK, FK
    }

    USERS {
        varchar user_id PK
        varchar username
        varchar email
        boolean is_active
    }

    USER_TEAM_MEMBERSHIPS {
        varchar user_id PK, FK
        varchar team_id PK, FK
        team_role role
    }

    TEAMS ||--o{ SERVICES : owns
    SERVICES ||--o{ SERVICE_DEPENDENCIES : source
    SERVICES ||--o{ SERVICE_DEPENDENCIES : target
    INCIDENTS ||--o{ INCIDENT_AFFECTED_SERVICES : has
    SERVICES ||--o{ INCIDENT_AFFECTED_SERVICES : affected
    DOCUMENTS ||--o{ DOCUMENT_RELATED_SERVICES : describes
    SERVICES ||--o{ DOCUMENT_RELATED_SERVICES : documented_in
    USERS ||--o{ USER_TEAM_MEMBERSHIPS : has
    TEAMS ||--o{ USER_TEAM_MEMBERSHIPS : includes
```
