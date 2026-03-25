from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent

def load():
    with open(ROOT / "config.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    cfg["raw_path"] = ROOT / cfg["raw_path"]
    cfg["mart_path"] = ROOT / cfg["mart_path"]
    return cfg