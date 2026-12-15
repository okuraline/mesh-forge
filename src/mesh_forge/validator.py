from pathlib import Path
from dataclasses import dataclass

@dataclass
class MeshStats:
    file_name: str
    vertices: int
    faces: int
    uv_coords: int
    within_budget: bool

def inspect_obj(file_path: str | Path, max_tris: int = 4000) -> MeshStats:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"mesh file not found: {path}")

    vertices = 0
    uv_coords = 0
    tris = 0

    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue
            if parts[0] == "v":
                vertices += 1
            elif parts[0] == "vt":
                uv_coords += 1
            elif parts[0] == "f":
                face_verts = len(parts) - 1
                if face_verts >= 3:
                    tris += face_verts - 2

    return MeshStats(
        file_name=path.name,
        vertices=vertices,
        faces=tris,
        uv_coords=uv_coords,
        within_budget=tris <= max_tris,
    )