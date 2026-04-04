#!/usr/bin/env python3
# test_manual_process.py - Manual file processor for testing
from pathlib import Path
from filesystem_watcher import DropFolderHandler
import sys

vault_path = sys.argv[1] if len(sys.argv) > 1 else '../AI_Employee_Vault'
handler = DropFolderHandler(vault_path)

inbox = Path(vault_path) / 'Inbox'
print(f'Scanning inbox: {inbox}')

processed = 0
for file in inbox.glob('*'):
    if file.is_file() and not file.name.startswith('.') and file.suffix != '.md':
        print(f'Processing: {file.name}')
        try:
            handler.create_action_file(file)
            print(f'✓ Action file created for: {file.name}')
            processed += 1
        except Exception as e:
            print(f'✗ Error processing {file.name}: {e}')

print(f'\nProcessed {processed} file(s)')
