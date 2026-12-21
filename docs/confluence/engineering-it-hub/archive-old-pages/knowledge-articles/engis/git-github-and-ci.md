# Git, GitHub, and CI/CD: Getting Started Guide

**Original:** <https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337019377/Git+GitHub+and+CI+CD+Getting+Started+Guide>

|  |  |
| --- | --- |
| Source system | Confluence |
| Source page ID | 1870882635 |
| Space | ENGIS |
| Created | 2026-07-14T13:38:59.808-04:00 |
| Created by | Jared Rathbun |
| Last updated | 2026-07-24T13:59:22.032-04:00 |
| Last updated by | Jared Rathbun |
| Version | 9 |
| Placed under | Engineering |
| Copied at | 2026-10-07T11:43:02 |

*This page is a read-only copy. Edits belong on the original.*

|  |  |
| --- | --- |
| **Author** | Jared Rathbun |
| **Target audience** | Engineers, Sys Admins, and contributors new to Git, GitHub, or our DevOps/CI-CD workflow — from complete beginners to those who know the basics but not our ADI Hub process. |
| **Objective** | Give readers a clear, practical understanding of how to use Git for version control, collaborate through GitHub, and ship code safely with DevOps/CI-CD — and set up new ADI Hub repositories with the correct teams and access. |

# 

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

*[attachment not copied: image-2026-7-14\_14-24-51.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-24-51.png)

### Branches

A **branch** is an independent line of work. It lets you build a feature or fix a bug without disturbing the stable code everyone else relies on. When your work is ready, you merge the branch back in.

```
main      ●───●───●────────────●  (stable, always working)
                \             /
feature/login    ●───●───●───●    (your work, merged back when done)
```

**Common branch types:**

| Branch | Purpose | Example name |
| --- | --- | --- |
| **`main`** | The single source of truth. Stable, deployable code lives here. | `main` |
| **Release Branch** | A release at a point in time. Typically branched off of main and prefixed with `rel/.` Typically combined with a semantic version. | `rel/v1.0.0` |
| **Hotfix branch** | An urgent fix to production, often branched off a release. | `hotfix/payment-timeout` |
| **Feature branch** | New functionality, branched off `main`. | `feature/user-login` |
| **Bugfix branch** | A fix for a known issue. | `bugfix/null-email-crash` |

> **WARNING** Never commit directly to `main` on a shared project. Always branch, then merge back through a review (see Pull Requests in Part 2). This keeps `main` stable for everyone.

*[attachment not copied: image-2026-7-14\_14-38-24.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-38-24.png)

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

*[attachment not copied: image-2026-7-14\_14-40-58.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-40-58.png)

#### How do I work on a GitHub repository?

In order to contribute to a GitHub repository, you must clone it locally.

- To do this, you use the `git clone <repo>` command in your terminal. For example, `git clone [git@github.com](mailto:git@github.com):adi-innersource/engis-jira-tools.git`
- To find the URL for the repository, use the green "Code" button on the repo home page

*[attachment not copied: image-2026-7-14\_15-13-0.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-13-0.png)

- You may be asking, "how do I authenticate during cloning?" This is where SSH keys come in. To add an SSH key, follow these instructions:
  - [Generating a new key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account?platform=linux)
  - [Add the new key to your GitHub account](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)

### Creating a Branch from GitHub's UI

You don't always need the command line to create a branch. GitHub lets you create one directly from the web UI, which is handy when you're starting a piece of work from an issue or just want a branch to exist before you pull it down locally.

1. On the repository home page, click the **branch dropdown** (it usually shows `main` by default, near the top-left above the file list).
2. In the search box, type the name of the branch you want to create — for example, `feature/user-login`.
3. Because the branch doesn't exist yet, GitHub shows a **Create branch: feature/user-login from 'main'** option. Click it.
4. GitHub creates the branch off `main` and switches your view to it. The branch now lives on GitHub, but not yet on your machine.

*[attachment not copied: image-2026-7-20\_15-48-13.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-20_15-48-13.png)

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

**GitHub Actions** is GitHub's built-in automation. It runs workflows automatically when something happens — for example, running your tests every time a PR is opened. This is the bridge into CI/CD, which is covered [here](https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337022983/DevOps+CI+CD+Overview).

*[attachment not copied: image-2026-7-14\_14-43-56.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-43-56.png)

*[attachment not copied: image-2026-7-14\_14-45-14.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-45-14.png)

!!! info
    GitHub Actions are most commonly trigged in the event of PRs, meaning they are opened, closed, or merged into another branch.

---

## Part 4 — Creating a Repository in ADI Hub (Teams & Access)

In order to create a new GitHub repository, we use ADI Hub. ADI Hub uses GitHub's APIs to automatically template and provision a repo. To do this, follow these steps:

### Step 1 - Navigate to ADI Hub

Navigate to [GitHub](https://hub.analog.com/services/github) in your preferred web browser.

### Step 2 - Navigate to "Create GitHub Repository" page

*[attachment not copied: image-2026-7-14\_14-58-44.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_14-58-44.png)

### Step 3 - Enter the Repository Name

Enter a clear and concise repository name and description. For example, engis-ansible-playbooks.

**NOTE:**Prefix your repository name with `engis-`

!!! info
    You should prefix your repository name with engis-

*[attachment not copied: image-2026-7-14\_15-0-9.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-0-9.png)

### Step 4 - Add the Admin Team

Enter the admin team for the repository. Make sure to use "Existing Team" and not "New Team." A GitHub team has been created, **engineering-infra-services-admins.**

*[attachment not copied: image-2026-7-14\_15-2-26.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-2-26.png)

### Step 5 - Add the Committers Team

Add the committer team to the repository. If you are not in the **engineering-infra-services-committers** team, reach out to one of the [EngIS GitHub Admins](https://analog.atlassian.net/wiki/spaces/ENGIS/pages/337023629/GitHub+Teams).

*[attachment not copied: image-2026-7-14\_15-3-49.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-3-49.png)

### Step 6 - Choose the Repository Template

Choose the "Standard ADI InnerSource Repository." You can use "Empty Repository", however that requires adding additional files once created.

*[attachment not copied: image-2026-7-14\_15-8-4.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-8-4.png)

### Step 7 - Assign Repository to GitHub App

Assigning GitHub Apps is something you usually won't have to do. You can skip through this.

*[attachment not copied: image-2026-7-14\_15-8-55.png]* [open the file](https://analog.atlassian.net/wiki/download/attachments/337019377/image-2026-7-14_15-8-55.png)

### Step 8 - Create the Repository

Continue through the "Next" buttons. After a few seconds, a repository should be created. You can find it on GitHub by navigating to [https://github.com/adi-innersource/<repo-name>](https://github.com/orgs/adi-innersource/repositories).

### Step 9 - Clone the Repository Locally

Clone the repository locally and start contributing!

---

## Quick Reference & Glossary

### Everyday Git commands

| Command | What it does |
| --- | --- |
| `git clone <url>` | Copy a repository to your machine |
| `git checkout -b <branch>` | Create and switch to a new branch |
| `git status` | See what's changed and staged |
| `git add <file>` / `git add .` | Stage changes for commit |
| `git commit -m "message"` | Save a snapshot |
| `git push origin <branch>` | Upload your branch to GitHub |
| `git pull origin main` | Bring the latest `main` into your branch |
| `git merge <branch>` | Combine another branch into your current one |

### Glossary

| Term | Meaning |
| --- | --- |
| **Repository (repo)** | A project and its full history |
| **Commit** | A saved snapshot with a message |
| **Branch** | An independent line of work |
| **`main/master`** | The primary, stable branch. Master is going away, main is the new standard |
| **Merge** | Combining one branch into another |
| **Merge conflict** | When Git needs you to resolve competing changes |
| **Pull Request (PR)** | A proposal to merge, reviewed by the team |
| **Code review** | Teammates checking a PR before merge |
| **CI (Continuous Integration)** | Automated build + test on every change |
| **CD (Continuous Delivery/Deployment)** | Automated release of validated code |
| **Pipeline** | The automated sequence from commit to deployment |
| **GitHub Team** | A group granted a permission level on a repo |
