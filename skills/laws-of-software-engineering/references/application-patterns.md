# Application Patterns

Use this file to map a user request to a small starting set of likely laws before reading the specific source pages.

## Architecture Review

Use when the user is reviewing boundaries, abstractions, interfaces, microservices, distributed systems, or migration plans.

Start with:
- `conways-law`
- `galls-law`
- `law-of-leaky-abstractions`
- `hyrums-law`
- `cap-theorem`
- `fallacies-of-distributed-computing`
- `teslers-law`

## Planning, Delivery, and Estimation

Use when the user is discussing deadlines, scope, schedule pressure, planning quality, roadmap tradeoffs, or delivery metrics.

Start with:
- `brooks-law`
- `hofstadters-law`
- `parkinsons-law`
- `ninety-ninety-rule`
- `goodharts-law`
- `gilbs-law`
- `premature-optimization`

## Code Quality and Maintainability

Use when the user is asking about messy code, testing strategy, defect patterns, technical debt, or maintainability.

Start with:
- `boy-scout-rule`
- `broken-windows-theory`
- `technical-debt`
- `testing-pyramid`
- `kernighans-law`
- `pesticide-paradox`
- `lehmans-laws`

## Performance and Scale

Use when the user is discussing bottlenecks, throughput, capacity, concurrency, optimization, or growth.

Start with:
- `premature-optimization`
- `pareto-principle`
- `amdahls-law`
- `gustafsons-law`
- `metcalfes-law`
- `law-of-leaky-abstractions`

## Team Design and Org Dynamics

Use when the user is asking about communication structure, staffing, ownership, knowledge silos, coordination overhead, or management failures.

Start with:
- `conways-law`
- `brooks-law`
- `dunbars-number`
- `bus-factor`
- `ringelmann-effect`
- `prices-law`
- `peter-principle`
- `dilbert-principle`

## Design Simplicity and Extensibility

Use when the user is discussing overengineering, coupling, duplication, extensibility, or confusing APIs.

Start with:
- `yagni`
- `kiss-principle`
- `dry-principle`
- `solid-principles`
- `law-of-demeter`
- `principle-of-least-astonishment`
- `second-system-effect`

## Decision Quality and Strategy

Use when the user is dealing with hype, sunk costs, poor reasoning, prioritization, strategic bets, or framing problems.

Start with:
- `occams-razor`
- `first-principles-thinking`
- `inversion`
- `sunk-cost-fallacy`
- `confirmation-bias`
- `map-is-not-the-territory`
- `hype-cycle-amaras-law`
- `lindy-effect`
- `pareto-principle`

## Useful Pairings

- `premature-optimization` + `pareto-principle`: identify hotspots before tuning
- `conways-law` + `galls-law`: evolve architecture by evolving team shape and system shape together
- `kiss-principle` + `solid-principles`: balance simplicity against disciplined modularity
- `brooks-law` + `bus-factor`: avoid both late-project staffing spikes and fragile ownership concentration
- `law-of-leaky-abstractions` + `hyrums-law`: expect both abstraction failure and user dependence on behavior
