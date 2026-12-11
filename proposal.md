# Northstar: a pragmatic internal developer platform

## Executive summary

Northstar is a thin internal developer platform for a 180-person digital utility,
with roughly 45 software engineers across customer, field-operations, data, and
integration teams. Its first product is a paved path from service idea to a tested,
observable, documented deployment. The platform standardizes the repeated work while
leaving application teams in control of their code and runtime decisions.

The prototype in this repository demonstrates the first golden path. One command
generates a functional Python service with a health endpoint, Prometheus metrics,
unit tests, a GitHub Actions pipeline, a non-root Dockerfile, monitoring configuration,
and a README. It is deliberately small enough to understand and extend.

## Organization context

The fictional organization, GridWorks Energy, operates customer billing, outage
management, prepaid metering, and partner APIs. It has about 180 employees, 45
engineers, 8 product squads, and two platform engineers. Its current stack is Python
and FastAPI for new services, Node.js for some customer-facing applications,
PostgreSQL and Redis for state, GitHub for source control and CI, Docker/Kubernetes
for deployment, and Prometheus/Grafana for monitoring.

Today, a new service commonly starts from a copied repository or an old team's
project. Engineers manually add CI jobs, container settings, health checks, alerts,
ownership information, and deployment configuration. The result is inconsistent:
some services have no readiness endpoint, metrics use different names, CI runs
different quality checks, and ownership is unclear during incidents. Senior engineers
become an unofficial help desk for repository setup. Delivery is slowed by setup
rather than product risk.

Northstar will initially provide opinionated defaults, not a new abstraction layer.
Teams may eject from a template when they have a documented reason. The platform
team owns the defaults, security controls, and paved-path documentation; product
teams own business logic and service outcomes.

## Vision and goals

**Vision:** every team can safely create and operate a small production service in
minutes, with the important operational decisions visible at the start.

First six-month goals:

1. Cut service bootstrap time from a typical half-day to less than 15 minutes.
2. Make tests, CI, health, metrics, ownership, and service documentation standard
   in every new service on the path.
3. Reduce platform support requests about repository setup by 50%.
4. Give incident responders a predictable health and metrics contract.
5. Establish adoption and reliability evidence before expanding the platform.

Non-goals are replacing Kubernetes, hiding all infrastructure from engineers, or
building a universal internal cloud. Those would add operational cost before the
basic path is proven.

## Users and their needs

| Persona | Situation | Need | Northstar response |
| --- | --- | --- | --- |
| Product service developer | Builds a customer or billing API and wants to ship business behavior | A safe, fast starting point with little platform knowledge | One command, working example, tests, CI, health, metrics, and README |
| Experienced backend engineer | Owns several services and spends time reviewing repeated setup | Consistency and escape hatches without losing control | Versioned templates, visible generated files, and documented customization |
| Data/integration engineer | Creates scheduled or partner-facing workloads, often outside the default stack | A supported baseline and clear operational ownership | Service metadata, delivery checks, monitoring contract, and an extension request path |
| On-call engineer (secondary) | Troubleshoots a service built by another squad | Fast answers about status, ownership, and basic telemetry | Standard `/health`, `/metrics`, README, and later catalog integration |

## Prioritized golden paths

| Priority | Path | Impact | Initial success signal |
| --- | --- | --- | --- |
| 1 | Create a production-shaped HTTP service | Removes the most repeated setup and improves operability | 80% of new services use it; median setup under 15 minutes |
| 2 | Add a database-backed capability | Makes secure data access repeatable | A tested migration and secret pattern used by two squads |
| 3 | Ship a scheduled worker | Covers reconciliation and meter-ingestion jobs | Worker has retries, metrics, and an operational runbook |
| 4 | Add an external integration | Reduces unsafe bespoke partner integration | Time to first sandbox request under one day |
| 5 | Promote a service through environments | Makes release controls consistent | Deployment evidence and rollback instructions on every release |

The prototype implements path 1. Paths 2–5 should reuse its contracts rather than
be built as separate platforms.

## Prototype and developer experience

The command `python scripts/create_service.py payments-api --output generated`
creates a self-contained service. The generated service exposes `/` for a smoke
response, `/health` for readiness, and `/metrics` for Prometheus. It includes four
unit tests, a Python 3.12 CI/CD workflow, a minimal non-root container image,
Prometheus scrape configuration, and a service README. The demo is repeatable from
[`docs/demo.md`](docs/demo.md), with a visual flow in [`docs/demo.svg`](docs/demo.svg).

Execution evidence is captured in `docs/screenshots/`, alongside the repeatable demo.

Security is part of the default path: the service validates its name, avoids shell
execution, uses a non-root container user, runs CI on pull requests, and exposes no
credentials. Later iterations should add dependency scanning, secret management,
image signing, and authenticated production metrics where required. The prototype
does not claim that a local HTTP server is production-ready; it demonstrates the
contract and the reduction in setup work.

## Success metrics and targets

Metrics will be measured through the repository generator, a short developer survey,
and service inventory metadata. Baselines are captured during month one.

| Metric | Six-month target |
| --- | --- |
| Median time from service request to first local response | < 15 minutes |
| New services using the paved path | >= 80% |
| Generated services passing CI on first push | >= 90% |
| Services with health, metrics, and owner metadata | 100% of new path adopters |
| Platform setup/support tickets | 50% reduction |
| Developer satisfaction with starting a service | >= 4/5 |
| Critical security findings in template | 0 open findings older than 30 days |

We will not optimize for raw template count. Adoption, time saved, and fewer unsafe
defaults are the product outcomes.

## Six-month roadmap

| Period | Milestones | Exit evidence |
| --- | --- | --- |
| Months 1–3 (Q1) | Interview 8 engineers; baseline setup time; harden the HTTP template; add ownership metadata and security scanning; pilot with two squads | Two services created and operated by pilot teams; usability issues logged |
| Months 4–6 (Q2) | Add database and worker variants; add deployment promotion checks; publish runbooks; integrate service catalog; run an adoption review | Four squads using at least one path; targets reviewed with before/after data |

Each milestone has a working example and a named pilot owner. If adoption is below
50% after the pilot, the team will fix discoverability and workflow friction before
adding more templates.

## Recommended team

Start with a small product team: one product manager (0.5–1 allocation), one staff
platform engineer, two platform engineers, one developer-experience engineer, and
one security/reliability partner at 0.25 allocation. Pilot teams contribute one
engineer each for feedback, not permanent platform staffing.

The product manager owns discovery and outcome metrics. The staff engineer owns the
technical direction and contracts. Platform engineers maintain templates, CI, and
runtime integration. The developer-experience engineer owns documentation, examples,
and onboarding. Security/reliability reviews defaults and threat models. A weekly
pilot review and monthly adoption review keep the roadmap grounded in actual usage.

## Risks and decision

The main risks are creating a template nobody uses, making defaults too restrictive,
and treating generated code as permanently correct. Mitigations are a small pilot,
versioned templates, explicit escape hatches, ownership metadata, and quarterly
maintenance. Northstar should be approved for a two-squad pilot with the prototype
as the baseline, not launched as a broad mandatory standard.
