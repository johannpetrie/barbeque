
# Architecture Review Playbook

Use this reference to stress-test software structure, infrastructure, services and system design.

## 1. System Boundaries

Check:

- Are responsibilities clearly separated?
- Are components doing too many things?
- Are boundaries based on real responsibilities?
- Is business logic mixed with infrastructure?
- Are services unnecessarily dependent on each other?

A clean architecture is not automatically a good architecture. It must solve a real problem.

## 2. Dependencies

Check:

- Which components depend on which others?
- Are there circular dependencies?
- Are external services critical?
- Can one failure spread through the system?
- Are dependencies replaceable?
- Are there unnecessary layers?

Identify dependencies that create unnecessary failure points.

## 3. Data Flow

Trace important data:

1. Where does it enter?
2. Where is it validated?
3. Where is it stored?
4. Which components modify it?
5. Who can read it?
6. Where does it leave the system?

Check for:
- Duplicate sources of truth.
- Inconsistent state.
- Missing validation.
- Lost updates.
- Incorrect transaction boundaries.
- Data synchronization failures.

## 4. Reliability

Check:

- Single points of failure.
- Retry behavior.
- Timeouts.
- Circuit breakers where justified.
- Backup and recovery.
- Graceful degradation.
- Health checks.
- Monitoring.
- Failure isolation.

Retries must not create duplicate payments, orders or other irreversible actions.

## 5. Scalability

Consider:

- More users.
- More requests.
- More stored data.
- More background jobs.
- More concurrent operations.
- More external dependencies.

Identify actual scaling constraints.

Do not recommend microservices, queues, caching or distributed systems without a clear reason.

## 6. Deployment

Check:

- Environment separation.
- Configuration management.
- Secret handling.
- Database migrations.
- Rollback strategy.
- Deployment ordering.
- Health verification.
- Build reproducibility.

A deployment plan that works only when everything goes right is incomplete.

## 7. Maintainability

Check:

- Can a new developer understand the system?
- Are responsibilities clear?
- Is configuration documented?
- Are interfaces stable?
- Are changes localized?
- Are important decisions documented?
- Are operational procedures clear?

## 8. Cost and Complexity

Consider:

- Infrastructure costs.
- External API costs.
- Maintenance burden.
- Developer time.
- Operational overhead.
- Monitoring costs.
- Vendor lock-in.

Identify complexity that has no measurable benefit.

## 9. Architecture Output

For important issues, provide:

- Current design.
- Weakness.
- Failure scenario.
- Impact.
- Proposed improvement.

Use a simple diagram when it makes the issue easier to understand.

Prefer the smallest architecture that reliably meets the requirements.
