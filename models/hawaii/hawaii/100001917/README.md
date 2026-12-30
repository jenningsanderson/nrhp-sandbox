---
nrhp_ref: '100001917'
name: International Longshore and Warehouse Union (ILWU) Jack Wayne Hall Building
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3720 Honoka'a-Waipi'o Rd.
gers_id: f7008dd4-e945-4a48-a6ae-48ad70bba28a
status: finished
held_reason: null
lon: -155.471843475
lat: 20.080299125
eave_height_m: 3.4
total_height_m: 7.44
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001917
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: f05b2e23-9355-4c7e-8168-c3e167dc94cf
  judge_agent: 4cd270a7-17db-42f6-b6d6-092ce4246cdb
  fix_agent: ee00a409-8924-4bba-958d-af3bb63e04db
  rejudge_agent: bfbe1b11-d0b9-45bf-8f02-8fca665125d6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.471843475
  lat: 20.080299125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000388600e0186f63c05ae48d8296143440c60c9e531a6f63c04611082a991434406fe6a1001b6f63c0577e744584143440e15f048d196f63c094d0a79f811434402fcf392e196f63c0f399a2128d143440cac4ad82186f63c0ad3594da8b14344088be164f186f63c0269bbc1292143440edc8a2fa186f63c0977e784c93143440388600e0186f63c05ae48d8296143440
  bbox:
  - -155.4720462
  - 20.0801029
  - -155.4717174
  - 20.0804621
publishable: true
---

# 100001917 - International Longshore and Warehouse Union (ILWU) Jack Wayne Hall Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read; nomination photos in Text PDF viewed (Photos PDF placeholder). Stran Steel Arched Rib 40 Quonset hut 40x100 ft, 24.4 ft high, totan cladding, raised concrete foundation, tongue-and-groove stepped-gable false front on highway/south end with three jalousie windows, one-story 40x20 ft office at south end with shed roof, green makai end wall with pent awning + basement double doors, covered walk Hilo side, covered lanai Waipio side, two double doors and six pairs of 1x1 sash per side wall. White false front/office, silver-grey arch, green makai end (photos).

## Match decision

Point-in-footprint f7008dd4 (score 90, 790 m2, 36.3 m long incl. office, 19.1 m wide incl. side covers). Quonset core modeled 12.2 m wide (40 ft stated) centered in footprint, office 6.1 m (20 ft) at south end, side covers to footprint edges. Identity confidence: high.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented (or labeled inferred) doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/columns/steps, palette.

## Palette / heights

Eave 3.4 m, total 7.44 m (see sculpt.py docstring for basis;
Overture height/floors were null for the chosen footprint unless noted).

## Gaps

Arch profile approximated with 8 explicit facets; side windows placed on vertical plane at arch springing. Retaining wall/highway context not modeled.

## Stage 5 (judge fix round, re-judge pending)

Largest discrepancy fixed: every side door/window is re-seated on the arch
profile — opening planes follow the 40 ft semicircular section (centre
v=7.1, r=6.1 m, centre h=1.34 m on the raised foundation), inset as height
rises (window heads at 3.05 m now sit at v=12.96/1.24, inside the skin,
instead of floating on vertical planes at v=13.2/1.0), with mullions
following the same inset. False front simplified from three full-width
tiers to a single central raised step with three jalousie windows and an
'ILWU Jack Wayne Hall' sign field. Office side elevations added: picture
window with flanking sliders on both sides, hinged entrance door Hilo side.
Roofs coloured separately: pale/white office shed (trim), weathered dark
Hilo covered-walk roof (accent — the photographed rust tone is not in the
4-material palette, and accent green is retained for the makai end),
silver-grey arch and lanai roof, green makai end and pent awning. Makai
basement doors recessed in a shadow bay under the awning; four screened
louver openings added on the makai end. Covered-walk/lanai posts densified
to a 4x4-post rhythm; lanai lava-rock low wall + screen slats added.
Quality verdict unchanged (HELD, judge mean 3.30); re-judge pending.

## Judge reviews

# Judge review — 100001917 ILWU Jack Wayne Hall Building

Judge identity: independent judge (did not sculpt). This agent did not sculpt
this building; review is against nomination evidence and the candidate model
only. No sculpt.py/README/index files were edited by the judge.

Evidence basis: Section 7 + summary read in cached Text PDF; Photos PDF is a 1,965-byte placeholder PNG, so embedded nomination Photos #2, #3, #6 (highway facade, Hilo side, makai end) and interior arch view in the Text PDF were viewed. Render.png plus opposite/azimuth re-renders viewed.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / colour | 3.0 |
| Footprint fit | 4.5 |
| **Mean** | **3.30** |

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Category notes: Massing: 40x100 ft arch, 40x20 ft office, side covers and makai basement all present; false-front tiers overdone. Openings: counts right, placement plane wrong; office side windows missing. Features: covered walk/lanai roofs and columns present but sparse; sign, screens, louvers missing. Materials: white office/silver arch/green end right, single grey roof material wrong for office/side roofs. Footprint: point-in-footprint, stated dimensions reproduced closely — strongest category.

## Regression / detail pass

Window count/rhythm per side is regular (6 pairs + 2 double doors) with no invented irregularity, but their plane is geometrically wrong for a Quonset — a regression-class detail error. Silhouette: arch crown 7.44 m (24.4 ft stated) and office/false-front sequence read correctly; stepped tiers over-complicate the photographed central step. Sign missing.

## Largest discrepancy

Side-wall doors/windows are placed on vertical planes at the arch base (v=1.0 and v=13.2, heads at 2.75-3.05 m) where the modeled arch springing is only 1.2 m high, so the six sash pairs and two double doors per side float outside/through the curved Quonset skin instead of being cut into it, inset as height rises.

## Specific fix instructions (next round)

1. Re-seat every side opening on the arch profile: inset each door/window plane (or tilt it to the local arch tangent) so sills/heads follow the 40 ft semicircular section on its ~4 ft foundation; verify in a side elevation that no opening protrudes beyond the corrugated skin.
2. Simplify the false front to the photographed single central raised step with three jalousie windows and 'ILWU Jack Wayne Hall' sign field, rather than three full-width tiers; add office Hilo-side picture window with flanking sliders and hinged entrance door, and the similar mauka window treatment.
3. Colour roofs separately: white/pale office shed roof, weathered/rust-toned Hilo covered-walk roof, silver-grey arch, green makai end; recess makai basement doors under the pent awning and add the four screened louver openings. Increase covered-walk/lanai column rhythm toward the documented 4x4 posts and add lanai screen/lava-rock wall read.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: cached nomination Text PDF Section 7 (Photos PDF is a
1,965-byte placeholder; embedded photos as noted above) or, where marked,
not-digitized status. Viewed `render.png`, an opposite-elevation re-render
from `candidate.gltf` (hash-identical to `rounds/stage-5.gltf`), and
stage-3 front/opposite for regression. No sculpt.py/README/index edited.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / colour | 3.0 |
| Footprint fit | 4.5 |
| **Mean** | **3.60** |

Verdict: **PASS** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Stage-5 fix verified: side sash pairs/double doors now sit inset on the arch profile with no protrusion beyond the Quonset skin in side/opposite views; false front simplified to a single central step with three jalousies + sign field; office picture-window/slider elevations and Hilo entrance added; makai basement doors recessed with four screened louvers; denser 4x4-post walk/lanai rhythm with lava-rock wall/screen slats. Regression vs stage-3: window rhythm stays regular (6 pairs + 2 double doors/side), silhouette simplified correctly; no over-complication added.

Largest remaining discrepancy: Roof colours still not fully photographic: the Hilo covered-walk roof renders in the green accent rather than the weathered/rust tone, so materials stays 3.0 despite correct white office, silver-grey arch and green makai end.
