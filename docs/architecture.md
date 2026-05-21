# Architecture

## Layers

```text
apps/api          FastAPI endpoints and HTTP composition
apps/web          static dashboard
src/domain        Pydantic domain contracts
src/application   use cases: workspace, KB, orchestration
src/infrastructure SQLite, filesystem, skill loader
skills/           SkillHub safe skill documents
```

## Coupling Rules

- Domain models do not import infrastructure.
- Application services depend on domain contracts and adapter interfaces.
- Infrastructure owns SQLite and file system details.
- API layer composes use cases; it should not contain domain logic.
- Skill documents are read-only runtime inputs.
