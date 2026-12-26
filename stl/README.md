# STL files

Exported from Fusion 360 at high mesh refinement, in millimetres. Print settings are in `docs/BUILD.md`, section 1.

## pod/ (PETG, or PLA shells with a PETG Rear, as on the first airframe)
| File | Part |
|---|---|
| pod2_Front.stl | Nose shell with camera opening and cooling slots |
| pod2_Middle.stl | Middle shell with wing saddle |
| pod2_Rear.stl | Rear shell with motor mount face (31 mm square hole pattern, 20 mm centre bore). This is the motor mount; there is no separate part |
| pod2_FrontBay.stl, pod2_MiddleBay.stl | Hatches |
| pod2_BatteryTray.stl | Battery tray |
| pod2_VTXPlate.stl | Video transmitter plate |

## wing/ (LW-PLA)
| File | Part |
|---|---|
| WingR_Base, Middle1, Middle2, Tip | Right wing sections, root to tip. Base carries the boom socket lug at the trailing edge |
| WingL_Base, Middle1, Middle2, Tip | Left wing sections, same layout |
| WingRAileron_Aileron.stl, WingRAileron_Aileron_1.stl | Aileron bodies from the aileron design file |

## tail/ (LW-PLA)
| File | Part |
|---|---|
| tail2_LeftMain, tail2_RightMain | V-tail panels, with a 28 mm boom socket in the root |
| tail2_LeftRuddevator, tail2_RightRuddevator | Ruddervators |
| tail2_LeftTop, tail2_RightTop | Apex joiners |

## stand/ (PLA or PETG)
| File | Part |
|---|---|
| TestStand_Saddle_goBILDA.stl | Wing saddle for the goBILDA test stand, print two. Optional; see `docs/TEST_STAND.md` |

Carbon tubes (spar and booms) are bought, not printed. The boom sockets are part of the wing base sections and tail main panels, so there are no separate boom fittings. See `bom/BOM.csv`.
