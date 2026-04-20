"""Main task entry point for automation bot.

This module serves as the entry point for the automation bot.
It supports both local development and Robocorp deployment.
"""

import os
import shutil
from pathlib import Path
from typing import Optional

from robocorp.tasks import task

from src.config import CONFIG
from src.jira_setup import JiraClient
from src.logger import logger
from src.process import AutomationOrchestrator

# Ensure output directory exists before robocorp.tasks starts logging
# This must be done at module level, before the task decorator runs
# In Robocorp, this uses the artifactsDir from robot.yaml (which is "output")
Path("output").mkdir(parents=True, exist_ok=True)


def setup_output_directory() -> None:
    """Set up output directory for automation results."""
    output_dir = Path(CONFIG.DIRECTORIES.OUTPUT)
    # Ensure directory exists (don't delete - robocorp.tasks may have already written logs)
    output_dir.mkdir(parents=True, exist_ok=True)
    logger.info(f"Output directory set up: {output_dir}")


def setup_jira() -> Optional[JiraClient]:
    """Set up Jira client for error tracking.

    Returns:
        JiraClient instance if configured, None otherwise
    """
    try:
        if CONFIG.BUG_CATCHER.JIRA_PROJECT_KEY:
            jira_client = JiraClient()
            logger.info("Jira client initialized successfully")
            return jira_client
    except Exception as e:
        logger.warning(f"Jira setup failed: {e}")
    return None


@task
def task() -> None:
    """Point of entry for automation bot's process.

    This function serves as the entry point for the automation bot.
    It initializes the necessary components and executes the workflow.

    Returns:
        None

    Raises:
        Exception: Any exceptions raised during the workflow execution are logged.
    """
    jira_client = None
    try:
        setup_output_directory()
        jira_client = setup_jira()
        orchestrator = AutomationOrchestrator()
        orchestrator.execute()
    except Exception as e:
        error_message = f"Error during execution: {e}"
        logger.error(error_message, exc_info=True)
        if jira_client:
            try:
                jira_client.create_issue(
                    summary=f"Automation Bot Error: {type(e).__name__}",
                    description=str(e),
                )
                logger.info("Jira issue created for error")
            except Exception as jira_error:
                logger.error(f"Failed to create Jira issue: {jira_error}", exc_info=True)
        raise


if __name__ == "__main__":
    # Check if running in Robocorp environment
    if not CONFIG.LOCAL_RUN:
        # Robocorp environment - credentials should come from Vault
        # In production, credentials will be retrieved from Bitbucket Vault
        logger.info("Running in Robocorp environment")
        # In Robocorp, RC_PROCESS_RUN_ID is set automatically
        CONFIG.RC_PROCESS_RUN_ID = os.getenv("RC_PROCESS_RUN_ID")
    else:
        # Local environment - credentials should come from environment variables
        logger.info("Running in local environment")
        logger.info("Please ensure the following environment variables are set:")
        logger.info("- BITBUCKET_USERNAME")
        logger.info("- BITBUCKET_PASSWORD")
        logger.info("- CHROME_EMAIL")
        logger.info("- CHROME_EMAIL_PASSWORD")
        logger.info("- KAGGLE_USER_NAME")
        logger.info("- KAGGLE_PASSWORD")
        logger.info("- ZINDI_USER_NAME")
        logger.info("- ZINDI_PASSWORD")
        logger.info("Optional Jira variables:")
        logger.info("- JIRA_API_TOKEN")
        logger.info("- JIRA_USERNAME")

    task()
