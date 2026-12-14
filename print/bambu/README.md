# Bambu Studio presets

For any Bambu Lab printer with a 0.4 mm nozzle, and Inland LW-PLA (Micro Center). The presets carry an empty compatible-printers list, so Bambu Studio offers them on every printer instead of filing them under "Unsupported presets" when the printer list changes in an update.

Inland LW-PLA is **pre-foamed**: the bubbles are already in the filament, so it prints like ordinary PLA at normal flow. Do not use active-foaming settings (240 °C+, 0.4 to 0.6 flow); they under-extrude it badly.

| File | Type | Use for |
|---|---|---|
| Inland LW-PLA prefoamed - WhaleShark.json | Filament | All LW-PLA parts |
| WhaleShark wing and tail LW-PLA.json | Process | Wing sections, V-tail panels, apex joiners |
| WhaleShark control surfaces LW-PLA.json | Process | Ailerons, ruddervators |

Import: File > Import > Import Configs, select all three. They appear under User presets. If you imported an earlier version, choose to overwrite it.

Key values: 210 °C (215 first layer), flow 0.98, max volumetric speed 6 mm3/s, textured PEI 50 °C (55 first layer), fan off for 2 layers then 40 to 80%, 2 walls, 5% gyroid, 10 mm outer brim, 25 mm/s first layer.
