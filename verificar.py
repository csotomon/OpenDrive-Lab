"""Validación local del diseño, sin simulación."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
for name in ("README.md", "arquitectura.md", "fuentes.md", "plan.md"):
    if not (root / name).read_text(encoding="utf-8").strip():
        raise SystemExit(f"Documento vacío {name}")
cfg = json.loads((root / "experimento.json").read_text())
if cfg["simulation_only"] is not True or cfg["provider"] != "native" or cfg["environment"] != "MetaDrive":
    raise SystemExit("Se requiere simulación nativa")
seen = set()
for key in ("train", "validation", "test"):
    low, high = cfg["scenario_ranges_inclusive"][key]
    seeds = set(range(low, high + 1))
    if not seeds or seen & seeds:
        raise SystemExit(f"Partición vacía o solapada {key}")
    seen.update(seeds)
    if key == "test":
        count = len(seeds)
models = cfg["model_seeds"]
if not models or len(models) != len(set(models)) or cfg["variants"] != ["vision_speed", "vision_speed_route"]:
    raise SystemExit("Comparación inválida")
print(f"OK · {count} escenarios de prueba · {count * len(models) * 2} episodios previstos")
