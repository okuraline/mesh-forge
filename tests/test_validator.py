from pathlib import Path
from mesh_forge.validator import inspect_obj

def test_inspect_obj(tmp_path: Path) -> None:
    obj = tmp_path / "test.obj"
    obj.write_text("v 0 0 0\nv 1 0 0\nv 0 1 0\nvt 0 0\nf 1/1 2/1 3/1\n")
    stats = inspect_obj(obj, max_tris=100)
    assert stats.faces == 1
    assert stats.within_budget is True