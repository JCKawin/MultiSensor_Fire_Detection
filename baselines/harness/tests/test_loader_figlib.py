"""Check the committed FIgLib sequence index. Does not assign smoke labels."""

from pathlib import Path

INDEX = (
    Path(__file__).resolve().parents[2]
    / "datasets"
    / "figlib"
    / "sequence_20160604_FIRE_rm-n-mobo-c.csv"
)


def test_figlib_sequence_index_offsets():
    lines = INDEX.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "file_name,offset_s,bytes"
    rows = [line.split(",") for line in lines[1:] if line]
    assert len(rows) == 81
    offsets = [int(row[1]) for row in rows]
    assert sum(offset < 0 for offset in offsets) == 40
    assert sum(offset == 0 for offset in offsets) == 1
    assert sum(offset > 0 for offset in offsets) == 40
    assert rows[0][2] == "715720"
