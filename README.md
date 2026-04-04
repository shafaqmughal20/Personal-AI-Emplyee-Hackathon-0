# AI Employee - Bronze Tier

A foundational AI Employee system that monitors files, processes tasks, and integrates with Claude Code through Agent Skills. This is the Bronze Tier implementation from the Personal AI Employee Hackathon.

## Overview

This system creates an autonomous AI assistant that:
- Monitors the Inbox folder for new files
- Automatically creates action items in Needs_Action
- Processes tasks using Claude Code Agent Skills
- Maintains a Dashboard for status tracking
- Follows rules defined in Company Handbook

## Project Structure

```
Personal-AI-Emplyee-Hackathon-0/
├── AI_Employee_Vault/          # Obsidian vault (knowledge base)
│   ├── Dashboard.md            # Real-time status dashboard
│   ├── Company_Handbook.md     # Decision-making rules
│   ├── Inbox/                  # Drop files here
│   ├── Needs_Action/           # Pending tasks
│   ├── Done/                   # Completed tasks
│   ├── Plans/                  # Task plans
│   ├── Pending_Approval/       # Items awaiting approval
│   ├── Approved/               # Approved actions
│   ├── Rejected/               # Rejected actions
│   ├── Logs/                   # Activity logs
│   └── Accounting/             # Financial records
├── ai-employee-watchers/       # Python watcher scripts
│   ├── venv/                   # Virtual environment
│   ├── requirements.txt        # Python dependencies
│   ├── base_watcher.py         # Base watcher class
│   ├── filesystem_watcher.py   # File system monitor
│   └── orchestrator.py         # Master process
└── .claude/skills/             # Claude Code Agent Skills
    ├── process-vault-tasks/    # Task processing skill
    └── update-dashboard/       # Dashboard update skill
```

## Prerequisites

- Python 3.13 or higher
- Claude Code CLI installed
- Git (for version control)

## Installation

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd Personal-AI-Emplyee-Hackathon-0
```

### 2. Set Up Python Environment

```bash
cd ai-employee-watchers
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Verify Installation

```bash
# Check Python packages
pip list

# Check Claude Code
claude --version
```

## Usage

### Starting the Watcher

The watcher monitors the Inbox folder and creates action items automatically.

```bash
cd ai-employee-watchers
source venv/bin/activate  # On Windows: venv\Scripts\activate
python orchestrator.py
```

You should see:
```
2026-04-03 20:30:00 - Orchestrator - INFO - Starting AI Employee Orchestrator...
2026-04-03 20:30:00 - FileSystemWatcher - INFO - Starting FileSystemWatcher on: ../AI_Employee_Vault/Inbox
2026-04-03 20:30:00 - Orchestrator - INFO - All watchers started. Orchestrator is now running.
```

Keep this terminal running. Press `Ctrl+C` to stop.

### Using Agent Skills

Open a new terminal and navigate to the project root.

#### Process Tasks

Process all items in the Needs_Action folder:

```bash
claude /process-vault-tasks
```

This will:
- Read all pending tasks
- Create plans based on Company Handbook rules
- Move completed items to Done
- Update the Dashboard

#### Update Dashboard

Refresh the Dashboard with current statistics:

```bash
claude /update-dashboard
```

This will:
- Count files in each folder
- Update statistics
- Add recent activity
- Update timestamp

## Testing the System

### Test 1: File Drop Detection

1. Start the watcher (if not already running)
2. Create a test file:
   ```bash
   echo "Please summarize this document for the team" > AI_Employee_Vault/Inbox/test_document.txt
   ```
3. Check that an action file appears in `AI_Employee_Vault/Needs_Action/`
4. Verify the log entry in `AI_Employee_Vault/Logs/`

### Test 2: Task Processing

1. Ensure files exist in Needs_Action (from Test 1)
2. Run the processing skill:
   ```bash
   claude /process-vault-tasks
   ```
3. Verify:
   - Plan file created in `Plans/`
   - Task file moved to `Done/`
   - Dashboard updated

### Test 3: Dashboard Update

1. Run the dashboard skill:
   ```bash
   claude /update-dashboard
   ```
2. Open `AI_Employee_Vault/Dashboard.md` and verify:
   - Current file counts
   - Updated timestamp
   - Recent activity

### End-to-End Test

Complete workflow test:

1. Start the watcher
2. Drop a file: `echo "Draft a response to client inquiry" > AI_Employee_Vault/Inbox/client_inquiry.txt`
3. Wait for action file to appear in Needs_Action
4. Run: `claude /process-vault-tasks`
5. Run: `claude /update-dashboard`
6. Verify the complete workflow: Inbox → Needs_Action → Plans → Done
7. Check Dashboard shows the completed task

## How It Works

### Architecture

```
File Drop → Watcher Detects → Creates Action File → Claude Processes → Updates Dashboard
```

1. **Perception Layer**: FileSystemWatcher monitors Inbox folder
2. **Action Creation**: Watcher creates markdown files in Needs_Action
3. **Reasoning Layer**: Claude Code processes tasks using Agent Skills
4. **Execution**: Tasks are completed or approval requests created
5. **Tracking**: Dashboard maintains current status

### Workflow

1. User drops a file into `Inbox/`
2. Watcher detects the new file
3. Watcher creates an action file in `Needs_Action/` with metadata
4. User runs `/process-vault-tasks` skill
5. Claude reads the task and Company Handbook
6. Claude creates a plan in `Plans/`
7. Claude completes the task or creates approval request
8. Files move to `Done/`
9. Dashboard updates with activity

## Customization

### Modify Company Handbook

Edit `AI_Employee_Vault/Company_Handbook.md` to change:
- Decision-making rules
- Communication guidelines
- Approval thresholds
- Priority levels

### Add More Watchers

Create new watchers in `ai-employee-watchers/`:
- Gmail watcher (requires Gmail API setup)
- WhatsApp watcher (requires Playwright)
- Calendar watcher

Follow the pattern in `base_watcher.py`.

### Create New Skills

Add skills in `.claude/skills/`:

```bash
mkdir .claude/skills/your-skill-name
# Create SKILL.md with instructions
```

## Troubleshooting

### Watcher Not Detecting Files

- Verify the watcher is running
- Check you're dropping files in the correct Inbox folder
- Look for errors in the terminal output
- Check file permissions

### Skills Not Working

- Verify Claude Code is installed: `claude --version`
- Check you're in the project root directory
- Ensure skill directories exist in `.claude/skills/`
- Verify SKILL.md files are present

### Python Import Errors

- Activate virtual environment: `source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`
- Check Python version: `python3 --version` (should be 3.13+)

## Bronze Tier Completion Checklist

- [x] Obsidian vault with Dashboard.md and Company_Handbook.md
- [x] File system watcher script working
- [x] Claude Code reading from and writing to vault
- [x] Basic folder structure: /Inbox, /Needs_Action, /Done
- [x] All AI functionality implemented as Agent Skills
- [x] Documentation with setup instructions

## Next Steps (Silver Tier)

To advance to Silver Tier, add:
- Gmail watcher for email monitoring
- WhatsApp watcher for message monitoring
- MCP server for sending emails
- Human-in-the-loop approval workflow
- Scheduled execution via cron/Task Scheduler

## Resources

- [Hackathon Document](Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.md)
- [Claude Code Documentation](https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows)
- [Agent Skills Guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Obsidian](https://obsidian.md)

## License

This project is part of the Personal AI Employee Hackathon 0.

## Support

For questions or issues:
- Join the Wednesday Research Meeting (details in hackathon document)
- Submit issues on GitHub
- Check the troubleshooting section above
