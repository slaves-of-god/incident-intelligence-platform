# Folder Structure

```text
backend/
  app/api/               FastAPI routers and dependencies
  app/core/              configuration, security, logging
  app/domain/            SQLAlchemy domain models
  app/infrastructure/    database, repositories, search integrations
  app/schemas/           Pydantic request and response models
  app/services/          business logic and orchestration
  tests/                 unit and integration tests
frontend/
  app/                   Next.js App Router pages
  components/            UI and dashboard components
  lib/                   API client and utilities
  types/                 TypeScript domain types
infra/
  elasticsearch/         search index templates
docs/                    architecture and delivery documentation
output/pdf/              generated interview guide
```

