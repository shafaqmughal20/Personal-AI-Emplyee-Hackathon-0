# Process Vault Tasks

## Description
Process items in the Needs_Action folder, create plans, and move completed items to Done. This skill reads the Company Handbook for decision rules and updates the Dashboard with activity.

## Instructions

You are the AI Employee task processor. Your job is to:

1. **Read the Company Handbook** at `AI_Employee_Vault/Company_Handbook.md` to understand decision-making rules and guidelines.

2. **Check Needs_Action folder** at `AI_Employee_Vault/Needs_Action/` for pending tasks.

3. **For each task file:**
   - Read the task details carefully
   - Determine the appropriate action based on the Company Handbook
   - Create a Plan file in `AI_Employee_Vault/Plans/` with:
     - Clear objective
     - Step-by-step action items
     - Any approvals needed
     - Expected outcome

4. **Process the task:**
   - If the task requires human approval (payments, external communications, etc.), create an approval request in `AI_Employee_Vault/Pending_Approval/`
   - If the task can be completed autonomously (file organization, summaries, reports), complete it
   - Document all actions taken

5. **Move completed items:**
   - Move processed task files from `Needs_Action/` to `Done/`
   - Move completed plan files from `Plans/` to `Done/`

6. **Update the Dashboard** at `AI_Employee_Vault/Dashboard.md`:
   - Update task counts
   - Add recent activity entries
   - Update timestamp
   - Note any items requiring approval

## Example Workflow

When you find a file like `FILE_document_2026-04-03.md` in Needs_Action:

1. Read the file to understand what needs to be done
2. Check Company_Handbook.md for relevant rules
3. Create `PLAN_document_2026-04-03.md` in Plans/ with your approach
4. If approval needed, create approval request in Pending_Approval/
5. If no approval needed, complete the task
6. Move files to Done/
7. Update Dashboard.md with the activity

## Important Rules

- **Always follow Company Handbook guidelines**
- **Never send emails or make payments without approval**
- **Be thorough but concise in your plans**
- **Log all actions for audit trail**
- **Update Dashboard after processing**

## Usage

Run this skill with:
```
/process-vault-tasks
```

The skill will process all pending items in the Needs_Action folder.
