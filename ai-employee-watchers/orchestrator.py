#!/usr/bin/env python3
# orchestrator.py - Master process for AI Employee watchers
import sys
import signal
import time
import logging
from pathlib import Path
from filesystem_watcher import FileSystemWatcher

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('Orchestrator')

class Orchestrator:
    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path).resolve()
        self.watchers = []
        self.running = False

        logger.info(f'Initializing Orchestrator with vault: {self.vault_path}')

        # Verify vault exists
        if not self.vault_path.exists():
            logger.error(f'Vault path does not exist: {self.vault_path}')
            raise FileNotFoundError(f'Vault not found: {self.vault_path}')

    def start(self):
        """Start all watchers"""
        logger.info('Starting AI Employee Orchestrator...')
        self.running = True

        # Initialize and start file system watcher
        try:
            fs_watcher = FileSystemWatcher(str(self.vault_path))
            fs_watcher.start()
            self.watchers.append(fs_watcher)
            logger.info('File System Watcher started successfully')
        except Exception as e:
            logger.error(f'Failed to start File System Watcher: {e}')
            raise

        logger.info('All watchers started. Orchestrator is now running.')
        logger.info('Press Ctrl+C to stop.')

        # Keep the main thread alive
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info('Keyboard interrupt received')
            self.stop()

    def stop(self):
        """Stop all watchers gracefully"""
        logger.info('Stopping Orchestrator...')
        self.running = False

        for watcher in self.watchers:
            try:
                watcher.stop()
            except Exception as e:
                logger.error(f'Error stopping watcher: {e}')

        logger.info('Orchestrator stopped successfully')

def signal_handler(sig, frame):
    """Handle termination signals"""
    logger.info('Signal received, shutting down...')
    sys.exit(0)

def main():
    # Register signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    # Get vault path from command line or use default
    if len(sys.argv) > 1:
        vault_path = sys.argv[1]
    else:
        # Default to AI_Employee_Vault in parent directory
        vault_path = Path(__file__).parent.parent / 'AI_Employee_Vault'

    logger.info(f'Using vault path: {vault_path}')

    try:
        orchestrator = Orchestrator(str(vault_path))
        orchestrator.start()
    except Exception as e:
        logger.error(f'Fatal error: {e}')
        sys.exit(1)

if __name__ == '__main__':
    main()
