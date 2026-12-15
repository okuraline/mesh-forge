import argparse
import sys
from pathlib import Path
from .validator import inspect_obj

def main() -> None:
    parser = argparse.ArgumentParser(prog="mesh-forge", description="check .obj mesh polygon budgets")
    parser.add_argument("target", help="path to .obj file or folder")
    parser.add_argument("--max-tris", type=int, default=4000, help="max allowed triangles")
    args = parser.parse_args()

    target = Path(args.target)
    files = list(target.glob("*.obj")) if target.is_dir() else [target]

    if not files:
        print(f"error: no .obj files found at {target}", file=sys.stderr)
        sys.exit(1)

    failed = False
    for obj_file in files:
        try:
            stats = inspect_obj(obj_file, max_tris=args.max_tris)
        except FileNotFoundError as exc:
            print(f"error: {exc}", file=sys.stderr)
            sys.exit(1)

        status = "pass" if stats.within_budget else "over budget"
        print(f"[{status}] {stats.file_name} | tris: {stats.faces}/{args.max_tris} | verts: {stats.vertices} | uvs: {stats.uv_coords}")
        if not stats.within_budget:
            failed = True

    if failed:
        sys.exit(2)

if __name__ == "__main__":
    main()