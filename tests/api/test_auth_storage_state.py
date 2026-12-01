import json
from pathlib import Path

import pytest


def _local_storage_token(storage_state_path: Path) -> str | None:
    state = json.loads(storage_state_path.read_text())
    local_storage = {item["name"]: item["value"] for item in state["origins"][0]["localStorage"]}
    return local_storage.get("token")


@pytest.mark.smoke
def test_customer_storage_state_contains_a_token(customer_storage_state: Path) -> None:
    assert _local_storage_token(customer_storage_state)


@pytest.mark.smoke
def test_admin_storage_state_contains_a_token(admin_storage_state: Path) -> None:
    assert _local_storage_token(admin_storage_state)
