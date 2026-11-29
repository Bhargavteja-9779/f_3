"""Shared utilities: paths, seeding, hashing, environment info."""
import hashlib, json, os, platform, random
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
SPLITS = ROOT / "data" / "splits"

def seed_everything(seed: int):
    random.seed(seed); np.random.seed(seed); os.environ["PYTHONHASHSEED"] = str(seed)

def config_hash(cfg: dict) -> str:
    return hashlib.sha256(json.dumps(cfg, sort_keys=True, default=str).encode()).hexdigest()[:10]

def device() -> str:
    """Device auto-detection (models here are CPU-based; reported for completeness)."""
    try:
        import torch  # optional
        if torch.cuda.is_available(): return "cuda"
        if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available(): return "mps"
    except Exception:
        pass
    return "cpu"

def env_info() -> dict:
    import sklearn, lightgbm, scipy, pandas
    mem = None
    try:
        mem = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30, 1)
    except Exception:
        pass
    return {"python": platform.python_version(), "platform": platform.platform(), "cpu_count": os.cpu_count(),
            "ram_gb": mem, "device": device(), "numpy": np.__version__, "sklearn": sklearn.__version__,
            "lightgbm": lightgbm.__version__, "scipy": scipy.__version__, "pandas": pandas.__version__}
