
# Code Review Playbook

Use this reference when reviewing source code, scripts, APIs, applications or software projects.

## 1. Correctness

Check:

- Does the code do what its name and documentation claim?
- Are calculations correct?
- Are conditions and comparisons correct?
- Are values converted safely?
- Are return values handled correctly?
- Are errors swallowed?
- Are important operations skipped?
- Are there unreachable code paths?
- Are there hidden assumptions about execution order?

Look for:
- Off-by-one errors.
- Null and undefined values.
- Incorrect defaults.
- Incorrect boolean logic.
- Mutable shared state.
- Incorrect async behavior.
- Timezone and date errors.
- Floating-point mistakes.
- Encoding problems.

## 2. Input Handling

Test mentally and, where possible, through actual tests:

- Empty input.
- Null values.
- Missing fields.
- Wrong types.
- Unexpected formats.
- Very large inputs.
- Unicode.
- Duplicate values.
- Malformed input.
- Negative values.
- Boundary values.

Never assume users provide clean input.

## 3. Error Handling

Check:

- Are failures caught at the correct level?
- Are useful error messages returned?
- Can the application recover?
- Are resources closed after failures?
- Are retries safe?
- Can retry loops run forever?
- Are failed operations reported?
- Can partial operations corrupt data?

Do not recommend catching every error and ignoring it.

## 4. Async and Concurrency

Look for:

- Race conditions.
- Shared-state conflicts.
- Missing awaits.
- Unhandled promise rejections.
- Deadlocks.
- Unsafe background tasks.
- Duplicate requests.
- Missing cancellation.
- Incorrect transaction boundaries.
- Out-of-order responses.

## 5. Performance

Look for:

- Repeated database queries.
- N+1 query patterns.
- Unnecessary loops.
- Repeated expensive calculations.
- Large objects copied unnecessarily.
- Memory leaks.
- Unbounded queues.
- Missing pagination.
- Excessive network requests.
- Blocking operations.

Do not recommend caching without understanding invalidation and consistency.

Do not optimize based on guesses. Identify likely bottlenecks and suggest measurements.

## 6. Maintainability

Check:

- Are names clear?
- Are functions doing too many things?
- Is logic duplicated?
- Are abstractions justified?
- Are dependencies necessary?
- Is configuration scattered?
- Are comments accurate?
- Can tests isolate important behavior?

Do not demand a design pattern just because one exists.

## 7. Testing

Check whether tests cover:

- Main success paths.
- Failure paths.
- Boundary conditions.
- Invalid input.
- Permissions.
- Integration behavior.
- Regression scenarios.

A test that only checks that a function returns something is weak if its important behavior is untested.

## 8. Review Output

For every finding, show:

- Severity.
- Confidence.
- File and line.
- Problem.
- Reproduction scenario.
- Impact.
- Recommended correction.

Separate actual bugs from style suggestions.
