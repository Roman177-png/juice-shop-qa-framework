from typing import Any

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page

_CRITICAL_IMPACTS = {"critical", "serious"}


def assert_no_critical_accessibility_violations(page: Page) -> None:
    results = Axe().run(page)
    critical = [v for v in results.response["violations"] if v["impact"] in _CRITICAL_IMPACTS]
    assert not critical, _format_violations(critical)


def _format_violations(violations: list[dict[str, Any]]) -> str:
    return "\n".join(f"{v['id']} ({v['impact']}): {v['help']}" for v in violations)
