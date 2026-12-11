# Porsche 959 · Wilson's Group B Archive

[← Back to the catalogue](../../README.md)

[Chinese viewer](https://wilsonmah.github.io/group_b_archive/cars/porsche-959/?lang=zh) · [English viewer](https://wilsonmah.github.io/group_b_archive/cars/porsche-959/?lang=en)

![Porsche 959](images/Porsche_959_Preview.png)

The Porsche 959 in the Rothmans livery of the Paris–Dakar car Nº 186 (1986). Download the repository and open `index.html` in this folder in any WebGL browser to use it offline; the viewer embeds the model and textures.

> **Status: checked 1:1 against photos.** The body was overlaid on a side photo of car Nº 186 (IAA 2017), scaled so the wheel centres coincide and rendered with a camera matched to the photo's (about 4.7 m away, so the perspective agrees). Greenhouse, doors, arches and decals were then corrected to the overlay with a metric grid. Rear, front and three-quarter photos of the same car in the Porsche Museum were used for the tail, bonnet, roof and graphics. Hidden structure is reconstructed, not measured.

## Body and livery

- **Proportions:** scaled to the published 959 figures: wheelbase 2.272 m, length 4.26 m, width 1.84 m. The overhangs are set 911-style, short at the front and long at the rear, and the front and rear wings are flared wider than the doors. Wheel-centre half-tracks are 0.752 m front and 0.775 m rear.
- **Stance:** from the photos the car sits high on tall tyres (rolling radius 0.36 m). Measured against the wheel diameter, the sill is at about 0.30 m, the window sill at 1.02 m, the roof at about 1.40 m and the headlamp centres at 0.80 m. The arches hug the tyres (0.415 m either side of the axle and 0.44 m above the hub) and have black liners. The wheels are white, with seven broad spokes, triangular windows and five wheel nuts round a dark centre.
- **Shape:** the body is lofted from smooth cross-sections, so the lines run without kinks from nose to tail.
  - **Nose:** calibrated detail by detail against close crops of the museum (187) and studio (186) photos.
    - **Headlamps:** in the 911 manner, tall front-wing humps rise above a low, crowned bonnet. Round headlamps sit in the fronts of the humps, with centres 0.58 m out and 0.80 m up. They are tilted back about 28° with the hump face and toed out a little. Each has a white wing lip, a deep black bowl, a chrome ring, and a fluted clear lens over a silver reflector, with about 0.20 m of glass.
    - **Bumper shape:** the bumper wraps round at the corners in plan view. In side view it is convex, rolling back under the intake to a receding chin and rounding over into the bonnet edge. Its lower edge is at about 0.43 m.
    - **Bumper detail:** a red band about 35 mm deep runs along the bonnet's front edge and on under each headlamp. Below it, a gold strip carries two brass mesh panels either side of a centre bar, with shut lines at their ends. The black intake (V brace behind the mesh) spans about ±0.33 m, from 0.49 to 0.645 m. Long amber indicators wrap round the corners just below the gold, with two black vents under each. A row of holes runs under the intake, and a ribbed blue under-guard with a black undertray hides the underside.
  - **Glasshouse:** a narrow, domed 911-type roof with strong tumblehome, traced from the side overlay.
    - **Windscreen:** raked about 58°, from the cowl 0.58 m ahead of the centre to a header just above the centre of the wheelbase.
    - **Doors and glass:** the doors run from 0.60 m behind to 0.60 m ahead of the centre. The door glass reaches nearly to the roof rail, with a black door mirror on its front corner and the handle under its rear half.
    - **Fastback:** the roof stays high well behind the B-pillar and sweeps down to the engine lid about 1.45 m behind the centre. The black rear quarter windows (pecten and Shell) end in a point at the belt, under a broad white C-pillar.
  - **Roof:** two red rally beacons at the back corners and a whip aerial.
  - **Sides:** wide hips over the rear axle, with an oval intercooler intake let into the top of each rear wing.
  - **Tail:** the 959's loop wing is a thick white blade on broad white pods rising from the rear wings, with the intercooler's bright fins showing beneath it. Below it are:
    - a large amber indicator at each corner, wrapping onto the side, with a red lamp inboard of it;
    - a row of round vents between the lamps;
    - twin black mesh grilles low at each corner;
    - a white plate (BB-PW 742) right of centre, a single tailpipe and an underguard.
  - **Mud flaps:** large white flaps behind all four wheels.
- **Livery:** the roof, bonnet and upper body are white, and the lower body, bumper and tail panel are royal blue.
  - **Stripes:** a gold band edged above with a thin red line runs along the top of the blue. It sits just under the side windows on the doors and follows the top of the front wings. It sweeps down behind and under the headlamps, crosses the nose along the bumper's top edge (wider there), and follows the rear hips to the tail.
  - **Door:** a large, almost square Nº 186 panel with its vsd (white on red) and NASA (blue on yellow) header sits at the front of the door. Beside it, Rothmans and a wide PORSCHE run back onto the rear wing, with DUNLOP and BILSTEIN right-aligned to the number panel. Every item is placed from the overlay.
  - **Front wings:** SCHMITTHELM, DUNLOP and BILSTEIN ahead of the front wheels, in a different order on each side (as on the car).
  - **Rear wings:** two Trophée Olympia roundels, BOSCH, RECARO, Shell and a white AFRICATOURS plate behind the wheel, and KK Turbolader over the arch.
  - **Top:** a white banner with vsd, PORSCHE and NASA crosses the top of the windscreen, and Rothmans and PORSCHE in blue on the roof read from behind. On the bonnet, from the front: a black Shell, the white plate (BB-PW 742), the vsd/NASA sticker, PORSCHE, Rothmans and a dark Rothmans Racing oval.
  - **Aspect ratios:** every graphic keeps its artwork's aspect ratio.
- **Atlas:** the decals are drawn by `src/atlas.ps1` with System.Drawing (Windows PowerShell 5.1 or later).

## Mechanicals

- **Engine (58 parts):** a 2,849 cm³ (95 × 67 mm) flat-six, mounted longitudinally behind the rear axle, with the firing order 1-6-2-4-3-5. Details follow public descriptions of the engine:
  - **Block and heads:** air-cooled finned barrels under water-cooled four-valve heads, one per bank. Each bank has an intake and an exhaust camshaft, and every cylinder has two intake and two exhaust valves with springs.
  - **Crank and rods:** a six-throw crankshaft in a magnesium case, with six rods and pistons on a dry-sump system.
  - **Cooling and ancillaries:** a crank-driven axial cooling fan with its shroud, an alternator and belt, and timing chains.
  - **Intake and fuel:** an air plenum on top, six runners and a fuel rail with injectors on each bank.
  - **Exhaust and turbocharging:** six pipes run to two KKK turbochargers (a larger and a smaller one, as in the sequential system), with wastegates, then to a silencer and twin tailpipes.
  - **Intercoolers:** two air-to-air intercoolers sit in the rear flanks, joined to the plenum by charge pipes.
  - **Teardown:**
    - **Sideways, with each bank:** the barrels, heads, gaskets, camshafts, valves and cam covers.
    - **Up:** the plenum and runners.
    - **Down:** the sump and exhaust manifolds.
    - **Rearwards:** the turbochargers.
    - **Outwards:** the two intercoolers.
- **Gearbox and four-wheel drive (37 parts):** a six-speed gearbox sits between the rear wheels, ahead of the engine.
  - **Gear train:** six constant-mesh gear pairs, a reverse train with an idler, four sliding collars and four selector forks.
  - **Rear drive:** the output shaft ends in a pinion that drives the rear differential directly.
  - **Front drive:** a PSK (Porsche Steuerung Kupplung) multi-plate coupling at the front of the gearbox sends drive forward through a propshaft in the tunnel to the front differential. The real coupling varies the torque split; here it is modelled as a clutch pack.
  - **Differentials:** each has a fixed case and a separate crownwheel and carrier.
- **Suspension (32 parts):** double wishbones at both axles, each with two side-by-side blue spring-dampers (the real car's ride height was adjustable). There are ventilated discs with four-piston calipers and rack-and-pinion steering.
- **Chassis and cockpit:** a steel monocoque with a welded roll cage, a front subframe and a rear engine cradle. The cockpit is basic: a dash with five gauges, two bucket seats with harnesses, a steering wheel, pedals and a gear lever.
- **Cooling:** a front water radiator and fan, with coolant lines running back to the rear heads.
- Internal structures without public drawings are reconstructed from public descriptions and period cutaway drawings, for study and visual reference only.

![Suspension](images/Porsche_959_Suspension.png)

## Motion study

![Run mode: see-through car with the four-wheel-drive layout](images/Porsche_959_Run.png)

The "运转 / Run" tab opens a see-through view of the car, with close-ups of the powertrain, the engine and the gearbox.

- **Suspension travel:** in the front- and rear-axle views, a slider (or the road-undulation button) moves the wheels in heave, roll or single-wheel mode. Each corner is a four-bar linkage solved from the double-wishbone pivots; the damper pair swings with the lower arm and extends along its axis, and the half-shaft and track rod follow. The panel reports wheel travel, camber change, spring length and wheel-centre shift. Bump steer and anti-roll bar twist are not modelled.
- **Engine:** the crankshaft, six connecting rods and six horizontally opposed pistons are driven by one slider-crank model; opposing pistons share a crank-pin direction and move together. The four camshafts turn at half crank speed and open each cylinder's valves. The panel shows each cylinder's stroke in the firing order 1 → 6 → 2 → 4 → 3 → 5, one firing every 120°.
- **Gearbox:** in gears 1–6 the input path is shown in gold, the engaged pair and its collar in green, and the output path in blue. Reverse runs through an idler.
- **Four-wheel drive:** the output shaft drives the rear differential through the pinion, and the PSK coupling drives the front propshaft, front differential and the four driveshafts. Each wheel rolls at the speed of its own turning radius. The viewer models the PSK as a fixed split with open differentials, not the real variable torque split.
- **Steering:** drag the on-screen steering wheel. The front wheels follow Ackermann geometry at 15° of steering wheel per degree of road wheel; with 300° of lock the inner front wheel turns 22.5° and the outer 18.0°.

![Engine close-up in the Run mode](images/Porsche_959_Engine_Run.png)

![Engine, assembled](images/Porsche_959_Engine.png)

## Model files

- [Full car GLB](models/Porsche_959.glb)
- [Engine GLB](models/Porsche_959_Engine.glb)
- [Gearbox and 4WD GLB](models/Porsche_959_Drivetrain.glb)
- [Suspension, steering and brakes GLB](models/Porsche_959_Suspension.glb)

To rebuild, run this in this folder. The generators need only Python 3's standard library; the decal atlas needs Windows PowerShell.

```powershell
powershell -File src/atlas.ps1
python src/build.py; python src/export_units.py; python src/pack.py
```

## Sources

- **Specifications:** the published 959 figures for wheelbase, track, overall dimensions, engine type and capacity (2,849 cm³, 95 × 67 mm), six-speed gearbox, PSK four-wheel drive and double-wishbone suspension with two dampers per wheel. These are quoted from memory and have not been re-checked against a source. Check them before relying on them.
- **Body, livery and stance:** photographs of the Rothmans Paris–Dakar 959s, used only for comparison and not distributed with the repository. They are:
  - Nº 186 in side view at the IAA 2017 (Wikimedia Commons), used for the 1:1 overlay;
  - Nº 186 in the Porsche Museum, 2013 (Wikimedia Commons): side, front, front and rear three-quarter views;
  - earlier front, rear, snow (Nº 185) and auction shots.

Porsche, 959, Rothmans and the livery and sponsor names belong to their respective rights holders. This project is an unofficial, independent technical exhibition.
