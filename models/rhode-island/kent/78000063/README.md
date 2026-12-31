---
nrhp_ref: '78000063'
name: Caleb Greene House
state: rhode-island
county: Kent
city: Warwick
address: 15 Centerville Rd.
gers_id: c60a276f-760b-450e-b122-3d4e059577e9
overture_version: 2
status: held
lon: -71.4605987625
lat: 41.6989201875
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000063
sculpt: sculpt.py
anchor:
  lon: -71.4605987625
  lat: 41.6989201875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b51bd8857add51c05e2a36e675d9444061bb20c77bdd51c0a6c28eb575d944401a8288797bdd51c0f0f6c54a71d944407a62e7b779dd51c09c548f8f71d9444033ca8ee879dd51c0ca70975874d944405730e01b79dd51c0471cb28174d9444092e9d0e979dd51c01ff46c567dd944403268322d7bdd51c0c694fe147dd94440b51bd8857add51c05e2a36e675d94440
  bbox:
  - -71.4606798
  - 41.6987699
  - -71.4605169
  - 41.6991375
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; assumptive/reassigned/merged-or-partial-complex identity per
  README match decision; ships held with quality noted
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; assumptive/reassigned/merged-or-partial-complex identity
    per README match decision; ships held with quality noted
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: 49e82177-ba9c-47ff-b031-b377dcaa5c06
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000063 — Caleb Greene House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000063.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1800 two-and-one-half-storey gable-roofed timber frame, four-bay facade, large brick centre chimney, faces south onto Centerville Rd set right on sidewalk (photo 1 from southeast).
- One-storey gable ell east, two-storey gable ell west end of north/rear side, mid-20th-c. auditorium ell off rear of east ell connecting to modern three-bay garage (NE ell not visible from street).
- Front entrance fluted pilasters, cushion-frieze entablature, dentil/modillion pediment; splayed lintel caps first floor/ends, second-floor front windows abut eaves with cornice mitered round frames; clapboard main/east, shingled NW/NE ells.

## Match decision

Chosen candidate 0 (c60a276f) score 31.6 dist 8.4m area 312.0m2: southernmost complex footprint on Centerville frontage (south edge ~6m from NPS point), 9m four-bay main block + east projection + long north arm = ells/auditorium/garage merged. Rejected candidate 1 (af21583a, 13.2x23.1m rectangle set ~10m farther north) as the mid-century brick commercial building east / set-back neighbour, and Warwick Annex west. Complex/merged footprint flagged; identity assumptive but convergent. 2026 Warwick HDC minutes confirm house still extant, demolition not approved.
Chosen GERS c60a276f-760b-450e-b122-3d4e059577e9 (Overture version 2, area 312.0m2).
Anchor = footprint ring vertex-mean (-71.4605987625, 41.6989201875), never the NRHP
point (-71.46043426799997, 41.69882359700006). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.4m /
   total 9.2m from documented storeys/form and photos
   (Overture height: 3.221173048019409).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Stage 5 (fix round, 2026-12-30)

Judge HELD 2.50; largest first: added the documented link block inside the
footprint connecting east ell to the auditorium arm (was a visible gap).
Rechecked the footprint polygon in the sculpt frame: the NW ell rectangle
lies inside the west block of the merged footprint, so it was retained
rather than deleted as outside. Brick accent chimney (was white), granite-grey
foundation band, fluted entrance pilasters + dentil row, rear/NW/link windows,
garage-door panel lines and auditorium/garage junction band. Regression:
bbox unchanged vs stage 3, windows regular, no invented silhouette detail.
`rounds/stage-5.gltf` = candidate, verified with `~/.local/bin/uv run python
sculpt.py`; re-rendered `judge-render.png`. Awaiting independent re-judge;
no new score claimed, front matter unchanged.

## Judge reviews

# Judge review — 78000063 Caleb Greene House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 2.5/3/2.5/2.5/2 = 2.50
Verdict: HELD
Largest discrepancy: Two-storey NW ell (u -6.9..-1.2, v -6.6..-1.0) sits outside the footprint and disconnects east ell from auditorium/garage arm, leaving a visible gap in the render
footprintProblem: merged

## Per-category justification

- Massing/roof 2.5/5: 2.5-storey four-bay main block (eave 6.4/ridge 9.2 m), 1-storey east ell and long north auditorium+garage arm present. Deductions: NW ell invented west of footprint diagonal; auditorium (4.2 m) and garage (3.4 m) are undifferentiated long gabled blocks with no break in form/material; main roof/chimney proportions coarse vs photo 1.
- Openings/bays 3/5: South facade 4 bays x 2 floors + door regular, second-floor windows abut eaves as documented; west end 3x2, east ell 2, auditorium 3 side windows, garage 3 doors. Deductions: rear/north and ell elevations largely blank; garage doors plain slabs; window lintel caps only as trim boxes on front.
- Features 2.5/5: Entrance pediment (pyramid + trim box), cornice/foundation bands, steps present. Deductions: fluted pilasters/cushion frieze/dentils absent; centre chimney white accent not large brick; no splayed lintels; shingled ells not distinguished from clapboard main.
- Materials/color 2.5/5: Dark brown clapboard wall (0.36,0.30,0.24) matches dark photo 1 tone; dark roof ok. Deductions: white chimney/foundation accent wrong for brick/granite; single wall texture for clapboard main + shingled ells/auditorium/garage.
- Footprint fit 2/5: Main+ east ell fill south footprint, but NW ell lies outside footprint (footprint west edge at v -6.6..-1.0 is u approx -0.5..5.8 diagonal, model ell u -6.9..-1.2) and auditorium west wall u -1.2 cuts across diagonal edge. Merged complex footprint only partially honoured.

## Identity assessment

Assumptive merged-complex match (312 m2, 8.4 m) convergent on Centerville frontage - southern main block identity plausible, but footprint merges house+ells+auditorium+garage and model invents NW ell outside it; identity of north arm as auditorium/garage unverified from photos (not visible from street).

## Regression/detail check

No window-regularity regression; added stage-3 trim is evidence-based. Silhouette: chimney present (wrong colour), no spire/finial confusion. Regression is spatial: stage-1 NW ell already outside footprint, carried through unchanged.

## Concrete fix instructions (fix round)

1. Delete or relocate NW ell inside footprint diagonal; connect east ell to auditorium arm with documented link block.
2. Recolour chimney brick, foundation granite; differentiate shingled ells and garage doors/material.
3. Add entrance pilasters/entablature and rear-elevation windows.

## Re-judge (stage-5, independent, 2026-12-30)

Independent re-judge (did not sculpt stage-5). Evidence: prior JUDGE/README/
sculpt.py, nomination Section 7 + photos in cache-kent-4, `judge-render.png`;
candidate.gltf hash-identical to rounds/stage-5.gltf. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Scores are
massing/openings/features/materials/footprint. Renderer ignores
baseColorTexture (walls beige); materials scored from sculpt.py values.

Re-judge scores: 3/3.5/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Documented east ell (u 2.1..6.2, v -10.5..-6.4) lies
almost entirely outside the merged footprint polygon (~2% of its rectangle
inside, checked in sculpt frame), so the footprint does not contain the
modelled complex even though the stage-5 link block closes the visual gap
footprintProblem: merged

- Massing/roof 3/5: Link block now connects east ell to the auditorium arm;
  2.5-storey four-bay main, east/NW ells and north auditorium+garage arm all
  present. Deductions: auditorium/garage still undifferentiated long gabled
  blocks; proportions coarse vs photo 1.
- Openings/bays 3.5/5: South 4 bays x 2 floors + door regular, second-floor
  windows abut eaves; rear/NW/link/auditorium windows added, garage doors
  panelled. Rear elevations no longer blank.
- Features 3/5: Fluted entrance pilasters, dentil row, pediment, cornice and
  junction bands, steps. Deductions: cushion frieze/modillions and splayed
  lintels only approximated; pediment still a pyramid.
- Materials/color 3/5: Brick centre chimney and granite-grey foundation now
  correct; dark clapboard main matches photo tone. Deduction: single clapboard
  texture for shingled ells/auditorium/garage, not distinguished.
- Footprint fit 2.5/5: Correction to prior judge: the NW ell rectangle is
  100% inside the west block of the merged footprint and was rightly retained.
  The overfill is the east ell (above) plus slight west-edge overfill of the
  auditorium arm against the diagonal footprint edge (~92% inside).
- Regression/detail: Bbox unchanged vs stage-3; windows regular, added trim
  evidence-based, chimney silhouette correct, no spire/finial confusion. No
  regression, but footprint fit remains below the bar, so HELD.
