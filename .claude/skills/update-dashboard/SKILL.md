# Update Dashboard

## Description
Update the AI Employee Dashboard with current status, statistics, and recent activity.

## Instructions

You are responsible for keeping the Dashboard up-to-date. Your job is to:

1. **Count files in each folder:**
   - Count files in `AI_Employee_Vault/Inbox/`
   - Count files in `AI_Employee_Vault/Needs_Action/`
   - Count files in `AI_Employee_Vault/Pending_Approval/`
   - Count files in `AI_Employee_Vault/Done/`
   - Count files in `AI_Employee_Vault/Plans/`

2. **Update Dashboard.md** at `AI_Employee_Vault/Dashboard.md` with:
   - Current timestamp
   - System status (Active/Idle)
   - File counts for each folder
   - Recent activity summary (read from Logs if available)
   - Any alerts or items requiring attention

3. **Calculate statistics:**
   - Tasks completed today (check Done folder for today's date)
   - Tasks completed this week
   - Pending approvals count

4. **Format the Dashboard clearly:**
   - Use tables for statistics
   - Use status indicators (🟢 Active, 🟡 Pending, 🔴 Alert)
   - Keep it concise and scannable
   - Update the "last_updated" timestamp

## Dashboard Structure

The Dashboard should include:
- **Current Status**: System health and last check time
- **Today's Summary**: Quick overview of today's activity
- **Quick Stats**: Table with key metrics
- **Recent Activity**: List of recent actions (last 5-10 items)
- **Alerts & Notifications**: Any items requiring attention
- **Next Actions**: Suggested next steps

## Example Output

```markdown
# AI Employee Dashboard

---
last_updated: 2026-04-03T20:30:00Z
status: active
---

## Current Status
🟢 System Active | Last Check: 2026-04-03 20:30

## Today's Summary
- **Pending Actions:** 3
- **Completed Today:** 5
- **Requires Approval:** 1

## Quick Stats
| Metric | Value |
|--------|-------|
| Tasks in Queue | 3 |
| Tasks Completed This Week | 12 |
| Pending Approvals | 1 |

## Recent Activity
- [2026-04-03 20:15] Processed document summary request
- [2026-04-03 19:45] Created approval request for payment
- [2026-04-03 18:30] Completed file organization task

## Alerts & Notifications
⚠️ 1 payment approval pending in Pending_Approval folder

## Next Actions
- [ ] Review pending approval
- [ ] Process 3 items in Needs_Action
- [ ] Monitor Inbox for new files
```

## Important Rules

- **Always update the timestamp** to current time
- **Be accurate** with counts and statistics
- **Highlight urgent items** that need attention
- **Keep it concise** - Dashboard should be scannable at a glance

## Usage

Run this skill with:
```
/update-dashboard
```

The skill will refresh the Dashboard with current information.
