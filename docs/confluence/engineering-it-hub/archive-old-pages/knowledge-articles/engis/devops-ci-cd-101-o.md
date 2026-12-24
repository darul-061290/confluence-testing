# DevOps + CI/CD 101 - Overview and Getting Started

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337022983/DevOps+CI+CD+101+-+Overview+and+Getting+Started</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1880674249</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2026-07-14T14:49:12.534-04:00</td></tr><tr><th>Created by</th><td>Jared Rathbun</td></tr><tr><th>Last updated</th><td>2026-08-05T10:08:29.557-04:00</td></tr><tr><th>Last updated by</th><td>Jared Rathbun</td></tr><tr><th>Version</th><td>7</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

<span id="author"></span><span id="jared-rathbun"></span>

<table class="wrapped"><tbody><tr><th><strong>Author</strong></th><td><div class="content-wrapper"><span class="copied-mention">Jared Rathbun</span></div></td></tr><tr><th><strong>Target audience</strong></th><td>Engineers, Sys Admins, and contributors new to Git, GitHub, or our DevOps/CI-CD workflow — from complete beginners to those who know the basics.</td></tr><tr><th><strong>Objective</strong></th><td>Give readers a clear, practical understanding of how to use DevOps/CI-CD practices and integrate into your daily development flow.</td></tr></tbody></table>

## - [What is DevOps?](#what-is-devops) - [CI/CD explained](#cicd-explained) - [From commit to production: the pipeline](#from-commit-to-production-the-pipeline) - [Environments](#environments) - [Why this matters](#why-this-matters) - [Core DevOps practices](#core-devops-practices) - [Common CI/CD tools](#common-cicd-tools) - [Pipeline as code: a minimal example](#pipeline-as-code-a-minimal-example) - [Best Practices](#best-practices) - [Git & commit hygiene](#git-commit-hygiene) - [Branching strategy](#branching-strategy) - [Pull requests & code review](#pull-requests-code-review) - [CI/CD best practices](#cicd-best-practices) - [Security (DevSecOps)](#security-devsecops)

## What is DevOps?

**DevOps** is a culture and set of practices that unite software **development (Dev)** and **operations (Ops)** so teams can build, test, and release software faster and more reliably. Where Git and GitHub manage the *code*, DevOps automates everything *around* the code: testing, building, deploying, and monitoring.

Think of it as taking source control one step further: instead of stopping at "the code is merged," DevOps asks "how does merged code get safely and automatically deployed?"

## CI/CD explained

CI/CD is the automated pipeline at the center of DevOps. It has two halves:

<span id="term"></span><span id="stands-for"></span><span id="what-it-does"></span>

<table class="wrapped"><thead><tr><th>Term</th><th>Stands for</th><th>What it does</th></tr></thead><tbody><tr><td><strong>CI</strong></td><td><strong>Continuous Integration</strong></td><td>Automatically builds and <strong>tests</strong> every change as it's merged, so bugs are caught immediately — not weeks later.</td></tr><tr><td><strong>CD</strong></td><td><strong>Continuous Delivery / Deployment</strong></td><td>Automatically <strong>packages and releases</strong> validated code to environments (test → staging → production).</td></tr></tbody></table>

> **INFO** **Continuous Delivery** = code is always *ready* to deploy with a human approving the final push. **Continuous Deployment** = every passing change deploys automatically, no manual step. Teams pick based on how much control they need over releases.

## From commit to production: the pipeline

Here's how it all connects — this is where Git, GitHub, and DevOps come together:

```
  Developer          GitHub                 CI/CD Pipeline                Environments
 ┌─────────┐      ┌───────────┐      ┌──────────────────────────┐      ┌──────────────┐
 │  git    │─────▶│  Pull     │─────▶│ 1. Build                 │─────▶│  Test        │
 │  push   │      │  Request  │      │ 2. Run automated tests   │      │  Staging     │
 └─────────┘      │  + review │      │ 3. Lint / security scan  │      │  Production  │
                  └───────────┘      │ 4. Package artifact      │      └──────────────┘
                                     └──────────────────────────┘
                    If any step fails, the pipeline stops and flags the PR.
```

1. **Commit & push** — a developer pushes a branch (Part 1).
2. **Pull Request** — the change is proposed and reviewed (Part 2).
3. **CI runs automatically** — the pipeline builds the code and runs tests, linting, and security scans.
4. **Merge** — if everything is green and the PR is approved, it merges to `main`.
5. **CD deploys** — the validated build moves through environments toward production.

> **TIP** The whole point: a broken change gets caught by automation *before* it reaches users. The pipeline is your safety net.

## Environments

Code typically flows through staged environments so problems surface before customers see them:

- **Development / Test** — where new code is validated automatically.
- **Staging** — a production-like rehearsal environment for final checks.
- **Production** — the live environment real users interact with.

![image-2026-8-5_10-8-24.png](https://analog.atlassian.net/wiki/download/attachments/337022983/image-2026-8-5_10-8-24.png)

## Why this matters

Without CI/CD, releasing is manual, slow, and error-prone. With it, teams ship small changes frequently and confidently, catch bugs in minutes, and recover from problems quickly. That reliability is the payoff of connecting good Git habits to good automation.

## Core DevOps practices

CI/CD is the engine, but a few surrounding practices are what make it dependable at scale:

<span id="practice"></span><span id="what-it-means"></span><span id="why-it-matters"></span>

<table class="wrapped"><thead><tr><th>Practice</th><th>What it means</th><th>Why it matters</th></tr></thead><tbody><tr><td><strong>Infrastructure as Code (IaC)</strong></td><td>Servers, networks, and cloud resources are defined in version-controlled files (e.g. Terraform, CloudFormation) instead of clicked together by hand.</td><td>Environments become reproducible, reviewable, and easy to rebuild — no "works on that one server" mystery.</td></tr><tr><td><strong>Automated testing</strong></td><td>Unit, integration, and end-to-end tests run on every change in CI.</td><td>Confidence that new code didn't break existing behavior.</td></tr><tr><td><strong>Monitoring &amp; observability</strong></td><td>Metrics, logs, and traces (e.g. Prometheus, Grafana, Datadog) show how the system behaves in production.</td><td>You detect problems from data, not from angry users.</td></tr><tr><td><strong>Configuration management</strong></td><td>App settings and secrets are managed centrally and per-environment, kept out of source code.</td><td>The same artifact runs everywhere; only config changes.</td></tr><tr><td><strong>Containerization</strong></td><td>Apps are packaged with their dependencies (e.g. Docker) and often orchestrated (e.g. Kubernetes).</td><td>Consistent behavior from a laptop to production.</td></tr></tbody></table>

## Common CI/CD tools

You don't need to know all of these, but you'll hear them referenced constantly:

<span id="category"></span><span id="examples"></span>

<table class="wrapped"><thead><tr><th>Category</th><th>Examples</th></tr></thead><tbody><tr><td>Pipeline / CI runners</td><td>GitHub Actions, GitLab CI, Jenkins, CircleCI, Azure DevOps</td></tr><tr><td>Containers &amp; orchestration</td><td>Docker, Kubernetes, Helm</td></tr><tr><td>Infrastructure as Code</td><td>Terraform, Pulumi, AWS CloudFormation, Ansible</td></tr><tr><td>Artifact / package registries</td><td>GitHub Packages, Artifactory, Cloudsmith, Docker Hub, npm, PyPI</td></tr><tr><td>Monitoring &amp; alerting</td><td>Prometheus, Grafana, Datadog, PagerDuty</td></tr></tbody></table>

## Pipeline as code: a minimal example

Modern pipelines are themselves defined in version-controlled files that live alongside your code. Here's a stripped-down GitHub Actions workflow that runs on every pull request:

```
name: CI

on:
  pull_request:
    branches: [ main ]

jobs:
  build-and-test:
    runs-on: arc
    steps:
      - uses: actions/checkout@v4
      - name: Install dependencies
        run: npm ci
      - name: Lint
        run: npm run lint
      - name: Run tests
        run: npm test
      - name: Build
        run: npm run build
```

> **INFO** Because the pipeline definition lives in the repo, changes to *how* you build and test go through the same review process as changes to the code itself.

## Best Practices

Good tooling only pays off with good habits. These conventions keep the whole workflow — from commit to production — fast, safe, and easy to reason about.

### Git & commit hygiene

- **Commit small and often.** Small, focused commits are easier to review, test, and revert than one giant change.
- **Write meaningful messages.** Explain *why*, not just *what*. A common convention is `type: short summary` (e.g. `fix: handle null user in login flow`).
- **One logical change per branch.** Keep unrelated work on separate branches so PRs stay scoped.
- **Never commit secrets.** Keep API keys, passwords, and tokens out of the repo — use environment variables or a secrets manager, and add sensitive paths to `.gitignore`.
- **Pull before you push.** Sync with `main` regularly to avoid painful merge conflicts.

### Branching strategy

The simplest branching model is GitHub Flow. Apply it consistently across your repo/team.

<span id="model"></span><span id="how-it-works"></span><span id="best-for"></span>

<table class="wrapped"><thead><tr><th>Model</th><th>How it works</th><th>Best for</th></tr></thead><tbody><tr><td><strong>GitHub Flow</strong></td><td>A branch per feature/fix, merged via PR after review and green CI.</td><td>Most teams — simple and PR-centric.</td></tr></tbody></table>

> **TIP** Protect `main` with branch rules: require PR reviews, passing CI checks, and up-to-date branches before merging. This stops broken or unreviewed code from ever reaching your primary branch.

### Pull requests & code review

- **Keep PRs small.** Aim for something a reviewer can read in 10–15 minutes. Large PRs get rubber-stamped.
- **Describe the change.** Say what it does, why, and how to test it. Link the related ticket or issue.
- **Review kindly and concretely.** Comment on the code, not the person; suggest specific improvements.
- **Don't merge red.** All CI checks should pass before merge — no exceptions "just this once."

### CI/CD best practices

- **Keep pipelines fast.** Slow pipelines get ignored or bypassed. Cache dependencies and run tests in parallel.
- **Fail fast.** Put quick checks (lint, unit tests) first so obvious problems surface in seconds.
- **Build once, promote the same artifact.** Don't rebuild per environment — deploy the exact artifact that passed testing to staging and production.
- **Automate rollbacks.** Make reverting a bad deploy a one-click (or automatic) action.
- **Make it reproducible.** Pin dependency versions so the same commit always builds the same way.
- **Treat pipeline config as code.** Review changes to the pipeline like any other code change.

### Security (DevSecOps)

Security works best when it's built into the pipeline rather than bolted on at the end — often called **"shifting left."**

- **Scan dependencies** for known vulnerabilities automatically (e.g. Dependabot, Snyk).
- **Run static analysis (SAST)** in CI to catch insecure patterns before merge (e.g. BlackDuck, Sonarqube).
- **Manage secrets properly** with a vault or the platform's secret store — never in code, logs, or CI output.
- **Apply least privilege** to pipeline and deploy credentials — grant only what each job needs.
- **Keep an audit trail.** Every deploy should be traceable to a commit, a PR, and an approver.

> **INFO** A key DevOps mindset shift: security and quality are shared responsibilities baked into everyday workflow — not a final gate owned by a separate team.
