import json
import sys
from datetime import datetime
from pathlib import Path


def load_report(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def compare_reports(path_a, path_b, out_path="truthreport_comparison.json"):
    rep_a = load_report(path_a)
    rep_b = load_report(path_b)
    m_a = rep_a.get("measurements", {})
    m_b = rep_b.get("measurements", {})

    def delta(key):
        return round(m_b.get(key, 0.0) - m_a.get(key, 0.0), 4)

    def pct_change(key):
        a = m_a.get(key, 0.0)
        b = m_b.get(key, 0.0)
        if a == 0:
            return None
        return round(((b - a) / a) * 100.0, 1)

    comparison = {
        "claim_id": f"TE-CMP-{m_a.get('run_number', 0):04d}-VS-{m_b.get('run_number', 0):04d}",
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "claim_text": (
            f"Comparing Run #{m_a.get('run_number')} "
            f"({m_a.get('mirror_reflectivity', 0)*100:.0f}% reflectivity) vs. "
            f"Run #{m_b.get('run_number')} "
            f"({m_b.get('mirror_reflectivity', 0)*100:.0f}% reflectivity)."
        ),
        "confidence": {
            "rating": "High (Simulated)",
            "score_percent": 95,
            "rationale": "Direct numerical diff of two Energy_Simulator TruthReport JSON exports."
        },
        "baseline_run": rep_a.get("claim_id"),
        "candidate_run": rep_b.get("claim_id"),
        "deltas": {
            "received_energy": {"diff": delta("received_energy"), "pct": pct_change("received_energy")},
            "photon_force_pn": {"diff": delta("photon_force_pn"), "pct": pct_change("photon_force_pn")},
            "absorbed_heat_mw": {"diff": delta("absorbed_heat_mw"), "pct": pct_change("absorbed_heat_mw")},
            "vane_deflection_mrad": {"diff": delta("vane_deflection_mrad"), "pct": pct_change("vane_deflection_mrad")},
            "estimated_thermal_drift_mrad": {"diff": delta("estimated_thermal_drift_mrad"), "pct": pct_change("estimated_thermal_drift_mrad")},
            "photon_to_thermal_snr": {"diff": delta("photon_to_thermal_snr"), "pct": pct_change("photon_to_thermal_snr")},
            "signal_status_change": f"{m_a.get('signal_status', 'N/A')} -> {m_b.get('signal_status', 'N/A')}"
        },
        "evidence_limitations": list(dict.fromkeys(
            rep_a.get("evidence_limitations", []) + rep_b.get("evidence_limitations", [])
        )),
        "decision_frame": "TruthEngine provides evidence, not conclusions. You decide what action makes sense for you.",
        "audit_metadata": {
            "evaluated_by": "compare_truthreports.py",
            "requires_rapidfix": False
        }
    }

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(comparison, f, indent=2)

    print(f"Wrote comparison -> {out_path}")
    print(json.dumps(comparison["deltas"], indent=2))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python compare_truthreports.py <run_a.json> <run_b.json> [out.json]")
        sys.exit(1)
    out = sys.argv[3] if len(sys.argv) >= 4 else "truthreport_comparison.json"
    compare_reports(Path(sys.argv[1]), Path(sys.argv[2]), out)
