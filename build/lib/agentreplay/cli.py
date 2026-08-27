import argparse, json
from .core import events, compare
def main():
    p=argparse.ArgumentParser(description="Inspect recorded agent runs without executing tools")
    sub=p.add_subparsers(dest="cmd", required=True)
    t=sub.add_parser("timeline"); t.add_argument("path"); t.add_argument("--run-id")
    c=sub.add_parser("compare"); c.add_argument("left"); c.add_argument("right")
    a=p.parse_args(); result=events(a.path,a.run_id) if a.cmd=="timeline" else compare(a.left,a.right); print(json.dumps(result,indent=2))

if __name__ == "__main__": main()
