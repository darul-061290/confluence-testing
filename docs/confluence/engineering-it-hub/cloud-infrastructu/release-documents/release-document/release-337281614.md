# Release Document 2.2

<details class="confluence-expand"><summary>Source metadata</summary><p><strong>Original:</strong> <a href="./">https://analog.atlassian.net/wiki/spaces/CLOUDINFRA/pages/163152904/Release+Document+2.2</a></p><span id="source-system"></span><span id="confluence"></span><table><tbody><tr><th>Source system</th><td>Confluence</td></tr><tr><th>Source page ID</th><td>1760056469</td></tr><tr><th>Space</th><td>CLOUDINFRA</td></tr><tr><th>Created</th><td>2026-04-01T04:48:45.149-04:00</td></tr><tr><th>Created by</th><td>Balasubramanyam Lakshman</td></tr><tr><th>Last updated</th><td>2026-04-01T04:50:21.742-04:00</td></tr><tr><th>Last updated by</th><td>Balasubramanyam Lakshman</td></tr><tr><th>Version</th><td>3</td></tr><tr><th>Placed under</th><td>Cloud</td></tr><tr><th>Copied at</th><td>2026-10-07T11:43:02</td></tr></tbody></table><p><em>This page is a read-only copy. Edits belong on the original.</em></p></details>

# Sprint Release Document (Version 2.2)

## 1. Release Overview

- **Product / Project:** Cloud Self Service Portal
- **Sprint Numbers:** 22, 23
- **Version:**2.2
- **Release Date: 24th March '26**
- **Release Owner: Balasubramanyam Lakshman**

## 2. Enhancements & Improvements

General improvements made during development for better usability and stability.

<span id="s-n"></span><span id="improvement"></span><span id="area"></span>

<table><thead><tr><td style="text-align: left;vertical-align: top;"><p>S.N.</p></td><td style="text-align: left;vertical-align: top;"><p>Improvement</p></td><td style="text-align: left;vertical-align: top;"><p>Area</p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p>1</p></td><td style="text-align: left;vertical-align: top;"><p><span style="color:var(--ds-chart-gray-bold,#8590a2);">Improved user experience for performing lifecycle actions by reducing clicks and simplifying deep menu navigation on both Personal and Admin Dashboards. All lifecycle actions are now available directly above the Resource Dashboard, with context-aware actions based on the selected resource.</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>Action and Dashboard Enhancements</span></p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>2</p></td><td style="text-align: left;vertical-align: top;"><p><span style="color:var(--ds-chart-gray-bold,#8590a2);">Added a loading screen and information panel after submitting a reconfigure request to improve user awareness and overall experience during request processing.</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>Enhanced Reconfigure UI Experience</span></p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>3</p></td><td style="text-align: left;vertical-align: top;"><p><span style="color:var(--ds-chart-gray-bold,#8590a2);">Updated colors and visual elements on the landing page to deliver a more modern and visually appealing interface.</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>Landing Page UI Improvements</span></p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>4</p></td><td style="text-align: left;vertical-align: top;"><p><span style="color:var(--ds-chart-gray-bold,#8590a2);">Introduced API-level caching for selected APIs to significantly improve data loading times and enhance overall user experience.</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>Caching Implementation</span></p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>5</p></td><td style="text-align: left;vertical-align: top;"><p><span style="color:var(--ds-chart-gray-bold,#8590a2);">Added new GET and PUT APIs to enable faster onboarding of new projects via ADDM integration, eliminating manual onboarding effort.</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>Project Management APIs </span></p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>6</p></td><td style="text-align: left;vertical-align: top;"><p><span style="color:var(--ds-chart-gray-bold,#8590a2);">Enhanced provisioning logic to automatically retry with a backup instance type when the requested ISP instance type is unavailable across all subnets in a region. This improves resource provisioning success rates while honoring user demand.</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>Compute Create API Enhancement</span></p></td></tr></tbody></table>

## 3. Bug Fixes

Following are the prior production bugs.

<span id="s-n"></span><span id="issue-summary"></span><span id="impact"></span>

<table><thead><tr><td style="text-align: left;vertical-align: top;"><p>S.N.</p></td><td style="text-align: left;vertical-align: top;"><p>Issue Summary</p></td><td style="text-align: left;vertical-align: top;"><p>Impact</p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p>1</p></td><td style="text-align: left;vertical-align: top;"><p><span style="color:var(--ds-chart-gray-bold,#8590a2);">Transactional Data Consistency Fixes: Resolved data consistency issues during writes to the CSSP database. All APIs handling transactional data have been fixed to ensure consistency and improved validation behavior.</span></p></td><td style="text-align: left;vertical-align: top;"><p>High</p></td></tr></tbody></table>

## 4. User Impact & Actions

- **Who can use the system:** (End Users / Cloud Admins / Project Admins / Support)
- **User Action Required:** No (First-time access only)

## 5. Future Roadmap (High Level)

Planned focus areas for upcoming releases.

- RAB on Loan
- Account Vending
- Schedulers
- Reports for Cloud Admin

## 6. Sign-off

<span id="role"></span><span id="name"></span><span id="date"></span>

<table><thead><tr><td style="text-align: left;vertical-align: top;"><p>Role</p></td><td style="text-align: left;vertical-align: top;"><p>Name</p></td><td style="text-align: left;vertical-align: top;"><p>Date</p></td></tr></thead><tbody><tr><td style="text-align: left;vertical-align: top;"><p>Product Owner</p></td><td style="text-align: left;vertical-align: top;"><p><span>Cloud CCOE Team (Raghav Mohan &amp; Balasubramanyam Lakshman)</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>23rd March '26</span></p></td></tr><tr><td style="text-align: left;vertical-align: top;"><p>QA / Business</p></td><td style="text-align: left;vertical-align: top;"><p><span>Balasubramanyam Lakshman, Amogh Shanbhag, Anju KV, &amp; Sulabh Jain</span></p></td><td style="text-align: left;vertical-align: top;"><p><span>23rd March '26</span></p></td></tr></tbody></table>

## 7. Notes

This release marks the **official launch** of the application. Feedback and issues should be reported through the standard support process.
