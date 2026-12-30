import json
import pkgutil
from typing import Any

CAMPAIGN_FILE = "campaign.json"
ITEMS_FILE = "items.json"


def get_campaign() -> dict[str, Any]:
    data = pkgutil.get_data(__name__, CAMPAIGN_FILE)
    if data is None:
        raise FileNotFoundError(f"Couldn't find file {CAMPAIGN_FILE}")
    campaign_json = json.loads(data.decode("utf-8"))
    return campaign_json


def get_items() -> dict[str, Any]:
    data = pkgutil.get_data(__name__, ITEMS_FILE)
    if data is None:
        raise FileNotFoundError(f"Couldn't find file {ITEMS_FILE}")
    items_json = json.loads(data.decode("utf-8"))["items"]
    return items_json


CAMPAIGN: dict[str, Any] = get_campaign()
CHAPTERS = CAMPAIGN["chapters"]
ITEMS: dict[str, Any] = get_items()
