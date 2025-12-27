# Technical Rules & Constraints

## Locked Stack
- Backend: FastAPI
- ORM: SQLAlchemy
- DB: PostgreSQL
- Auth: JWT + Refresh Tokens
- Package Manager: Poetry
- Frontend: React + Vite + TypeScript
- State: Zustand (global), TanStack Query (server state)
- Styling: CSS Modules or Tailwind (one, chosen once)
- Containers: Docker, docker-compose (dev)

## Architecture
- Modular monolith
- REST APIs only
- Tenant isolation via tenant_id
- No microservices
- Frontend consumes backend strictly via documented REST contracts

## Backend Rules (Strict)
- No business logic in routers
- Routers: request/response + auth + dependency wiring only
- Services:
  - Contain business rules
  - Stateless
  - Transaction-aware
- Repositories:
  - DB access only
  - No business logic
- Pydantic schemas for all IO
- Type hints required everywhere
- Explicit error types (domain vs infra)

## Security
- Password hashing (bcrypt or argon2 only)
- No secrets in code or repo
- Env-based configuration only
- JWT access + refresh rotation
- Tenant isolation enforced at query level
- Audit logs for sensitive actions

## Testing
- pytest mandatory
- Unit tests for services
- API tests for critical flows

# Frontend – Production Readiness Rules (Non-Negotiable)

## Frontend Architecture
- Feature-based folder structure
- Clear separation: features / shared / core
- Server state only via TanStack Query
- UI/global state via Zustand

## UI & UX Quality Bar
- Enforced design system (tokens)
- Responsive layouts
- Accessible components
- No arbitrary styles

## Forms & UX
- Client + server validation
- Skeleton loaders
- Error & empty states
- Confirm destructive actions

## Performance
- Code splitting
- Lazy routes
- Memoization where justified

## Definition of DONE
- Polished UX
- Responsive & accessible
- Error/loading states
- Tests added where critical