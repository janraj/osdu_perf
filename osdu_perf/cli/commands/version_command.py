import argparse
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from ..command_base import Command
from ...utils.logger import get_logger
from ... import __version__


class VersionCommand(Command):
    """Command for displaying version information."""

    name = "version"
    help = "Show version information"
    parent_chain = ()

    def __init__(self, logger):
        self.logger = logger

    def register_args(self, parser: argparse.ArgumentParser) -> None:
        pass  # No arguments for version command

    def validate_args(self, args) -> bool:
        return True  # No validation needed for version command
    
    def execute(self, args) -> int:
        try:
            self.version_command()  # Existing function
            return 0
        except Exception as e:
            return self.handle_error(e)
        
    def version_command(self):
        """Show version information"""
        self.logger.info(f"OSDU Performance Testing Framework v{__version__}")
        self.logger.info(f"Location: {Path(__file__).parent}")
        self.logger.info("Dependencies:")

        try:
            self.logger.info(f"  • locust: {version('locust')}")
        except PackageNotFoundError:
            self.logger.info("  • locust: not installed")

        try:
            self.logger.info(f"  • azure-identity: {version('azure-identity')}")
        except PackageNotFoundError:
            self.logger.info("  • azure-identity: not installed")