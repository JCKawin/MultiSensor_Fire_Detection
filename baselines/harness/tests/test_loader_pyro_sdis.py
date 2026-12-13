"""Loader check for the Pyronear val COCO file. Skips when the JSON is absent."""

import json
from pathlib import Path

import pytest

COCO = (
    Path(__file__).resolve().parents[2]
    / "datasets"
    / "processed"
    / "pyro_sdis"
    / "val.json"
)


def test_pyro_sdis_val_coco_has_smoke_boxes():
    if not COCO.is_file():
        pytest.skip("Pyronear val COCO is not in this checkout")
    data = json.loads(COCO.read_text(encoding="utf-8"))
    assert [cat["id"] for cat in data["categories"]] == [1, 2]
    assert data["categories"][1]["name"] == "smoke"
    assert len(data["images"]) == 1129
    assert {image["width"] for image in data["images"]} == {1280}
    assert {image["height"] for image in data["images"]} == {720}
    assert data["annotations"]
    assert {ann["category_id"] for ann in data["annotations"]} == {2}
    assert all(ann["bbox"][2] > 0 and ann["bbox"][3] > 0 for ann in data["annotations"][:10])
