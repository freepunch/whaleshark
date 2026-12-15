# Bambu Studio presets

For any Bambu Lab printer with a 0.4 mm nozzle, and Inland LW-PLA (Micro Center). The presets carry an empty compatible-printers list, so Bambu Studio offers them on every printer instead of filing them under "Unsupported presets" when the printer list changes in an update.

Inland LW-PLA is **pre-foamed**: the bubbles are already in the filament, so it prints like ordinary PLA at normal flow. Do not use active-foaming settings (240 °C+, 0.4 to 0.6 flow); they under-extrude it badly.

| File | Type | Use for |
|---|---|---|
| Inland LW-PLA prefoamed - WhaleShark.json | Filament | All LW-PLA parts |
| WhaleShark wing and tail LW-PLA.json | Process | Wing sections, V-tail panels, apex joiners |
| WhaleShark control surfaces LW-PLA.json | Process | Ailerons, ruddervators |

Import: File > Import > Import Configs, select all three. They appear under User presets. If you imported an earlier version, choose to overwrite it.

Key values: 210 °C (215 first layer), flow 0.98, max volumetric speed 6 mm3/s, textured PEI 50 °C (55 first layer), fan off for 2 layers then 40 to 100%, 2 walls, 5% gyroid, 25 mm/s first layer. Brim 15 mm on wing and tail parts, 10 mm on control surfaces.

## Tall parts (wing sections printed standing up)

Tall, thin parts fail near the top when the nozzle catches a curled overhang (the boom socket and ball socket at the top of the wing tip) and the long part levers itself off the plate. The presets guard against that:

- **Z hop 0.4 mm, slope lift** (filament preset, Setting Overrides). The nozzle lifts before every travel and passes over curled edges.
- **Lower accelerations** on the wing and tail process: 1000 general, 500 outer wall, 1000 inner wall, 3000 travel. LW-PLA is limited to about 60 mm/s by its 6 mm3/s volumetric limit anyway, so this costs very little time.
- **Overhang slowdown on**, and **overhang fan 100% from 10% overhang**, so socket overhangs set before the next pass.
- **Minimum layer time 8 s** (fan to 100% on small layers), so the small layers at the top of a socket cool fully.
- **15 mm brim**, because the thin trailing edge is where a tall part peels first.

If a tall part still lets go near the top: right-click it in Bambu Studio, add a height range modifier over the last 30 to 40 mm, and drop outer and inner wall speed to 25 to 30 mm/s in that range. Wash the plate with dish soap before each tall print, and a thin layer of glue stick on the textured plate adds grip.
