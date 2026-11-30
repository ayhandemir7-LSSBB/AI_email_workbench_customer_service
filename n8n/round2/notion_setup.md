# Notion setup: Spreekorb department reviews (Round 2, UC2)

Card R2-02, spec `specs/R2-02_airtable_notion.md`. Written by `notebooks/R2-02_airtable_notion.ipynb`.
The n8n flow **Spreekorb Business Review** (R2-05) writes one row per review into this database. The rows are the department review one-pager for business leads.

**Who sees it:** business leads only (heads of the 4 departments, CEO). Not shared with agents, no guests, no public link.
**What it holds:** department (team) level numbers only. No agent names, no agent IDs, no email text, no customer data. **Minimum group of 5:** for a scope with fewer than 5 decided emails (decided = Approved + Edited + Rejected), the percent columns, Avg edits and both Minutes columns stay empty and Data note says so. A department staffed by very few people is the weakest case; there the review is never read as a statement about one person. Synthetic data only in this project.

## Columns
Create these columns with the exact names. Percent columns: Notion format "Percent", n8n sends a fraction (0.85 = 85%).

| Column | Notion type | Meaning |
|---|---|---|
| Report | Title | Name of the review, e.g. "Billing and Payments, week 49" |
| Date | Date | Day the review was written |
| Scope | Select: Customer Service, Returns and Exchanges, Billing and Payments, Product Support, All | One department, or All |
| Emails total | Number (integer) | Review queue rows in this scope |
| Pending | Number (integer) | Rows with status New or In progress |
| Finished | Number (integer) | Rows with status Approved, Edited, Rejected or Skipped. Decided = Approved + Edited + Rejected (Skipped excluded) |
| Approved % | Number (percent) | Share of decided rows that were Approved (draft accepted unchanged; nothing is sent automatically) |
| Edited % | Number (percent) | Share of decided rows that were Edited |
| Rejected % | Number (percent) | Share of decided rows that were Rejected |
| Avg edits | Number (1 decimal) | Average edit_count (edit prompts) per decided row |
| Minutes saved (measured) | Number (integer) | Manual baseline (R1-06, 15 min, estimate) minus measured handling time (handling_seconds); only the handling time is measured. Formula set in R2-05 |
| Minutes saved (scenario) | Number (integer) | Scenario from the R1-06 timing inputs (estimate, labelled as such) |
| Guide useful % | Number (percent) | Share of rows with guide_useful = Yes, of rows that answered |
| Data note | Text | Sample size, "synthetic data"; "fewer than 5 decided emails: figures suppressed" when that applies |

## Steps
1. In Notion, open the teamspace for business leads (or create a page **Spreekorb business reviews** that only business leads can open).
2. On that page type `/database` and choose **Database - Full page**. Name it **Spreekorb department reviews**.
3. Rename the default column **Name** to **Report** (it stays the title column). Delete the other default columns.
4. Add the columns from the table above, with the given type. For **Scope** add the 5 options: Customer Service, Returns and Exchanges, Billing and Payments, Product Support, All.
5. Create the integration: Notion **Settings > Connections > Develop or manage integrations > New integration**. Name **Spreekorb n8n**, type Internal, your workspace. Capabilities: **Insert content** (n8n creates the rows) and **Read content** (needed so n8n can find and list the database). No Update content, no comments. User information: **No user information**.
6. Copy the integration secret into a new n8n credential **Notion API** (name it **Spreekorb Notion**). The secret stays in n8n, never in this repo or in a chat.
7. Share the database with the integration: open **Spreekorb department reviews**, click **...** (top right) > **Connections** > **Connect to** > **Spreekorb n8n**. Without this step n8n gets "object not found".
8. Copy the database link (**...** > **Copy link**). In R2-05, select the database in the n8n Notion node from the list (or paste the link). The database id stays in n8n, not in this repo.
9. Access check: **Share** shows only business leads and the integration. Remove agents, guests and any public link.

## Test (after R2-05)
Run the Business Review flow once. Expect one new row per scope (4 departments + All), Date = today, Data note filled. Check that no cell contains a person's name.
