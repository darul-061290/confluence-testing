# Git, GitHub, and CI/CD: Getting Started Guide

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019377/Git+GitHub+and+CI+CD+Getting+Started+Guide</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1870882635</td></tr><tr><th>Space</th><td>ENGIS</td></tr><tr><th>Created</th><td>2026-07-14T13:38:59.808-04:00</td></tr><tr><th>Created by</th><td>Jared Rathbun</td></tr><tr><th>Last updated</th><td>2026-07-24T13:59:22.032-04:00</td></tr><tr><th>Last updated by</th><td>Jared Rathbun</td></tr><tr><th>Version</th><td>9</td></tr><tr><th>Placed under</th><td>Engineering</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

<span id="author"></span><span id="jared-rathbun"></span>

<table class="wrapped"><tbody><tr><th><strong>Author</strong></th><td><div class="content-wrapper"><span class="copied-mention">Jared Rathbun</span></div></td></tr><tr><th><strong>Target audience</strong></th><td>Engineers, Sys Admins, and contributors new to Git, GitHub, or our DevOps/CI-CD workflow — from complete beginners to those who know the basics but not our ADI Hub process.</td></tr><tr><th><strong>Objective</strong></th><td>Give readers a clear, practical understanding of how to use Git for version control, collaborate through GitHub, and ship code safely with DevOps/CI-CD — and set up new ADI Hub repositories with the correct teams and access.</td></tr></tbody></table>

# - [Getting Started with Git, GitHub & DevOps/CI-CD](#getting-started-with-git-github-devopsci-cd) - [Introduction: Why Version Control?](#introduction-why-version-control) - [Part 1 — Git Fundamentals](#part-1-git-fundamentals) - [What is Git?](#what-is-git) - [The core idea: commits](#the-core-idea-commits) - [Branches](#branches) - [The everyday Git workflow](#the-everyday-git-workflow) - [Merging vs. conflicts](#merging-vs-conflicts) - [Part 2 — GitHub: Collaboration on Top of Git](#part-2-github-collaboration-on-top-of-git) - [What is GitHub?](#what-is-github) - [Repositories (repos)](#repositories-repos) - [How do I work on a GitHub repository?](#how-do-i-work-on-a-github-repository) - [Creating a Branch from GitHub's UI](#creating-a-branch-from-githubs-ui) - [Fetching & Checking Out the Branch Locally](#fetching-checking-out-the-branch-locally) - [Pull Requests (PRs) — the heart of collaboration](#pull-requests-prs-the-heart-of-collaboration) - [Code review](#code-review) - [Issues & project boards](#issues-project-boards) - [GitHub Actions (a first look)](#github-actions-a-first-look) - [Part 4 — Creating a Repository in ADI Hub (Teams & Access)](#part-4-creating-a-repository-in-adi-hub-teams-access) - [Step 1 - Navigate to ADI Hub](#step-1-navigate-to-adi-hub) - [Step 2 - Navigate to "Create GitHub Repository" page](#step-2-navigate-to-create-github-repository-page) - [Step 3 - Enter the Repository Name](#step-3-enter-the-repository-name) - [Step 4 - Add the Admin Team](#step-4-add-the-admin-team) - [Step 5 - Add the Committers Team](#step-5-add-the-committers-team) - [Step 6 - Choose the Repository Template](#step-6-choose-the-repository-template) - [Step 7 - Assign Repository to GitHub App](#step-7-assign-repository-to-github-app) - [Step 8 - Create the Repository](#step-8-create-the-repository) - [Step 9 - Clone the Repository Locally](#step-9-clone-the-repository-locally) - [Quick Reference & Glossary](#quick-reference-glossary) - [Everyday Git commands](#everyday-git-commands) - [Glossary](#glossary)

# Getting Started with Git, GitHub & DevOps/CI-CD

> **How to use this guide** This is a beginner-to-intermediate walkthrough. If you're brand new, read top to bottom. If you already know Git, jump straight to the section you need using the Table of Contents. Each section builds on the one before it: **Git → GitHub → DevOps/CI-CD → our ADI Hub setup**.

---

## Introduction: Why Version Control?

Imagine a shared document where ten people edit at once, every change is tracked, you can rewind to any past version, and nothing is ever truly lost. That's version control — and **Git** is the tool the software world standardized on.

!!! info
    **Fun Fact** - Linux Torvalds (the creator of the Linux Kernel), created Git in around 10 days after he lost access to a proprietary tool, BitKeeper, while working on the Linux Kernel

This guide answers three questions in order:

- **Git** — how do I track and manage changes to code on my own machine?
- **GitHub** — how do my team and I collaborate on that code together?
- **DevOps / CI-CD** — how do we automatically test and ship that code safely?

> **INFO** You don't need to memorize commands. The goal of this guide is understanding *what* each tool does and *why* — the exact commands become muscle memory quickly once the concepts click.

---

## Part 1 — Git Fundamentals

### What is Git?

Git is a **distributed version control system**. It records snapshots of your project over time so you can track history, work on multiple things in parallel, and collaborate without overwriting each other's work. Git runs **locally on your computer** — it does not require the internet or GitHub to work.

!!! warning
    **Key distinction:** *Git* is the tool that tracks changes. *GitHub* (Part 2) is a website that hosts Git projects online so teams can share them. They are not the same thing.

### The core idea: commits

A **commit** is a saved snapshot of your project at a point in time, with a short message describing what changed.

A typical cycle looks like this:

1. You change some files.
2. You **stage** the changes you want to save (`git add`).
3. You **commit** them with a message (`git commit -m "Add login validation"`).

> **TIP** Write commit messages that explain *why*, not just *what*. "Fix bug" is weak. "Fix crash when user submits empty email" is useful to the next person (often future-you).

![image-2026-7-14_14-24-51.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-24-51.png)

### Branches

A **branch** is an independent line of work. It lets you build a feature or fix a bug without disturbing the stable code everyone else relies on. When your work is ready, you merge the branch back in.

```
main      ●───●───●────────────●  (stable, always working)
                \             /
feature/login    ●───●───●───●    (your work, merged back when done)
```

**Common branch types:**

<span id="branch"></span><span id="purpose"></span><span id="example-name"></span>

<table class="wrapped"><thead><tr><th>Branch</th><th>Purpose</th><th>Example name</th></tr></thead><tbody><tr><td><strong><code>main</code></strong></td><td>The single source of truth. Stable, deployable code lives here.</td><td><code>main</code></td></tr><tr><td><strong>Release Branch</strong></td><td>A release at a point in time. Typically branched off of main and prefixed with <code>rel/.</code> Typically combined with a semantic version.</td><td><code>rel/v1.0.0</code></td></tr><tr><td><strong>Hotfix branch</strong></td><td>An urgent fix to production, often branched off a release.</td><td><code>hotfix/payment-timeout</code></td></tr><tr><td><strong>Feature branch</strong></td><td>New functionality, branched off <code>main</code>.</td><td><code>feature/user-login</code></td></tr><tr><td><strong>Bugfix branch</strong></td><td>A fix for a known issue.</td><td><code>bugfix/null-email-crash</code></td></tr></tbody></table>

> **WARNING** Never commit directly to `main` on a shared project. Always branch, then merge back through a review (see Pull Requests in Part 2). This keeps `main` stable for everyone.

![image-2026-7-14_14-38-24.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-38-24.png)

### The everyday Git workflow

```
git checkout -b feature/my-thing   # create and switch to a new branch
# ...edit files...
git add .                          # stage your changes
git commit -m "Describe the change"# save a snapshot
git push origin feature/my-thing   # send the branch to GitHub
```

### Merging vs. conflicts

When two branches change the same lines differently, Git can't decide which wins — that's a **merge conflict**. Git pauses and asks you to choose. Conflicts are normal, not errors; you edit the marked sections, keep the correct code, and finish the merge.

> **INFO** Pulling the latest `main` into your branch often (`git pull origin main`) keeps conflicts small and manageable instead of letting them pile up.

---

## Part 2 — GitHub: Collaboration on Top of Git

### What is GitHub?

**GitHub** is a cloud platform that hosts Git repositories and adds a collaboration layer on top: a web UI, code review, issue tracking, permissions, and automation. If Git is the engine, GitHub is the shared garage where the whole team works on the car together.

> **INFO** Other platforms do the same job (GitLab, Bitbucket, Azure DevOps). The concepts here transfer directly. At ADI we use **ADI Hub**, to manage GitHub repositories — covered in Part 4.

### Repositories (repos)

A **repository** is a project's home on GitHub — all its code, history, branches, and settings in one place. You get a copy locally by **cloning** it (`git clone <url>`), and you sync with `push` (send up) and `pull` (bring down).

![image-2026-7-14_14-40-58.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-40-58.png)

#### How do I work on a GitHub repository?

In order to contribute to a GitHub repository, you must clone it locally.

- To do this, you use the `git clone <repo>` command in your terminal. For example, `git clone [git@github.com](mailto:git@github.com):adi-innersource/engis-jira-tools.git`
- To find the URL for the repository, use the green "Code" button on the repo home page

![image-2026-7-14_15-13-0.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-13-0.png)

- You may be asking, "how do I authenticate during cloning?" This is where SSH keys come in. To add an SSH key, follow these instructions:
  - [Generating a new key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account?platform=linux)
  - [Add the new key to your GitHub account](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)

### Creating a Branch from GitHub's UI

You don't always need the command line to create a branch. GitHub lets you create one directly from the web UI, which is handy when you're starting a piece of work from an issue or just want a branch to exist before you pull it down locally.

1. On the repository home page, click the **branch dropdown** (it usually shows `main` by default, near the top-left above the file list).
2. In the search box, type the name of the branch you want to create — for example, `feature/user-login`.
3. Because the branch doesn't exist yet, GitHub shows a **Create branch: feature/user-login from 'main'** option. Click it.
4. GitHub creates the branch off `main` and switches your view to it. The branch now lives on GitHub, but not yet on your machine.

![image-2026-7-20_15-48-13.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-20_15-48-13.png)

!!! info
    Follow the same branch naming conventions as the command line (`feature/`, `bugfix/`, `hotfix/`, `rel/`). See the branch types table in Part 1.

!!! warning
    Creating a branch in the UI only creates it *on GitHub*. Your local clone won't know about it until you fetch (see below).

### Fetching & Checking Out the Branch Locally

Once the branch exists on GitHub, you need to bring it down to your machine to start working. `git fetch` updates your local knowledge of what's on the remote without changing any of your files; `git checkout` (or `git switch`) then moves you onto the branch.

```
git fetch origin                    # update your local list of remote branches
git checkout feature/user-login     # switch to the branch (auto-tracks origin)
```

Git is smart enough to notice that `feature/user-login` exists on `origin` and will automatically create a local branch that **tracks** it, so future `git pull` and `git push` commands just work. On newer Git versions you can use the equivalent:

```
git switch feature/user-login       # modern equivalent of checkout for branches
```

> **TIP** If `git checkout` can't find the branch, your local repo hasn't seen it yet. Run `git fetch origin` again (or `git fetch --all`) and retry — you're almost always just missing a fetch.

!!! info
    **fetch vs. pull:** `git fetch` only downloads remote changes so you can see them; it doesn't touch your working files. `git pull` is `fetch` + `merge` — it fetches *and* updates your current branch in one step.

### Pull Requests (PRs) — the heart of collaboration

A **Pull Request** proposes merging your branch into another (usually `main`). It's where the team reviews, discusses, and approves changes *before* they land. A PR is not just a merge button — it's a conversation.

A healthy PR flow:

1. Push your feature branch to GitHub.
2. Open a PR describing **what** changed and **why**.
3. Teammates review, comment, and request changes.
4. Automated checks run (tests, linting — see Part 3).
5. Once approved and checks pass, the PR is **merged** into `main`.

> **TIP** Keep PRs small and focused. A 50-line PR gets a thorough review in minutes; a 2,000-line PR gets a rushed "looks good" and hides bugs.

### Code review

Reviewers read the proposed changes line by line, ask questions, and approve or request changes. Review catches bugs early, spreads knowledge across the team, and keeps the codebase consistent. It's a collaboration tool, not a judgment — expect (and welcome) comments on your PRs.

### Issues & project boards

**Issues** track bugs, tasks, and ideas. **Project boards** organize issues into columns (e.g., To Do → In Progress → Done) so the team can see status at a glance. PRs can link to issues so that merging a PR automatically closes the issue it resolves.

!!! warning
    While this is a useful feature in GitHub, you should instead use Jira to manage work.

### GitHub Actions (a first look)

**GitHub Actions** is GitHub's built-in automation. It runs workflows automatically when something happens — for example, running your tests every time a PR is opened. This is the bridge into CI/CD, which is covered here.

![image-2026-7-14_14-43-56.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-43-56.png)

![image-2026-7-14_14-45-14.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-45-14.png)

!!! info
    GitHub Actions are most commonly trigged in the event of PRs, meaning they are opened, closed, or merged into another branch.

---

## Part 4 — Creating a Repository in ADI Hub (Teams & Access)

In order to create a new GitHub repository, we use ADI Hub. ADI Hub uses GitHub's APIs to automatically template and provision a repo. To do this, follow these steps:

### Step 1 - Navigate to ADI Hub

Navigate to [GitHub](https://hub.analog.com/services/github) in your preferred web browser.

### Step 2 - Navigate to "Create GitHub Repository" page

![image-2026-7-14_14-58-44.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-58-44.png)

### Step 3 - Enter the Repository Name

Enter a clear and concise repository name and description. For example, engis-ansible-playbooks.

**NOTE:**Prefix your repository name with `engis-`

!!! info
    You should prefix your repository name with engis-

![image-2026-7-14_15-0-9.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-0-9.png)

### Step 4 - Add the Admin Team

Enter the admin team for the repository. Make sure to use "Existing Team" and not "New Team." A GitHub team has been created, **engineering-infra-services-admins.**

![image-2026-7-14_15-2-26.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-2-26.png)

### Step 5 - Add the Committers Team

Add the committer team to the repository. If you are not in the **engineering-infra-services-committers** team, reach out to one of the EngIS GitHub Admins.

![image-2026-7-14_15-3-49.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-3-49.png)

### Step 6 - Choose the Repository Template

Choose the "Standard ADI InnerSource Repository." You can use "Empty Repository", however that requires adding additional files once created.

![image-2026-7-14_15-8-4.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-8-4.png)

### Step 7 - Assign Repository to GitHub App

Assigning GitHub Apps is something you usually won't have to do. You can skip through this.

![image-2026-7-14_15-8-55.png](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-8-55.png)

### Step 8 - Create the Repository

Continue through the "Next" buttons. After a few seconds, a repository should be created. You can find it on GitHub by navigating to [https://github.com/adi-innersource/<repo-name>](https://github.com/orgs/adi-innersource/repositories).

### Step 9 - Clone the Repository Locally

Clone the repository locally and start contributing!

---

## Quick Reference & Glossary

### Everyday Git commands

<span id="command"></span><span id="what-it-does"></span>

<table class="wrapped"><thead><tr><th>Command</th><th>What it does</th></tr></thead><tbody><tr><td><code>git clone &lt;url&gt;</code></td><td>Copy a repository to your machine</td></tr><tr><td><code>git checkout -b &lt;branch&gt;</code></td><td>Create and switch to a new branch</td></tr><tr><td><code>git status</code></td><td>See what's changed and staged</td></tr><tr><td><code>git add &lt;file&gt;</code> / <code>git add .</code></td><td>Stage changes for commit</td></tr><tr><td><code>git commit -m "message"</code></td><td>Save a snapshot</td></tr><tr><td><code>git push origin &lt;branch&gt;</code></td><td>Upload your branch to GitHub</td></tr><tr><td><code>git pull origin main</code></td><td>Bring the latest <code>main</code> into your branch</td></tr><tr><td><code>git merge &lt;branch&gt;</code></td><td>Combine another branch into your current one</td></tr></tbody></table>

### Glossary

<span id="term"></span><span id="meaning"></span>

<table class="wrapped"><thead><tr><th>Term</th><th>Meaning</th></tr></thead><tbody><tr><td><strong>Repository (repo)</strong></td><td>A project and its full history</td></tr><tr><td><strong>Commit</strong></td><td>A saved snapshot with a message</td></tr><tr><td><strong>Branch</strong></td><td>An independent line of work</td></tr><tr><td><strong><code>main/master</code></strong></td><td>The primary, stable branch. Master is going away, main is the new standard</td></tr><tr><td><strong>Merge</strong></td><td>Combining one branch into another</td></tr><tr><td><strong>Merge conflict</strong></td><td>When Git needs you to resolve competing changes</td></tr><tr><td><strong>Pull Request (PR)</strong></td><td>A proposal to merge, reviewed by the team</td></tr><tr><td><strong>Code review</strong></td><td>Teammates checking a PR before merge</td></tr><tr><td><strong>CI (Continuous Integration)</strong></td><td>Automated build + test on every change</td></tr><tr><td><strong>CD (Continuous Delivery/Deployment)</strong></td><td>Automated release of validated code</td></tr><tr><td><strong>Pipeline</strong></td><td>The automated sequence from commit to deployment</td></tr><tr><td><strong>GitHub Team</strong></td><td>A group granted a permission level on a repo</td></tr></tbody></table>
