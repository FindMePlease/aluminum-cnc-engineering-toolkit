#!/usr/bin/env python3
"""
Aluminum CNC Engineering Toolkit (Python 3, zero external dependencies)
Maintained by ApexAlu CNC — https://apexalucnc.com
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISO_DATA = json.loads((ROOT / "data" / "iso-2768-tolerances.json").read_text(encoding="utf-8"))
ALLOY_DATA = json.loads((ROOT / "data" / "aluminum-alloys-cnc.json").read_text(encoding="utf-8"))


def lookup_iso_2768(nominal_mm: float, linear_class: str = "m", geo_class: str = "K") -> dict:
    lin = next((r for r in ISO_DATA["linear_iso_2768_1"] if nominal_mm <= r["max"]), ISO_DATA["linear_iso_2768_1"][-1])
    flat = next((r for r in ISO_DATA["flatness_straightness_iso_2768_2"] if nominal_mm <= r["max"]), ISO_DATA["flatness_straightness_iso_2768_2"][-1])
    perp = next((r for r in ISO_DATA["perpendicularity_iso_2768_2"] if nominal_mm <= r["max"]), ISO_DATA["perpendicularity_iso_2768_2"][-1])
    tol = lin.get(linear_class)
    return {
        "standard": f"ISO 2768-{linear_class}{geo_class}",
        "nominal_mm": nominal_mm,
        "linear_tolerance_mm": tol,
        "min_allowed_mm": None if tol is None else round(nominal_mm - tol, 3),
        "max_allowed_mm": None if tol is None else round(nominal_mm + tol, 3),
        "flatness_straightness_mm": flat[geo_class],
        "perpendicularity_mm": perp[geo_class],
    }


def calc_anodizing_bore_allowance(target_bore_mm: float, coating_thickness_um: float = 35.0) -> dict:
    """Under MIL-A-8625, ~50% penetrates inward and ~50% builds outward per surface."""
    per_surface_mm = (coating_thickness_um * 0.5) / 1000.0
    shrink_mm = per_surface_mm * 2.0
    return {
        "target_bore_mm": target_bore_mm,
        "coating_thickness_um": coating_thickness_um,
        "per_surface_buildup_mm": round(per_surface_mm, 4),
        "diameter_shrinkage_mm": round(shrink_mm, 4),
        "recommended_pre_anodize_bore_mm": round(target_bore_mm + shrink_mm, 4),
    }


def calc_aluminum_weight(grade: str, l_mm: float, w_mm: float, h_mm: float, removal_pct: float = 55.0, qty: int = 1) -> dict:
    alloy = next((a for a in ALLOY_DATA["alloys"] if grade.lower() in a["grade"].lower()), ALLOY_DATA["alloys"][0])
    vol_cm3 = (l_mm * w_mm * h_mm) / 1000.0
    billet_kg = (vol_cm3 * alloy["density_g_cm3"]) / 1000.0
    part_kg = billet_kg * (1.0 - removal_pct / 100.0)
    return {
        "grade": alloy["grade"],
        "density_g_cm3": alloy["density_g_cm3"],
        "billet_kg": round(billet_kg, 3),
        "finished_part_kg": round(part_kg, 3),
        "batch_net_kg": round(part_kg * qty, 3),
    }


if __name__ == "__main__":
    print("ISO 2768-mK (45 mm):", lookup_iso_2768(45, "m", "K"))
    print("Type III Hardcoat (20.00 mm bore, 40 um):", calc_anodizing_bore_allowance(20.0, 40))
    print("6061-T6 Weight (120x80x25 mm, 55% removed, 20 pcs):", calc_aluminum_weight("6061-T6", 120, 80, 25, 55, 20))
