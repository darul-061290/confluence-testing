# Claude Code Project Memory (CLAUDE.md and /init)

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="claude-code-projec.md">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152147/Claude+Code+Project+Memory+CLAUDE.md+and+init</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1571484568</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2025-11-03T04:22:09.419-05:00</td></tr><tr><th>Created by</th><td>Unknown User (dsingh7)</td></tr><tr><th>Last updated</th><td>2025-11-03T06:18:14.193-05:00</td></tr><tr><th>Last updated by</th><td>Unknown User (dsingh7)</td></tr><tr><th>Version</th><td>2</td></tr><tr><th>Placed under</th><td>AI</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

### **Why Token Efficiency Matters:**

When working with Claude Code on a large codebase, the flow of development changes fundamentally. You don't just jump between coding and prompting. Instead, Claude takes the wheel for long stretches. You hand it a task, and it quietly spins up: crawling through your codebase, absorbing patterns, understanding architecture, formulating a strategy — before it even starts writing a line of output.

This depth is what makes Claude Code powerful — but it's also what makes it **expensive** in a very concrete way.

Every request Claude processes consumes tokens — and those tokens come with limits. You're not just charged for how often you use it, but also for how much it reads and how deeply it thinks.

Each interaction with Claude involves three interlinked cost drivers:

<span id="impact-llm-calls-tokens-per-call-model-quality-impact-llm-calls-tokens-per-call-model-quality"></span>

<table class="wrapped"><colgroup><col/></colgroup><tbody><tr><th scope="col">Impact=(LLM Calls)×(Tokens per Call)×(Model Quality)Impact=(LLM Calls)×(Tokens per Call)×(Model Quality)</th></tr></tbody></table>

First, there's the number of calls you make. Every time Claude starts "thinking," it counts. Then there's how much it needs to think — which is directly tied to how many tokens your request consumes. Claude often needs to load thousands of lines of context to answer even seemingly simple questions, especially on larger codebases. Finally, there's the model you choose. Claude Opus, for instance, provides deeper, more nuanced answers than Sonnet — but it also costs significantly more per token.

It's easy to fall into the trap of asking Claude to "figure it out" again and again — letting it repeatedly parse the same files, rediscover the same structures, and re-analyze your architecture from scratch. The result? You burn through your token budget without realizing it, and the efficiency gains you were hoping for evaporate.

That's why understanding and managing Claude's memory system is essential. It's the difference between working with an architect who remembers your blueprints — and one who has to re-read them every time you ask a question.

Let's explore how that works.

##### **The Necessity of Initialization:**

Before starting to use Claude Code to make changes or work on new components within a project, it is always a good idea to use the /init command.

The primary purpose of **/init** is to initialize the project memory by creating a file named **claude.md** inside the root of the project.

##### **The /init Process:**

When /init is run, Claude executes an extensive process to understand the codebase:

1. **Codebase Scan:** Claude scans the entire codebase to learn about the project.
2. **Information Gathering:** It looks at the folder structure, how the application starts, any state management being used. It also analyzes the package.json file, the source code, and checks for existing documentation files. This allows Claude to "get a good feel for the project where everything goes and how it should code new features in the future".
3. **Progress Tracking:** While performing this "real extensive kind of task," Claude creates a to-do list (e.g., explore repository, analyze files, create **claude.md)** and visually checks things off, providing insight into its progress.
4. **Summary Creation:** Claude summarizes all the gathered information and dumps it into the **claude.md** file in a structured human readable format.
5. **Confirmation:** After creating the plan, Claude asks the user for permission to create the **claude.md** file.

##### **The claude.md Project Memory File:**

The **claude.md** file acts as context and guidance for Claude Code. It is automatically added to the session context and is used whenever the user has an active session to ask about the code or make changes.

The file is essentially a "mini documentation of your code" for Claude to reference when trying to figure out the best way to implement something or to give feedback.

The information contained in the **claude.md** file outlines essential project specifics for Claude's reference:

- **Development Commands:** Commands found in the package.json.
- **Architecture Overview:** Brief descriptions of the application (e.g., Next.js 15 blog application) and the key technologies used (e.g., React 19, Tailwind V4, Vest).
- **Project Structure:** Details on where to put new files (e.g., all reusable hooks go inside the hooks folder).
- **Data Architecture:** Information about content sources (e.g., using Higraph for content).
- **Styling, Testing, and Development Notes.**

Benefits of Using and Maintaining **claude.md**

By providing this file as context, Claude’s work will be "much more in line with your project's existing current code and structure". Maintaining an up-to-date Claude file leads to much better code generations.

Maintenance Responsibilities:

- **Version Control:** The **claude.md** file is meant to be tracked by version control and pushed to your remote repository. This ensures that any other developers working on the project have the same file and guidance for their Claude Code workflow.
- **Manual Editing:** If a project is new and has virtually no setup, Claude will have less information to work with, and the initial **claude.md** file might be sparse. In this case, users can manually edit the file to outline high-level structures, code style preferences, tools, packages, frameworks, and an overall summary.
- **Updates are Critical:** The file must be kept updated if changes occur within the project, such as changing file structures, packages, or anything else outlined in the file. If the file is not updated, Claude Code "might not automatically pick up on those changes" and could "go off in a completely different direction" when asked to perform a task.

##### **Managing Memory:**

The term "memory" in the context of Claude Code means structured guidance and context provided to the AI agent, stored in specific files (known as **claude.md** files), which the agent uses to understand and interact with a project.

Memory, referring to the various **claude.md** files (project, local, or global), can be accessed and modified in two primary ways:

**Adding Memory via Chat**

Instructions and guidance can be added directly to the memory files from the active chat session by using the **hash symbol (#)**. When a user adds a line prefixed with #, Claude confirms that it will memorize the instruction and gives the user options for where to save it.

Claude manages three distinct types of memory:

1. **Project Memory:** This is the **claude.md** file created by /init. This is your team's shared brain. It lives in your repository root and gets committed to version control. Here's where you document your architectural decisions, coding conventions, API patterns, and anything else that should be consistent across your team. When a new developer joins, they're not just inheriting code — they're inheriting the collective wisdom of how that code should evolve.

    ◦ *Scope:* Specific to the project; used by all developers.

*◦ Content:* Project-specific information like folder structure, frameworks, naming conventions, and tests.

    ◦ *Sharing:* Should be tracked by version control and pushed to the remote repository.

      2. **Local Project Memory:** A separate file within the project root (./**CLAUDE.local.md**) — Your personal workspace notes. Maybe you're testing against a specific sandbox URL, or you have particular debugging strategies for this project. This file is *gitignored*, keeping your individual preferences and temporary context separate from the team's shared knowledge. It's like having sticky notes on your monitor — except Claude can read them too.

    ◦ *Scope:* Meant for the user's personal guidance and preferences within that specific project (e.g., personal tooling).

    ◦ *Sharing:* Would not be pushed to the remote repository.

    ◦ Note: The Claude Code documentation indicates that the local memory option is being deprecated in favor of importing untracked files.

     3. **User Memory (Global):** Stored in a global Claude folder on the computer (**~/.claude/CLAUDE.md)** — Your global preferences that travel with you across all projects. Prefer tabs over spaces? Always use specific ESLint rules? Have a particular way of structuring your commits? This is where those preferences live, automatically merged into every Claude session under your home directory.

    ◦ *Scope:* Personal guidance for Claude across all projects the user works on.

    ◦ *Content:* Tools used globally across many projects or personal code style preferences.

    ◦ *Sharing:* Only for the individual user on their computer.

**Accessing and Editing Memory Files**

Users can open and edit any of the memory files directly by using the command **/memory.** Claude Code will prompt the user to select which memory file (Project, Local, or Global) they wish to open and edit in VS Code.

##### **The Cost of Forgetting:**

Without proper memory management, every Claude session starts from scratch. On a large codebase, this means:

- Repeatedly explaining your architecture (500-1000 tokens each time)
- Re-establishing coding conventions (200-500 tokens)
- Clarifying project-specific patterns (300-800 tokens)
- Correcting misunderstandings about your tech stack (100-300 tokens per correction)

Multiply this by dozens of sessions, and you're looking at thousands of dollars in unnecessary token consumption — not to mention the time lost to repetitive explanations.

##### **How to Keep Claude Code's Memory Efficient and Up to Date:**

These set of prompts transform memory management from a chore into a seamless part of the development workflow. These aren't just commands — they're conversations that teach Claude to be a better partner for your specific project.

1. **Teaching Claude to Remember: The Session Learning Prompt**

The biggest waste in AI-assisted development isn't token consumption — it's knowledge loss. Every time you correct Claude or explain a project quirk, that learning typically vanishes when the session ends. Here's the prompt you can use to capture these insights permanently:

<span id="update-claude-files-with-relevant-knowledge-from-this-session-fyi-you-claude-code-manage-persistent-memory-using-two-main-file-types-claude-md-for-shared-or-global-project-context-and-claude-local-md-for-private-developer-specific-notes-the-system-recursively-searches-upward-from-the-current-working-directory-to-load-all-relevant-claude-md-and-claude-local-md-files-ensuring-both-project-level-and-personal-context-are-available-subdirectory-claude-md-files-are-only-loaded-when-working-within-those-subfolders-keeping-the-active-context-focused-and-efficient-additionally-placing-a-claude-md-in-your-home-directory-e-g-claude-claude-md-provides-a-global-cross-project-memory-that-is-merged-into-every-session-under-your-home-directory-summary-of-memory-file-behavior-shared-project-memory-claude-md-located-in-the-repository-root-or-any-working-directory-checked-into-version-control-for-team-wide-context-sharing-loaded-recursively-from-the-current-directory-up-to-the-root-local-non-shared-memory-claude-local-md-placed-alongside-or-above-working-files-excluded-from-version-control-stores-private-developer-specific-notes-and-settings-loaded-recursively-like-claude-md-on-demand-subdirectory-loading-claude-md-files-in-child-folders-are-loaded-only-when-editing-files-in-those-subfolders-prevents-unnecessary-context-bloat-global-user-memory-claude-claude-md-acts-as-a-personal-cross-project-memory-automatically-merged-into-sessions-under-your-home-directory-instructions-if-during-your-session-you-learned-something-new-about-the-project-i-corrected-you-on-a-specific-implementation-detail-i-corrected-source-code-you-generated-you-struggled-to-find-specific-information-and-had-to-infer-details-about-the-project-you-lost-track-of-the-project-structure-and-had-to-look-up-information-in-the-source-code-that-is-relevant-was-not-known-initially-and-should-be-persisted-add-it-to-the-appropriate-claude-md-for-shared-context-or-claude-local-md-for-private-notes-file-if-the-information-is-relevant-for-a-subdirectory-only-place-or-update-it-in-the-claude-md-file-within-that-subdirectory-when-specific-information-belongs-to-a-particular-subcomponent-ensure-you-place-it-in-the-claude-file-for-that-component-for-example-information-a-belongs-exclusively-to-the-heatsense-ui-component-put-it-in-apps-heatsense-ui-claude-md-information-b-belongs-exclusively-to-the-heatsense-api-component-put-it-in-apps-heatsense-api-claude-md-information-c-is-infrastructure-as-code-related-put-it-in-cdk-claude-md-this-ensures-important-knowledge-is-retained-and-available-in-future-sessions"></span>

<table class="wrapped"><colgroup><col/></colgroup><tbody><tr><th scope="col"><pre><code># Update CLAUDE Files with Relevant Knowledge from This Session

FYI: You, Claude Code, manage persistent memory using two main file types: `CLAUDE.md` for shared or global project context, 
and `CLAUDE.local.md` for private, developer-specific notes. The system recursively searches upward from the current 
working directory to load all relevant `CLAUDE.md` and `CLAUDE.local.md` files, ensuring both project-level and personal 
context are available. Subdirectory `CLAUDE.md` files are only loaded when working within those subfolders, 
keeping the active context focused and efficient. 
Additionally, placing a `CLAUDE.md` in your home directory (e.g., `~/.claude/CLAUDE.md`) provides a global, 
cross-project memory that is merged into every session under your home directory.

**Summary of Memory File Behavior:**
- **Shared Project Memory (`CLAUDE.md`):**
  - Located in the repository root or any working directory
  - Checked into version control for team-wide context sharing
  - Loaded recursively from the current directory up to the root
- **Local, Non-Shared Memory (`CLAUDE.local.md`):**
  - Placed alongside or above working files, excluded from version control
  - Stores private, developer-specific notes and settings
  - Loaded recursively like `CLAUDE.md`
- **On-Demand Subdirectory Loading:**
  - `CLAUDE.md` files in child folders are loaded only when editing files in those subfolders
  - Prevents unnecessary context bloat
- **Global User Memory (`~/.claude/CLAUDE.md`):**
  - Acts as a personal, cross-project memory
  - Automatically merged into sessions under your home directory

---

**Instructions:**  
If during your session:

* You learned something new about the project
* I corrected you on a specific implementation detail 
* I corrected source code you generated
* You struggled to find specific information and had to infer details about the project
* You lost track of the project structure and had to look up information in the source code

...that is relevant, was not known initially, and should be persisted, add it to the appropriate `CLAUDE.md` (for shared context) or 
`CLAUDE.local.md` (for private notes) file. If the information is relevant for a subdirectory only, 
place or update it in the `CLAUDE.md` file within that subdirectory.

When specific information belongs to a particular subcomponent, ensure you place it in the CLAUDE file for that component.
For example: 
* Information A belongs exclusively to the `heatsense-ui` component → put it in `apps/heatsense-ui/CLAUDE.md`
* Information B belongs exclusively to the `heatsense-api` component → put it in `apps/heatsense-api/CLAUDE.md`  
* Information C is infrastructure-as-code related → put it in `cdk/CLAUDE.md`

This ensures important knowledge is retained and available in future sessions.</code></pre></th></tr></tbody></table>

Run this prompt at the end of productive sessions, especially after deep debugging or architectural discussions. It's like having Claude write its own notes for the next meeting — except the next meeting might be with a different developer on your team.

**2. The Directory Deep Dive: Building Context from Code**

When starting work in a new area of the codebase, or when Claude seems to be missing crucial context, use this investigation prompt. It's particularly powerful because it forces Claude to actually read and understand the code before making assumptions:

<span id="investigate-and-document-directory-architecture-instructions-focus-on-the-specified-directory-arguments-or-the-current-working-directory-1-investigate-architecture-analyze-the-implementation-principles-and-architecture-of-the-code-in-this-directory-and-its-subdirectories-look-for-design-patterns-being-used-dependencies-and-their-purposes-key-abstractions-and-interfaces-naming-conventions-and-code-organization-2-create-or-update-documentation-create-a-claude-md-file-capturing-this-knowledge-if-one-already-exists-update-it-with-newly-discovered-information-include-purpose-and-responsibility-of-this-module-key-architectural-decisions-important-implementation-details-common-patterns-used-throughout-the-code-any-gotchas-or-non-obvious-behaviors"></span>

<table class="wrapped"><colgroup><col/></colgroup><tbody><tr><th scope="col"><pre><code># Investigate and Document Directory Architecture

**Instructions:**  
Focus on the specified directory $ARGUMENTS or the current working directory:

1. **Investigate Architecture**: Analyze the implementation principles and architecture of the code in this directory and its subdirectories. Look for:
   - Design patterns being used
   - Dependencies and their purposes
   - Key abstractions and interfaces
   - Naming conventions and code organization
   
2. **Create or Update Documentation**: Create a CLAUDE.md file capturing this knowledge. If one already exists, update it with newly discovered information. Include:
   - Purpose and responsibility of this module
   - Key architectural decisions
   - Important implementation details
   - Common patterns used throughout the code
   - Any gotchas or non-obvious behaviors</code></pre></th></tr></tbody></table>

Pro tip: You can enhance this prompt by adding the session learning context from the first prompt. This creates a more comprehensive documentation update that captures both the code analysis and any corrections or clarifications from your current session.

**3. The Spring Cleaning: Keeping Memory Accurate**

Memory files, like any documentation, can drift from reality. Code evolves, patterns change, and yesterday's truths become today's misconceptions. Here's the maintenance prompt that you can run monthly (or after major refactoring):

<span id="review-and-update-claude-memory-files-instructions-step-1-get-overview-list-all-claude-md-and-claude-local-md-files-in-the-project-hierarchy-step-2-iterative-review-process-each-file-systematically-starting-with-the-root-claude-md-file-load-the-current-content-compare-documented-patterns-against-actual-implementation-identify-outdated-incorrect-or-missing-information-step-3-update-and-refactor-for-each-memory-file-verify-all-technical-claims-against-the-current-codebase-remove-obsolete-information-consolidate-duplicate-entries-ensure-information-is-in-the-most-appropriate-file-when-information-belongs-to-a-specific-subcomponent-ensure-its-placed-correctly-ui-specific-patterns-apps-myproject-ui-claude-md-api-conventions-apps-myproject-api-claude-md-infrastructure-details-cdk-claude-md-or-infrastructure-claude-md-focus-on-clarity-accuracy-and-relevance-remove-any-information-that-no-longer-serves-the-project"></span>

<table class="wrapped"><colgroup><col/></colgroup><tbody><tr><th scope="col"><pre><code># Review and Update CLAUDE Memory Files

**Instructions:**  

**Step 1: Get Overview** 
List all CLAUDE.md and CLAUDE.local.md files in the project hierarchy.

**Step 2: Iterative Review** 
Process each file systematically, starting with the root `CLAUDE.md` file:
- Load the current content
- Compare documented patterns against actual implementation
- Identify outdated, incorrect, or missing information

**Step 3: Update and Refactor**
For each memory file:
- Verify all technical claims against the current codebase
- Remove obsolete information
- Consolidate duplicate entries
- Ensure information is in the most appropriate file

When information belongs to a specific subcomponent, ensure it's placed correctly:
* UI-specific patterns → `apps/myproject-ui/CLAUDE.md`
* API conventions → `apps/myproject-api/CLAUDE.md`
* Infrastructure details → `cdk/CLAUDE.md` or `infrastructure/CLAUDE.md`

Focus on clarity, accuracy, and relevance. Remove any information that no longer serves the project.</code></pre></th></tr></tbody></table>

This isn't just housekeeping — it's an investment in future productivity. Clean, accurate memory files mean Claude starts every session with the right context, reducing both token usage and frustration.
