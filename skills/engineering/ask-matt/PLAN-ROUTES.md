# Choosing the next step for a feature

Use the agreed scope, acceptance criteria, verification work and existing records. Respect the user's requested workflow and project requirements. Reuse settled answers. File, line and token counts alone do not determine the route.

## Check readiness first

- Documentation only: finish with the summary. Omit build advice.
- If an experiment can settle the blocking choice, recommend `/prototype` and name what to compare. If the design itself needs several sessions to resolve interdependent decisions, recommend `/wayfinder`. A long implementation alone does not qualify.
- For any other blocker, identify the missing fact or user decision and what it blocks. Resolve it before recommending implementation. A deferred choice outside the agreed scope does not block it.

## For an agreed plan

Weigh two needs independently. Count only what existing sources and approved work do not already cover.

- **Spec**: Would a later session or another person lose important rationale, compatibility constraints or acceptance criteria without a durable shared record?
- **Tickets**: Would separate, independently verifiable outcomes help manage dependencies, ownership or risk, or keep each change and its verification within one session? Splitting by code layer alone adds no value.

| What the plan still needs | Recommend |
| --- | --- |
| Neither, and implementation through verification fits now | `/implement` |
| A spec for one executable outcome | `/to-spec` → `/implement` |
| Tickets from the plan or an existing spec | `/to-tickets` |
| Both a shared spec and tickets | `/to-spec` → `/to-tickets` |

If one inseparable outcome cannot fit now, identify what must carry into a fresh session before implementation. Preserve missing decisions in a spec if needed.

Give one route in the user's language with the command to run first and one concrete reason from the plan. Name any prerequisite. Each arrow indicates a later, separately requested step. Stop at advice.
