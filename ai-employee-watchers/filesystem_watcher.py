# filesystem_watcher.py
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
from datetime import datetime
import shutil
import logging

class DropFolderHandler(FileSystemEventHandler):
    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.logs = self.vault_path / 'Logs'
        self.logger = logging.getLogger(self.__class__.__name__)

        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # Ensure directories exist
        self.inbox.mkdir(parents=True, exist_ok=True)
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.logs.mkdir(parents=True, exist_ok=True)

    def on_created(self, event):
        if event.is_directory:
            return

        source = Path(event.src_path)

        # Ignore hidden files and markdown files (to avoid processing our own action files)
        if source.name.startswith('.') or source.suffix == '.md':
            return

        self.logger.info(f'New file detected: {source.name}')

        try:
            # Create action file in Needs_Action
            self.create_action_file(source)
            self.logger.info(f'Action file created for: {source.name}')
        except Exception as e:
            self.logger.error(f'Error processing {source.name}: {e}')

    def create_action_file(self, source: Path):
        timestamp = datetime.now().isoformat()
        date_str = datetime.now().strftime('%Y-%m-%d')

        # Create action file name
        action_filename = f'FILE_{source.stem}_{date_str}.md'
        action_path = self.needs_action / action_filename

        # Get file info
        file_size = source.stat().st_size
        file_type = source.suffix[1:] if source.suffix else 'unknown'

        # Create markdown content
        content = f'''---
type: file_drop
original_name: {source.name}
file_type: {file_type}
size: {file_size} bytes
detected: {timestamp}
status: pending
priority: medium
---

## New File Detected

A new file has been dropped into the Inbox folder and requires processing.

### File Details
- **Original Name:** {source.name}
- **Type:** {file_type}
- **Size:** {file_size} bytes
- **Location:** {source}

### Suggested Actions
- [ ] Review file contents
- [ ] Determine appropriate action based on Company Handbook
- [ ] Process or forward as needed
- [ ] Move to Done when complete

### Notes
Add any relevant notes or observations here.
'''

        # Write action file
        action_path.write_text(content)

        # Log the action
        self.log_action(source.name, action_filename)

    def log_action(self, original_file: str, action_file: str):
        log_date = datetime.now().strftime('%Y-%m-%d')
        log_file = self.logs / f'{log_date}.json'

        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'action_type': 'file_detected',
            'original_file': original_file,
            'action_file': action_file,
            'status': 'created'
        }

        # Simple append to log (in production, use proper JSON array handling)
        import json
        with open(log_file, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')

class FileSystemWatcher:
    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / 'Inbox'
        self.observer = Observer()
        self.handler = DropFolderHandler(vault_path)
        self.logger = logging.getLogger(self.__class__.__name__)

        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

    def start(self):
        self.logger.info(f'Starting FileSystemWatcher on: {self.inbox}')
        self.observer.schedule(self.handler, str(self.inbox), recursive=False)
        self.observer.start()
        self.logger.info('FileSystemWatcher is now monitoring for new files...')

    def stop(self):
        self.logger.info('Stopping FileSystemWatcher...')
        self.observer.stop()
        self.observer.join()
        self.logger.info('FileSystemWatcher stopped.')
