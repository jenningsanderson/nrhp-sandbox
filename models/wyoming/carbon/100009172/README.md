---
nrhp_ref: '100009172'
name: Lora Webb Nichols House
state: wyoming
county: Carbon
city: Encampment
address: 808 Winchell Ave.
gers_id: 7f144510-74cc-4238-bcc7-48becfe41a02
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: top candidate 7f144510 unnamed, 6.2 m from NRHP point, 10.4x9.2
  m, 95.7 m2, ML height 3.22 m, OSM+Microsoft ML, Winchell-grid orientation; accepted
  as the house. Other candidates are outbuilding-sized except long 2251781a NE. Listing
  has 3 contributing buildings, only the house modelled. NPS nomination not digitized
  (pdfhost placeholder), so form rests on substitute sources
lon: -106.796201
lat: 41.20705
eave_height_m: 3.55
total_height_m: 7.6
materials:
  nomination_text: 'not digitized at NPS pdfhost (placeholder returned 2026-12-30):
    https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009172.pdf'
  nomination_photos: 'not digitized at NPS pdfhost (placeholder returned 2026-12-30):
    https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009172.pdf'
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009172
  substitute: 'Wyoming History News Dec 2025, Heap-O-Livin (courtesy of the nomination
    application), with 1904 photo of 808 Winchell Ave, Lora Webb Nichols Collection,
    Grand Encampment Museum: https://wyohs.org/wp-content/uploads/2026/08/December-2025-Vol-72-No-10_web.pdf'
sculpt: sculpt.py
anchor:
  lon: -106.796201
  lat: 41.20705
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 3
  wkb: 01030000000100000005000000465b9544f6b25ac07d941117809a44409b030473f4b25ac04e44bfb67e9a44402aaa7ea5f3b25ac0880e8123819a4440d6011077f5b25ac0b75ed383829a4440465b9544f6b25ac07d941117809a4440
  bbox:
  - -106.796281
  - 41.206992
  - -106.796121
  - 41.207108
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009172 - Lora Webb Nichols House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `candidate.gltf` equals `rounds/stage-5.gltf`, cmp-verified; judged `rounds/stage-1..3.gltf` retained untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NW front view) and compared with the 1904 photograph. No generic generator, no photo textures. Index/county README/JUDGE not touched. Status: **STAGE-5 FIX PENDING RE-JUDGE** (stage-3 judge HELD, mean 3.20, footprintProblem `one-of-several`), publishable false.

## Evidence (substitute sources; nomination not digitized)

The NPS nomination Text/Photos PDFs are **not digitized** — pdfhost returns a placeholder image for both (checked 2026-12-30, cached as a negative result; no 429). This sculpt therefore rests on labelled substitute sources: *Wyoming History News* (Wyoming Historical Society, December 2025), "Heap-O-Livin: The Lora Webb Nichols House Receives National Registration," whose information is courtesy of the National Register application written by Nancy Anderson, with a 1904 photograph of 808 Winchell Avenue (Lora Webb Nichols Collection, Grand Encampment Museum) and a doorway photograph of Lora at the house. Article facts: built 1901 by rail-builder James Kyner during Encampment's copper boom; home in succession to U.S. Forest Service rangers James Blackhall (Hayden National Forest supervisor) and Evan Williams; photographer/businesswoman Lora Webb Nichols owned it 1938 until her death in 1962 and called it "Heap-O-Livin." The 1904 photo shows a 1.5-storey light-sided house with a steep cross-gable roof, a front-facing gable wing, a porch under the main eave, tall narrow double-hung windows, a brick chimney, and a picket fence (not modelled). No Mapillary panorama coverage exists in Encampment, and 2017 street imagery (toebee, CC BY-SA 4.0) does not resolve this house, so current colour and exact opening rhythm are **inferred** from the 1904 photo and period form — a stated gap for the judge, to be revisited if the nomination is digitized.

## Match decision / footprintProblem evidence

Top candidate `7f144510-74cc-4238-bcc7-48becfe41a02` v3, unnamed (OSM + Microsoft ML Buildings), 6.2 m from the NRHP point, 10.4 m (NW-SE) x 9.2 m (NE-SW), 95.7 m2, ML height 3.22 m (eave-biased), oriented on the Winchell Ave grid (front NW, as with the Willis House down the street). Accepted as the house: point-adjacent and house-sized. The other candidates are outbuilding-sized (`048ca4d2`, `1375bd60`, `12eb8935`) except the long `2251781a` structure NE (19.8 x 8.0 m), none assignable to named contributing resources without the nomination text. Identity confidence: **medium** (no name, no nomination to check against). The listing has 3 contributing buildings; only the house is modelled, so footprintProblem: `one-of-several`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

5 (judge fix, substitute evidence — nothing invented beyond the judge fixes): eave lowered 4.6 → 3.55 m and roof steepened (ridge 7.6 m) toward the 1.5-storey proportions in the 1904 photo, blank frieze band removed (thin eave trim only), wing gable window shrunk to 0.55 m wide at photo scale; opening heights refit to the lowered eave (upper end windows now small in the gable triangles, rear upper windows dropped rather than placed in the roof slope). Porch extent/posts, wing-front window count and cream hue remain inferred/unconfirmed; re-sculpt from the nomination if/when NPS digitizes it (judge fix 1, not yet possible). Other two contributing buildings still unmodelled/unidentified. FOOTPRINTS/anchor unchanged.

1 Massing: main block with steep gable (ridge NE-SW), front-facing cross-gable wing on the SW portion of the NW front, porch mass with shed roof. 2 Openings/features (inferred rhythm from the 1904 photo): wing-front paired windows and gable window, porch door and window, porch posts/rail/steps, NE/SW end and SE rear windows, chimney. 3 Materials: foundation and eave-frieze bands, porch entablature, corner boards. Render (NW) viewed: cross-gable + porch composition reads against the 1904 photo; clapboard texture carries the pale siding colour.

## Palette / heights

Pale cream clapboard (texture carries the colour; 1904 photo is monochrome, so hue is inferred), dark shingle roof, pale trim, dark glazing. Stage-5 eave 3.55 m, ridge 7.6 m estimated from the 1904 photo and footprint (ML height 3.22 m not used).

## Gaps / unmodelled complex members

Two other contributing buildings unmodelled and unidentified (nomination unavailable). Opening count/placement, porch extent, siding colour, and any post-1904 alterations are inferred, not documented — the weakest-evidence sculpt of this batch; re-sculpt from the nomination if/when NPS digitizes it.

## Judge reviews

# Independent stage-3 judge — 100009172 Lora Webb Nichols House

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (cmp clean; sha256
`516d0e8b3f4cc024ca2433b040347397527ac93a520b8329248910c3f3ae6b5b`).

## Evidence viewed

- The NPS nomination Text/Photos PDFs are not digitized (pdfhost placeholder,
  checked 2026-12-30; no NPS fetch made by this judge). Evidence is the
  labelled substitute in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/`
  (`100009172-substitute-wyohs.pdf`, `100009172-art-10.png`): *Wyoming History
  News* (December 2025), "Heap-O-Livin," information courtesy of the National
  Register application, with a 1904 photograph of 808 Winchell Ave (Lora Webb
  Nichols Collection, Grand Encampment Museum) showing a 1.5-storey
  light-sided house, steep cross-gable roof with front-facing gable wing,
  porch under the main eave, tall narrow double-hung windows, brick chimney,
  picket fence. Built 1901; Nichols owned it 1938–1962. Current colour,
  exact opening rhythm and post-1904 alterations are not documented in the
  available evidence.
- `README.md`, `sculpt.py` (main block + front cross-gable wing + porch shed
  roof inside the 10.4 x 9.2 m outline, eave 4.6 m / ridge 7.5 m, inferred
  opening rhythm, corner boards/frieze bands) and `render.png` (NW front)
  viewed against the 1904 photograph.

## Identity / footprint

Identity accepted at medium confidence: top candidate
`7f144510-74cc-4238-bcc7-48becfe41a02`, unnamed, 6.2 m from the NRHP point,
10.4 x 9.2 m, 95.7 m2, oriented on the Winchell Ave grid — point-adjacent and
house-sized, but with no name and no nomination text to check against. The
listing has 3 contributing buildings; only the house is modelled, the other
two are unidentified without the nomination.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.2** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).
Scores are capped by the substitute evidence: openings, colour and current
form are inferred from a single 1904 photograph, not documented.

## Largest discrepancy

Evidence, expressed in the model: the cross-gable + porch composition reads
against the 1904 photo, but the tall 4.6 m eave with its blank pale frieze
band makes the house read as a full two-storey block rather than the
1.5-storey house in the photograph, the wing gable window is oversized, and
the paired tall wing-front windows, porch extent and cream siding hue are
inventions the available evidence cannot confirm.

## Fixes, in order

1. Re-sculpt from the nomination if/when NPS digitizes it (Section 7 +
   photos): confirm identity, the other two contributing buildings, current
   colour/openings and any post-1904 alterations before raising scores.
2. Lower the eave / steepen the roof toward the 1.5-storey proportions in
   the 1904 photo, remove or tone down the blank frieze band, and shrink the
   wing gable window to photo scale.
3. Verify porch extent/posts and wing-front window count against any
   additional dated imagery (museum collection, street imagery) with
   attribution recorded; do not model the unidentified contributing
   buildings without footprints.

---

# Independent re-judge stage 5 — 100009172 Lora Webb Nichols House

Re-judge did not sculpt this model. `candidate.gltf` verified byte-identical
to `rounds/stage-5.gltf` (cmp clean; sha256
`54724a690b638719f6b834140356009c621a2b0eb86495772d197d9ec72cb468` for both;
stage-3 hash differs), so the stage-5 candidate is what was judged. No NPS
fetch and no Overpass use by this re-judge; cached substitute evidence only.

## Evidence viewed

- Substitute evidence, as at stage 3: the NPS nomination Text/Photos PDFs
  are not digitized (pdfhost placeholder, checked 2026-12-30), so evidence
  is the labelled substitute in cache (`100009172-substitute-wyohs.pdf`,
  `100009172-art-10.png`): *Wyoming History News* (December 2025),
  "Heap-O-Livin," information courtesy of the National Register
  application, with a 1904 photograph of 808 Winchell Ave (Lora Webb
  Nichols Collection, Grand Encampment Museum) showing a 1.5-storey
  light-sided house, steep cross-gable roof with front-facing gable wing,
  porch under the main eave, tall narrow double-hung windows, brick
  chimney. Current colour, exact opening rhythm and post-1904 alterations
  remain undocumented in the available evidence.
- Stage-5 `README.md`, `sculpt.py` `build5()` and `render.png` (NW front)
  against the 1904 photograph: eave lowered 4.6 -> 3.55 m and roof
  steepened (ridge 7.6 m) to 1.5-storey proportions, blank frieze band
  removed (thin eave trim only), wing gable window shrunk to 0.55 m wide,
  opening heights refit to the lowered eave, upper end windows small in
  the gable triangles. Nothing new invented beyond the judge fixes.

## Identity / footprint

Identity accepted at medium confidence, unchanged from stage 3: top
candidate `7f144510-74cc-4238-bcc7-48becfe41a02`, unnamed, 6.2 m from the
NRHP point, 10.4 x 9.2 m, 95.7 m2, oriented on the Winchell Ave grid —
point-adjacent and house-sized, but with no name and no nomination text to
check against. The listing has 3 contributing buildings; only the house
is modelled, the other two remain unidentified without the nomination.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.20** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled
one-of-several, substitute-evidence). Mean unchanged from stage-3 3.20:
the proportions/frieze/gable-window fixes are real, but scores remain
capped by the substitute evidence — openings, colour and current form are
inferred from a single 1904 photograph, not documented.

## Largest discrepancy

Evidence, expressed in the model: the house now reads 1.5-storey against
the 1904 photo, but the paired tall wing-front windows, porch extent/posts
and cream siding hue remain inventions the available evidence cannot
confirm, and the other two contributing buildings are unmodelled and
unidentified. Re-sculpt from the nomination if/when NPS digitizes it
before raising scores.

## Regression check

Stage 3 -> 5: accessor footprint bbox unchanged, height 8.15 -> 8.05 m
(chimney) as the eave lowered and roof steepened; regular windows stay
regular, wing gable window intentionally shrunk to photo scale, rear
upper windows intentionally dropped rather than placed in the roof slope
(correct for 1.5 storeys, not a feature loss), blank frieze removed, no
new openings invented. No regression found.
