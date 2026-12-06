"""
NACA 0012 tail profile generator for Fusion 360
Creates a closed NACA 0012 spline sketch on the XZ plane.
Chord 120mm (tail panel). Closed trailing edge.
Run: Utilities > Scripts and Add-Ins > select > Run
"""
import adsk.core, adsk.fusion, traceback, math

CHORD_MM = 120.0      # tail chord
THICKNESS = 0.12      # NACA 00xx -> 12%
N_POINTS = 60         # points per surface (cosine spaced)

def half_thickness(x, t):
    # NACA 4-digit thickness distribution, closed trailing edge (-0.1036)
    return 5.0 * t * (0.2969 * math.sqrt(x) - 0.1260 * x
                      - 0.3516 * x**2 + 0.2843 * x**3 - 0.1036 * x**4)

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        root = design.rootComponent

        chord = CHORD_MM / 10.0  # Fusion API uses cm

        # Cosine spacing clusters points at LE and TE for a smooth nose
        xs = [0.5 * (1 - math.cos(math.pi * i / N_POINTS))
              for i in range(N_POINTS + 1)]

        pts = adsk.core.ObjectCollection.create()
        # Upper surface: TE -> LE
        for x in reversed(xs):
            pts.add(adsk.core.Point3D.create(
                x * chord, 0, half_thickness(x, THICKNESS) * chord))
        # Lower surface: LE -> TE (skip LE so it isn't duplicated)
        for x in xs[1:]:
            pts.add(adsk.core.Point3D.create(
                x * chord, 0, -half_thickness(x, THICKNESS) * chord))

        sketch = root.sketches.add(root.xZConstructionPlane)
        sketch.name = "NACA0012_Tail_{}mm".format(int(CHORD_MM))
        sketch.sketchCurves.sketchFittedSplines.add(pts)

        msg = ('NACA 0012 created.\nChord: {} mm\nMax thickness: {:.1f} mm at 30% chord\n'
               'Profiles found: {}'.format(CHORD_MM, CHORD_MM * THICKNESS,
                                           sketch.profiles.count))
        ui.messageBox(msg)
    except:
        if ui:
            ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))
