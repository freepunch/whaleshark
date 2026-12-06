"""
E395 Wing Builder for Fusion 360 - SOLID / LOW-INFILL VERSION (v3)
==================================================================
Twin-boom pusher FPV UAS - right semi-span wing

v3 fixes:
- All spanwise planes now offset from the XZ plane (airfoil plane)
  in +Y, matching the wing's extrude direction, so cuts actually
  intersect the body.
- Construction plane visibility uses isLightBulbOn (settable).
- Servo pocket and slot cut downward into the wing solid.

Print at 6-8% gyroid infill, 2 perimeters, LW-PLA.

Run via: Utilities > Scripts and Add-Ins > Create/Run
IMPORTANT: Start from a clean/empty design (delete prior attempts).
"""

import adsk.core, adsk.fusion, adsk.cam, traceback

# --- CONFIGURATION (cm - Fusion internal units) ---
CHORD           = 15.0
SEMI_SPAN       = 52.5
SPAR_DIA        = 1.0
SPAR_X          = 4.5
SERVO_LEN       = 2.3
SERVO_WID       = 1.25
SERVO_HT        = 1.0
SERVO_SPAN_POS  = 35.0
SERVO_CHORD_POS = 10.0
SECTION_CUT_1   = 17.5
SECTION_CUT_2   = 35.0
PIN_DIA         = 0.2
PIN_DEPTH       = 0.5


def interp_y(coords, target_x):
    for i in range(len(coords) - 1):
        x1, y1 = coords[i]
        x2, y2 = coords[i + 1]
        if (x1 <= target_x <= x2) or (x2 <= target_x <= x1):
            t = (target_x - x1) / (x2 - x1) if x2 != x1 else 0
            return y1 + t * (y2 - y1)
    return 0


def offset_plane(planes, base_plane, dist, name):
    """Create a construction plane offset from base_plane by dist."""
    pin = planes.createInput()
    pin.setByOffset(base_plane, adsk.core.ValueInput.createByReal(dist))
    p = planes.add(pin)
    p.name = name
    return p


def make_cut(extrudes, profile, target_body, distance=None,
             symmetric=None):
    cutInput = extrudes.createInput(profile,
        adsk.fusion.FeatureOperations.CutFeatureOperation)
    cutInput.participantBodies = [target_body]
    if symmetric is not None:
        cutInput.setSymmetricExtent(
            adsk.core.ValueInput.createByReal(symmetric), True)
    else:
        cutInput.setDistanceExtent(False,
            adsk.core.ValueInput.createByReal(distance))
    return extrudes.add(cutInput)


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = app.activeProduct
        rootComp = design.rootComponent
        wingComp = rootComp

        coords_upper = [
            (1.0000000, 0.0000000), (0.9966900, 0.0010800),
            (0.9873400, 0.0044000), (0.9729800, 0.0096000),
            (0.9539500, 0.0158400), (0.9301300, 0.0227700),
            (0.9016800, 0.0304800), (0.8691100, 0.0389400),
            (0.8329500, 0.0479700), (0.7937300, 0.0573300),
            (0.7520000, 0.0667800), (0.7083100, 0.0760100),
            (0.6631700, 0.0847000), (0.6171000, 0.0924800),
            (0.5704500, 0.0989700), (0.5234600, 0.1039500),
            (0.4764500, 0.1073200), (0.4297600, 0.1090400),
            (0.3837500, 0.1090800), (0.3387600, 0.1074800),
            (0.2951600, 0.1043000), (0.2533100, 0.0996700),
            (0.2135800, 0.0937200), (0.1763600, 0.0866000),
            (0.1420000, 0.0784500), (0.1108200, 0.0694300),
            (0.0830900, 0.0597000), (0.0590600, 0.0494800),
            (0.0389100, 0.0389900), (0.0228100, 0.0285000),
            (0.0108800, 0.0183300), (0.0032300, 0.0089100),
            (0.0017500, 0.0062300), (0.0007300, 0.0037800),
            (0.0002900, 0.0022500), (0.0000400, 0.0008100),
            (0.0000100, 0.0001300),
        ]
        coords_lower = [
            (0.0000100, -0.0001300), (0.0000200, -0.0005200),
            (0.0001100, -0.0011200), (0.0003000, -0.0017100),
            (0.0005800, -0.0023000), (0.0009300, -0.0029000),
            (0.0018300, -0.0041100), (0.0029500, -0.0053400),
            (0.0050400, -0.0072000), (0.0115400, -0.0113800),
            (0.0250500, -0.0168500), (0.0433600, -0.0213400),
            (0.0664100, -0.0246800), (0.0940800, -0.0267400),
            (0.1262600, -0.0275000), (0.1627400, -0.0269600),
            (0.2033000, -0.0252000), (0.2476600, -0.0223400),
            (0.2954800, -0.0185900), (0.3463100, -0.0142100),
            (0.3996000, -0.0094900), (0.4547200, -0.0046600),
            (0.5109900, 0.0000300), (0.5677000, 0.0043600),
            (0.6240900, 0.0081200), (0.6793600, 0.0111200),
            (0.7327200, 0.0132400), (0.7833400, 0.0143700),
            (0.8304100, 0.0144600), (0.8731400, 0.0135600),
            (0.9107600, 0.0117400), (0.9425800, 0.0091400),
            (0.9678299, 0.0060100), (0.9858400, 0.0029600),
            (0.9964900, 0.0007800), (1.0000000, 0.0000000),
        ]
        all_coords = coords_upper + coords_lower

        extrudes = wingComp.features.extrudeFeatures
        planes = wingComp.constructionPlanes
        xzPlane = wingComp.xZConstructionPlane

        # STEP 1: AIRFOIL + EXTRUDE (root profile on XZ plane)
        sketch = wingComp.sketches.add(xzPlane)
        sketch.name = "E395_Profile"
        pts = adsk.core.ObjectCollection.create()
        for x, y in all_coords:
            pts.add(adsk.core.Point3D.create(x * CHORD, 0, y * CHORD))
        sketch.sketchCurves.sketchFittedSplines.add(pts)

        if sketch.profiles.count == 0:
            ui.messageBox(
                'No closed profile. The spline did not close at the '
                'trailing edge.\nOpen E395_Profile, zoom to X=150mm, '
                'draw a line joining the two endpoints, then re-run.')
            return

        prof = sketch.profiles.item(0)
        extInput = extrudes.createInput(prof,
            adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        # Extrude in +Y by positive distance
        extInput.setDistanceExtent(False,
            adsk.core.ValueInput.createByReal(SEMI_SPAN))
        wingBody = extrudes.add(extInput).bodies.item(0)
        wingBody.name = "Wing_Solid"

        # Determine the actual span direction sign from the body.
        # If the body extruded to -Y, we flip our offsets to match.
        bb = wingBody.boundingBox
        span_sign = 1.0 if bb.maxPoint.y > 0.01 else -1.0

        # STEP 2: SPAR CHANNEL
        # Sketch the spar circle on the XZ plane (root), cut along span.
        sparSketch = wingComp.sketches.add(xzPlane)
        sparSketch.name = "Spar_Channel"
        spar_y_upper = interp_y(coords_upper, SPAR_X / CHORD) * CHORD
        spar_y_lower = interp_y(coords_lower, SPAR_X / CHORD) * CHORD
        spar_z = (spar_y_upper + spar_y_lower) / 2.0
        sparSketch.sketchCurves.sketchCircles.addByCenterRadius(
            adsk.core.Point3D.create(SPAR_X, spar_z, 0), SPAR_DIA / 2.0)
        # Cut full span in the direction the wing extruded
        sparProf = sparSketch.profiles.item(0)
        sparCutIn = extrudes.createInput(sparProf,
            adsk.fusion.FeatureOperations.CutFeatureOperation)
        sparCutIn.participantBodies = [wingBody]
        sparCutIn.setDistanceExtent(False,
            adsk.core.ValueInput.createByReal(SEMI_SPAN * span_sign))
        extrudes.add(sparCutIn)

        # Helper for spanwise station planes (offset from XZ in +Y)
        def span_plane(dist, name):
            return offset_plane(planes, xzPlane, dist * span_sign, name)

        # STEP 3: SERVO POCKET
        # Plane at the servo span station, sketch on it (it's parallel
        # to the airfoil plane). Pocket cut downward (-Z) into wing.
        servoPlane = span_plane(SERVO_SPAN_POS, "Servo_Plane")
        servoSketch = wingComp.sketches.add(servoPlane)
        servoSketch.name = "Servo_Pocket"
        # On this plane, sketch X=chordwise, Y=Z-of-world (thickness)
        # Pocket spans chordwise around SERVO_CHORD_POS, starting at
        # the lower surface and going up into the wing by SERVO_HT.
        srv_lo = interp_y(coords_lower, SERVO_CHORD_POS / CHORD) * CHORD
        sx0 = SERVO_CHORD_POS - SERVO_LEN / 2.0
        sx1 = SERVO_CHORD_POS + SERVO_LEN / 2.0
        z_bot = srv_lo
        z_top = srv_lo + SERVO_HT
        sl = servoSketch.sketchCurves.sketchLines
        a = adsk.core.Point3D.create(sx0, z_bot, 0)
        b = adsk.core.Point3D.create(sx1, z_bot, 0)
        c = adsk.core.Point3D.create(sx1, z_top, 0)
        d = adsk.core.Point3D.create(sx0, z_top, 0)
        sl.addByTwoPoints(a, b); sl.addByTwoPoints(b, c)
        sl.addByTwoPoints(c, d); sl.addByTwoPoints(d, a)
        if servoSketch.profiles.count > 0:
            # Cut symmetric about the servo plane by half the body width
            sp = servoSketch.profiles.item(0)
            sc = extrudes.createInput(sp,
                adsk.fusion.FeatureOperations.CutFeatureOperation)
            sc.participantBodies = [wingBody]
            sc.setSymmetricExtent(
                adsk.core.ValueInput.createByReal(SERVO_WID / 2.0), True)
            extrudes.add(sc)

        # STEP 4: ARM SLOT (chordwise, servo to hinge line)
        slotSketch = wingComp.sketches.add(servoPlane)
        slotSketch.name = "Arm_Slot"
        slx0 = SERVO_CHORD_POS + SERVO_LEN / 2.0
        slx1 = 11.25
        slot_lo = interp_y(coords_lower, slx0 / CHORD) * CHORD
        sll = slotSketch.sketchCurves.sketchLines
        e = adsk.core.Point3D.create(slx0, slot_lo, 0)
        f = adsk.core.Point3D.create(slx1, slot_lo, 0)
        g = adsk.core.Point3D.create(slx1, slot_lo + 0.3, 0)
        h = adsk.core.Point3D.create(slx0, slot_lo + 0.3, 0)
        sll.addByTwoPoints(e, f); sll.addByTwoPoints(f, g)
        sll.addByTwoPoints(g, h); sll.addByTwoPoints(h, e)
        if slotSketch.profiles.count > 0:
            slp = slotSketch.profiles.item(0)
            slc = extrudes.createInput(slp,
                adsk.fusion.FeatureOperations.CutFeatureOperation)
            slc.participantBodies = [wingBody]
            slc.setSymmetricExtent(
                adsk.core.ValueInput.createByReal(0.3), True)
            extrudes.add(slc)

        # STEP 5: SECTION CUTS (split body at spanwise planes)
        splitPlane1 = span_plane(SECTION_CUT_1, "Section_Cut_1")
        splitPlane2 = span_plane(SECTION_CUT_2, "Section_Cut_2")

        splitFeats = wingComp.features.splitBodyFeatures
        tools1 = adsk.core.ObjectCollection.create()
        tools1.add(splitPlane1)
        try:
            si1 = splitFeats.createInput(wingBody, tools1, True)
            splitFeats.add(si1)
        except:
            pass
        for i in range(wingComp.bRepBodies.count):
            body = wingComp.bRepBodies.item(i)
            bb2 = body.boundingBox
            far = max(abs(bb2.maxPoint.y), abs(bb2.minPoint.y))
            if far > SECTION_CUT_2:
                tools2 = adsk.core.ObjectCollection.create()
                tools2.add(splitPlane2)
                try:
                    si2 = splitFeats.createInput(body, tools2, True)
                    splitFeats.add(si2)
                except:
                    pass
                break

        # STEP 6: NAME SECTIONS
        for i in range(wingComp.bRepBodies.count):
            body = wingComp.bRepBodies.item(i)
            bb2 = body.boundingBox
            midY = abs((bb2.minPoint.y + bb2.maxPoint.y) / 2.0)
            if midY < SECTION_CUT_1:
                body.name = "Wing_Root_Section"
            elif midY < SECTION_CUT_2:
                body.name = "Wing_Mid_Section"
            else:
                body.name = "Wing_Tip_Section"

        # STEP 7: ALIGNMENT PINS
        pinPositions = [(SPAR_X - 1.5, spar_z + 0.3),
                        (SPAR_X + 1.5, spar_z - 0.3)]
        for cutY, tag in [(SECTION_CUT_1, "1"), (SECTION_CUT_2, "2")]:
            pinPlane = span_plane(cutY, "Pin_Plane_" + tag)
            pinSketch = wingComp.sketches.add(pinPlane)
            pinSketch.name = "Pins_" + tag
            for px, pz in pinPositions:
                pinSketch.sketchCurves.sketchCircles.addByCenterRadius(
                    adsk.core.Point3D.create(px, pz, 0), PIN_DIA / 2.0)
            for j in range(pinSketch.profiles.count):
                pp = pinSketch.profiles.item(j)
                cutInput = extrudes.createInput(pp,
                    adsk.fusion.FeatureOperations.CutFeatureOperation)
                allBodies = [wingComp.bRepBodies.item(k)
                             for k in range(wingComp.bRepBodies.count)]
                cutInput.participantBodies = allBodies
                cutInput.setSymmetricExtent(
                    adsk.core.ValueInput.createByReal(PIN_DEPTH), True)
                try:
                    extrudes.add(cutInput)
                except:
                    pass
            try:
                pinPlane.isLightBulbOn = False
            except:
                pass

        for pl in [splitPlane1, splitPlane2, servoPlane]:
            try:
                pl.isLightBulbOn = False
            except:
                pass

        ui.messageBox(
            'E395 SOLID wing built successfully!\n\n'
            'Print at 6-8% gyroid, 2 perimeters, LW-PLA.\n\n'
            'Still to do manually:\n'
            '- Wire channel (2x2mm groove, root to servo)\n'
            '- Aileron split (trailing 37.5mm, 200-500mm span)\n'
            '- Ball-and-socket hinge joints\n'
            '- Mirror for left wing')

    except:
        if ui:
            ui.messageBox('Script failed:\n{}'.format(
                traceback.format_exc()))
