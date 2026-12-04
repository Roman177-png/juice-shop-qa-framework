from pathlib import Path

from PIL import Image, ImageChops, ImageStat
from playwright.sync_api import Locator, Page

BASELINE_DIR = Path("tests/visual/baselines")
ACTUAL_DIR = Path("screenshots/actual")
DIFF_DIR = Path("screenshots/diff")


def assert_matches_baseline(target: Page | Locator, name: str, *, tolerance: float = 0.02) -> None:
    ACTUAL_DIR.mkdir(parents=True, exist_ok=True)
    actual_path = ACTUAL_DIR / f"{name}.png"
    target.screenshot(path=str(actual_path))

    baseline_path = BASELINE_DIR / f"{name}.png"
    if not baseline_path.exists():
        # First run for this name: the current screenshot becomes the committed baseline.
        BASELINE_DIR.mkdir(parents=True, exist_ok=True)
        baseline_path.write_bytes(actual_path.read_bytes())
        return

    difference_ratio = _difference_ratio(baseline_path, actual_path, name)
    assert difference_ratio <= tolerance, (
        f"Visual diff for '{name}' is {difference_ratio:.2%}, exceeding tolerance {tolerance:.2%}"
    )


def _difference_ratio(baseline_path: Path, actual_path: Path, name: str) -> float:
    baseline = Image.open(baseline_path).convert("RGB")
    actual = Image.open(actual_path).convert("RGB").resize(baseline.size)

    diff = ImageChops.difference(baseline, actual)
    DIFF_DIR.mkdir(parents=True, exist_ok=True)
    diff.save(DIFF_DIR / f"{name}.png")

    mean_per_channel = ImageStat.Stat(diff).mean
    return (sum(mean_per_channel) / len(mean_per_channel)) / 255
