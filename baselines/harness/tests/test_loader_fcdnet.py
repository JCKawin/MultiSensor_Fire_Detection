"""Loader check for the FCDNet thermal COCO files. Skips when the JSON is absent."""

import json
from pathlib import Path

import pytest

TEST = (
    Path(__file__).resolve().parents[2]
    / "datasets"
    / "processed"
    / "fcdnet"
    / "test.json"
)


def test_fcdnet_test_coco_has_fire_boxes():
    if not TEST.is_file():
        pytest.skip("FCDNet test COCO is not in this checkout")
    data = json.loads(TEST.read_text(encoding="utf-8"))
    assert [cat["id"] for cat in data["categories"]] == [1, 2]
    assert data["categories"][0]["name"] == "fire"
    assert data["categories"][1]["name"] == "smoke"
    assert len(data["images"]) == 96
    assert {image["width"] for image in data["images"]} == {640}
    assert {image["height"] for image in data["images"]} == {640}
    assert len(data["annotations"]) == 105
    assert {ann["category_id"] for ann in data["annotations"]} == {1}
    assert all(ann["bbox"][2] > 0 and ann["bbox"][3] > 0 for ann in data["annotations"][:10])
    labeled = {ann["image_id"] for ann in data["annotations"]}
    assert len(labeled) == 81
