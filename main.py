"""
This module monitors the health of a web server and sends
alerts to a Discord webhook if the status changes.
"""

import os
import time
import requests
from discord_webhook import DiscordWebhook, DiscordEmbed

# 1. Configuration
# Fetching sensitive URL using os.environ; will raise KeyError if missing (Fail-Fast)
WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]
# Fetching Target URL; defaults to localhost if not provided via Docker/Shell
TARGET_URL = os.getenv("TARGET_URL", "http://localhost:8080/")


def health_check(url):
    """
    Performs an HTTP GET request to verify the target site's status.

    Args:
        url (str): The endpoint to monitor.

    Returns:
        tuple: (bool, str or None)
               - True and None if the request is successful (200 OK).
               - False and the error message if a connection or HTTP error occurs.
    """
    try:
        # I use a timeout to ensure the script doesn't hang on 'half-dead' servers
        req = requests.get(url, timeout=5)
        # Raises an exception for 4xx or 5xx status codes
        req.raise_for_status()
        return True, None
    except (requests.exceptions.HTTPError, requests.exceptions.ConnectionError) as err:
        # Return the exception as a string to be passed to the alerting logic
        return False, str(err)


def alert_discord(msg, error_details):
    """
    Constructs and sends a rich-format embed notification to a Discord Webhook.

    This function creates a localized Webhook object to ensure a clean state
    for every individual alert, preventing duplicate embeds in the same message.

    Args:
        msg (str): The primary alert message (e.g., "Site is DOWN").
        error_details (str): Technical error data to be included in the embed.
    """
    # Initialize a fresh webhook object for this specific alert
    webhook = DiscordWebhook(url=WEBHOOK_URL, username="Server-Watch")

    # Format the message with Markdown code blocks for technical details
    full_description = f"{msg}\n\n**Technical Details:**\n\n`{error_details}`"

    # Create an embed object with a 'Severity Red' color (hex: ff0000)
    embed = DiscordEmbed(
        title="🚨 System Alert", description=full_description, color="ff0000"
    )

    webhook.add_embed(embed)
    webhook.execute()


if __name__ == "__main__":
    # State Flag: Defined outside the loop to persist memory across iterations.
    # It acts as a gatekeeper to prevent alert spamming.
    is_site_currently_down = False

    while True:
        # Step 1: Check health and unpack the status/error
        is_up, error_msg = health_check(TARGET_URL)

        # Step 2: Outage Logic
        if not is_up:
            # Only alert if the site was previously UP (State Change)
            if is_site_currently_down is False:
                alert_discord(f"The site {TARGET_URL} is DOWN!", error_msg)
                # Flip the flag to prevent repeated alerts for the same outage
                is_site_currently_down = True

        # Step 3: Recovery Logic
        else:
            print("Site is up")
            # Only alert if the site was previously DOWN (State Change)
            if is_site_currently_down is True:
                alert_discord(
                    f"The site {TARGET_URL} is back UP!", "No errors detected."
                )
                # Reset the flag so we are ready for the next failure
                is_site_currently_down = False

        # Step 4: Interval
        time.sleep(10)
