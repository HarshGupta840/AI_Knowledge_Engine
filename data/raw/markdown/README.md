# TechNova Internal Knowledge Base

This is a fictional company documentation corpus for the Enterprise Knowledge Intelligence Engine (RAG) project.

## Contents
- `company/`: company and organization context
- `service_docs/`: individual service responsibilities and dependencies
- `architecture/`: system topology and dependency direction
- `runbooks/common/`: procedures shared across services
- `runbooks/<service>/`: service-specific operational procedures
- `postmortems/`: historical incident records
- `policies/`: internal policy examples

## Important data conventions
- All services, teams, users, and incidents are synthetic.
- Service IDs and team ownership match the project's PostgreSQL seed data.
- Service dependency direction is written as `A depends on B`.
- The initial service dependency records are:
  - Order Management Service depends on Payment Service.
  - Order Management Service depends on Inventory Service.
  - Payment Service depends on Authentication Service.
  - Payment Service depends on Notification Service.
- A service receiving a request does not automatically mean it is a recorded dependency. For example, Notification Service receives events from Payment Service.
- Incident IDs correspond to the initial database seed data: `INC-001` through `INC-005`.

## Use in the RAG project
These Markdown files are source documents. The ingestion pipeline will later:
1. discover files,
2. extract text and metadata,
3. split text into chunks,
4. generate embeddings,
5. store chunks and metadata in the vector database,
6. extract entities and relationships for the knowledge graph.

The PostgreSQL database remains the authoritative source for structured service, team, incident, user, and document metadata. Do not treat this documentation as a replacement for those structured records.

## Suggested next step
Copy the `data/raw/markdown/` directory into your project under `data/raw/markdown/`. Then we can register the documents in PostgreSQL and build the ingestion pipeline.
