#!/usr/bin/env python3
"""Focused validation for the 89 implementation-ready experiment illustrations."""
import json, sys
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
def fail(msg): raise SystemExit(f"ERROR: {msg}")
manifest=json.loads((ROOT/"manifest.json").read_text(encoding="utf-8"))
experiments=manifest.get("experiments")
if not isinstance(experiments,dict) or len(experiments)!=89: fail(f"Expected 89 experiment mappings; got {len(experiments) if isinstance(experiments,dict) else 'invalid'}")
if len(set(experiments.values())) != 89: fail("Experiment paths must be unique")
allowed_legacy={"experiments/chlorine/salt-water-electrolysis-v001.webp", "experiments/sulfur/crystal-analysis-v001.webp"}
for key,path in experiments.items():
    if not isinstance(path,str) or not path.startswith("experiments/") or not path.endswith(".webp"): fail(f"Non-WebP experiment mapping: {key} -> {path}")
    file=(ROOT/path).resolve()
    if (ROOT/"experiments").resolve() not in file.parents or not file.is_file() or file.stat().st_size==0: fail(f"Missing/empty image: {key} -> {path}")
    try:
        with Image.open(file) as im:
            if im.format!="WEBP": fail(f"Format mismatch: {path}")
            if key in {"antimonyStep01","antimonyStep02"} and im.size!=(512,512): fail(f"Antimony image must be 512x512: {path} {im.size}")
            if key.startswith("recrystallizationStep") and im.size!=(512,512): fail(f"Recrystallization image must be 512x512: {path} {im.size}")
            if im.width<1 or im.height<1 or im.width>8192 or im.height>8192: fail(f"Out-of-range resolution: {path} {im.size}")
            im.load()
            if "A" not in im.getbands() and "transparency" not in im.info: fail(f"No alpha/transparency channel: {path}")
            alpha=im.convert("RGBA").getchannel("A")
            if alpha.getextrema()[0]>=255: fail(f"No transparent pixels: {path}")
    except SystemExit: raise
    except Exception as exc: fail(f"Image decode failed: {path}: {exc}")
print("Validated 89/89 experiment mappings: WebP only, files present, images decode, alpha transparency present; new and converted files are 512x512.")
