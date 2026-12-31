---
nrhp_ref: '100007882'
name: B. Ikeuchi & Sons, Inc. Property
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-495 Mamane St.
gers_id: 0ddee238-8c9e-42a5-94b8-7f84f339c1b7
status: finished
held_reason: null
lon: -155.4693711
lat: 20.07957965
eave_height_m: 5.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007882.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007882.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007882
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 988907ee-26b9-41c0-8d04-42f4ba09fbb8
  judge_agent: 62c9cfb7-6c25-4d29-9e40-5c6560c1ead3
  fix_agent: 6a80705d-bfcd-45ac-a153-928e3ffb69bd
  rejudge_agent: 97ed4742-afa8-497e-b2c0-94a943a6e554
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.4693711
  lat: 20.07957965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002d5beb8b046f63c086d3388a62143440744ccc69056f63c0622530e763143440d3b029a1056f63c02a87bb1f5c1434408cbf48c3046f63c04f35c4c25a1434402d5beb8b046f63c086d3388a62143440
  bbox:
  - -155.4694372
  - 20.0795099
  - -155.469305
  - 20.0796494
publishable: true
---

# 100007882 - B. Ikeuchi & Sons, Inc. Property

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

NPS PDFs placeholder PNGs. Substitute: Hawaii DLNR state nomination PDF, Section 7 read and Photos 1-2 viewed. Hardware Store (1927) single-story, 34x38 ft, shiplap, bracketed cornice/parapet obscuring hip roof parallel to Mamane, totan pent awning wrapping Mamane and Lehua, 4 bays (3 display windows + recessed double entry right of center), transom bank, Lehua totan enclosure with sliding barn door and vents, mint-green paint (photos).

## Match decision

Queue-top 0ddee238: point-in-footprint, OSM name 'B. Ikeuchi & Sons, Inc', score 110, 11.3x13.4 m vs nomination 10.4x11.6 m (difference = awning/sidewalk enclosure). This is the Hardware Store only; Residence (21fe90e4, north), Orchid House and Paint Warehouse are separate footprints - complex flagged, not modeled.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/steps, palette.

## Palette / heights

Eave 5.0 m, total 6.4 m (see sculpt.py docstring for basis).

## Gaps

Other 3 contributing buildings not modeled; sign lettering not modeled; mezzanine interior n/a.

## Stage 5 (fix round, re-judge pending)

Judge HELD (mean 3.30): materials/colour failure plus occluded storefront.
Root cause: wall material had a coloured texture but no baseColorFactor, so
the renderer defaulted to beige. Fixes: light clapboard texture +
baseColorFactor so walls render mint-green; roof/awning changed from sage to
grey totan, distinct from the walls; Mamane and Lehua awnings are single
continuous planes (no sawtooth), set below a raised transom bank
(4.3-4.85 m) so display windows, recessed double entry and transoms are all
legible; Lehua sliding barn door given a track and the wire-screen/louvered
vents regularised to rectangles; finer wall panelization (0.8 m) against
bowtie window fragments; cornice brackets placed proud of the parapet at its
top (level was already correct). Parapet wrap beyond Mamane+Lehua could not
be verified — no nomination photos in cache (NPS PDFs are placeholders) — so
street-face parapets only, flagged in sculpt.py. Hardware Store only;
Residence/Orchid House/Paint Warehouse are separate contributing footprints,
not modelled. Quality verdict unchanged pending re-judge.

## Judge reviews

# JUDGE — 100007882 B. Ikeuchi & Sons, Inc. Property

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt) — separate critical judge per SKILL.md judge loop; sculptor's README/sculpt.py read for identity/footprint caveats only, geometry not edited. Viewed `render.png` plus an opposite-elevation render from `candidate.gltf` (judge-side flip of `pipeline/render_gltf_png.py` projection, saved outside repo) because the default isometric hides the principal facade.

## Evidence basis

NPS Text and Photos PDFs are both 1,965-byte placeholder PNGs, not digitized. Judged against substitute Hawaii DLNR state nomination Section 7 + Photos 1-2 as recorded in README/sculpt.py (1927 Hardware Store, 34x38 ft, shiplap, bracketed parapet obscuring hip roof parallel to Mamane, totan pent awning wrapping Mamane+Lehua, 4 bays, transom bank, Lehua barn door/vents, mint-green paint).

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / colour | 2.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.30** |

Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Verdict: HELD

Below pass bar — ships with honest quality per SKILL.md, fix round required addressing largest discrepancy, then independent re-judge.

## Largest discrepancy

Materials/colour failure plus occluded storefront: walls render beige/tan, not the documented mint-green (WALL is mint but clapboard texture/render overrides it), roof is sage; and the wrapping awning renders as sawtooth triangles hiding the three display windows, recessed entry and transom bank that define the 4-bay front.

## Footprint / identity

Point-in-footprint, OSM name match, score 110; 11.3x13.4 m vs nomination 10.4x11.6 m explained by awning/sidewalk enclosure — plausible, but model walls fill the full awning-inclusive rectangle, so wall plane is ~0.5-0.9 m proud of documented store box. Complex flagged.

## Regression + detail pass

Window regularity: FAIL as rendered on Lehua/rear (bowtie/black fragments); front bays regular in code (3 display + entry, transom bank) but illegible under awning. Silhouette: parapet + hip-behind-parapet + awning wrap is the right silhouette (strength); no invented signage/finials. Over-complication: segmented awning + many small vents add noise without legibility — simplify panels, keep counts.

## Specific fix instructions (next round)

1. Fix material pipeline so shiplap walls actually render mint-green and totan awning/roof reads corrugated metal, distinct from wall colour; verify in render, not just WALL constant.
2. Continuous awning planes on Mamane and Lehua (no sawtooth), set so display windows + kick plates, recessed double entry (right of centre) and transom bank are all legible in a front render.
3. Lehua elevation: sliding barn door, wire-screen vent and louvered vents currently distort into black triangular fragments — regularise to rectangles at documented positions.
4. Check parapet: only Mamane+Lehua parapets modelled to 6.4 m while hip ridge 6.0 m shows fully from rear/side; confirm against photos whether parapet wraps further, and keep bracketed cornice at parapet top (currently correct level, keep).
5. Ship note must state Hardware Store only; Residence/Orchid House/Paint Warehouse are separate contributing footprints not modelled.

## Re-Judge (stage-5 candidate, 2026-12-30)

Independent re-judge (did not sculpt or fix this model). NPS Text/Photos
in `.cache-nrhp-match/nps-hi/` re-checked: both 1,965-byte placeholder
PNGs, not digitized — no Section 7/photos; judged against the substitute
Hawaii DLNR Section 7 + Photos 1-2 evidence recorded in README. Viewed
`render.png` plus opposite-elevation render from `candidate.gltf`
(hash-identical to `rounds/stage-5.gltf`), and compared with stage-3
opposite render for regression.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / colour | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.50** |

Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

### Verdict: PASS (at the bar)

Regression vs stage-3: no regression; flagged defects substantially
fixed — walls now render mint-green with grey totan roof/awning distinct
from them, both awnings are continuous planes (stage-3 sawtooth gone),
the 4-bay Mamane front (display windows, recessed entry) and transom
bank above the awning are legible, cornice brackets sit at the parapet
top, and the Lehua sliding barn door reads as a dark rectangle under
its awning. Hardware Store only; Residence/Orchid House/Paint Warehouse
remain separate unmodelled footprints (correctly flagged).

Largest remaining discrepancy: transom-bank and Lehua/rear vent panels
still render as black bowtie/X fragments rather than regular rectangles,
and the awning planes end in sharp triangular tips at the corners. Mint
is somewhat saturated and the wall panel grid dominates; parapet wrap
beyond Mamane+Lehua remains unverified (no nomination photos), and the
model walls fill the awning-inclusive footprint, ~0.5-0.9 m proud of the
documented store box.
