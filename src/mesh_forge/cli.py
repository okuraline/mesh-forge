import argparse
import sys
from .validator import inspect_obj

def main() -> None:
    parser = argparse.ArgumentParser(prog="mesh-forge", description="check .obj mesh polygon budgets")
    parser.add_argument("mesh", help="path to .obj file")
    parser.add_argument("--max-tris", type=int, default=4000, help="max allowed triangles")
    args = parser.parse_args()

    try:
        stats = inspect_obj(args.mesh, max_tris=args.max_tris)
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)

    status = "pass" if stats.within_budget else "over budget"
    print(f"[{status}] {stats.file_name} | tris: {stats.faces}/{args.max_tris} | verts: {stats.vertices} | uvs: {stats.uv_coords}")

    if not stats.within_budget:
        sys.exit(2)

if __name__ == "__main__":
    main()