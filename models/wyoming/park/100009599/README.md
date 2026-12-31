---
nrhp_ref: '100009599'
name: Sage Creek Community Club
state: wyoming
county: Park
city: Cody
address: 5677 Greybull Highway
gers_id: 52e7acca-19b2-4a75-83cd-de19df3b74b4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; detail provisional: nomination not posted, single substitute
  photo, side/rear inferred'
lon: -108.9852947
lat: 44.5120167
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009599
sculpt: sculpt.py
anchor:
  lon: -108.985294675
  lat: 44.512016700000004
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json top candidate)
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000006a0f20e80d3f5bc038a110018741464046ac6aee0d3f5bc0c45dbd8a8c414640d446753a103f5bc047e0b4858c414640c2099634103f5bc0bb2308fc864146406a0f20e80d3f5bc038a1100187414640
  bbox:
  - -108.9853655
  - 44.5119319
  - -108.9852238
  - 44.5121015
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; detail provisional: nomination not posted, single
    substitute photo, side/rear inferred'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 100009599 - Sage Creek Community Club

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and copies it to `rounds/stage-5.gltf`; stages 1–3 frozen as judged, stage 5 = candidate, hash-verified). Rendered NE with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the evidence photo. No generic generator, no photo textures. JUDGE.md not edited by the fixer. Status: **HELD (judge 2.90), stage-5 fix pending re-judge**, publishable false. No footprintProblem (none).

## Evidence (nomination not posted online; published photo viewed)

NPS pdfhost Text/Photos for 100009599 returned a 1,965-byte placeholder PNG, not a PDF (checked 2026-12-30; placeholder deleted from cache). Form is from the Alliance for Historic Wyoming August 2024 tour photo viewed in the shared cache (`100009599-ahw.jpg`) plus listing notices: Sage Creek Community Club formed 1922, cornerstone dated 1924, listed 19 Aug 2024; white clapboard hall, gable end with "SAGE CREEK COMMUNITY CLUB EST. CA. 1924" sign over one tall double-hung window, bracketed eaves with exposed rafter tails, raised concrete basement with a projecting water table, side entry platform with metal railing and steps; basement kitchen/dining, main-floor stage at one end. Mapillary: no panoramas within 400 m, so no Mapillary imagery used.

## Match decision

Top candidate `52e7acca-19b2-4a75-83cd-de19df3b74b4` v2 accepted: score 65.8, polygon-overlap 1.00 of footprint against the NRHP polygon, 11.2 x 18.8 m rectangle (209.8 m2), Overture height 2.98 m (reads low / eave-ish for a raised-basement hall). Next candidate is 234 m away. No footprintProblem. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: rectangle prism to 4.4 m eave, N-S gable roof to 7.6 m ridge, side entry platform. 2 Openings/features: gable-end tall window + sign band both ends, tall side windows, side door to platform, basement windows, steps and railings. 3 Materials/refinement: concrete basement band, water table, white corner boards, eave brackets all sides, chimney. Rendered NE with `pipeline/manual/render_fit.py` and viewed: gable end, sign band, platform and basement read against the photo (renderer shading greys the white clapboard; glTF wall colour is near-white).

## Palette / heights

White clapboard, grey shingle roof (recently replaced per AHW), white trim/sign board, dark sash and railing, grey concrete basement. Heights photo-estimated: eave 4.4 m, ridge/total 7.6 m (stage-3 chimney top 8.1 m removed stage 5 as unevidenced).

## Stage 5 fix round (pending re-judge)

Judge HELD 2.90 fixes applied: gable ridge built to 7.6 m (8.1 m was the chimney-top figure wrongly used as ridge); eave overhang widened with legible exposed rafter tails and gable knee braces; the documented gable now has a light sign board with dark border and lettering lines over a single tall one-over-one double-hung window (no vertical mullion, not a dark multi-pane band); platform railing is dark simple metal; raised basement is grey concrete separated from the clapboard by the projecting white water table; the unevidenced chimney is removed, so total height = ridge 7.6 m. Side/rear window rhythm, basement windows and door position remain inferred from hall typology and are labelled as such.

## Gaps / unmodelled

Nomination unavailable online — side/rear window rhythm, basement windows, door position and stage-end orientation are inferred from one gable-end photo and hall typology; sign text not modelled (lettering lines only). Judge should weigh the single-photo evidence base.

## Judge reviews

# Judge review — 100009599 Sage Creek Community Club

Independent judge: a separate agent who did not sculpt this model.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld. A provisional / substitute-photo model is not
passed on appearance alone.

## Scores (0–5)

- Massing/roof: 3.0
- Openings/bays: 2.5
- Features: 2.5
- Materials/color: 3.0
- Footprint fit: 3.5
- **Mean: 2.90**
- **Verdict: HELD**

## Evidence checked

Nomination not posted online: NPS Text/Photos are placeholders, not a
nomination, so there is no Section 7 or nomination photo set to judge
against. Evidence actually viewed: README.md, sculpt.py, render.png, and
the single substitute published photo in the shared Wyoming NPS cache
(`100009599-ahw.jpg`, Alliance for Historic Wyoming, August 2024) — a
close gable-end view: white clapboard, "SAGE CREEK COMMUNITY CLUB
EST. CA. 1924" sign board over one tall double-hung window, bracketed
eaves with exposed rafter tails / knee braces, raised concrete basement
with a projecting water table, and a side entry platform with a simple
dark metal railing at the right edge. Candidate verified equal to
stage 3: `candidate.gltf` and `rounds/stage-3.gltf` are identical
(sha256 bf506e011c977c16e3705bfe20c0916eb296ece8f8b26bd421e6b6957aaa8dc5).

## Identity check

PROVISIONAL / substitute-photo identity. The footprint itself is the
strong part: top candidate `52e7acca-19b2-4a75-83cd-de19df3b74b4` v2,
an 11.2 x 18.8 m rectangle with polygon-overlap 1.00 against the NRHP
polygon at 5677 Greybull Highway, next candidate 234 m away, anchor
unverified. But with no nomination and only one close gable-end photo,
the side/rear elevations, door position, stage-end orientation and
chimney are inferred from hall typology. That evidence base cannot
support a PASS on appearance, however plausible the hall reads.

footprintProblem (single allowed value): none (`null`)

## Largest remaining discrepancy

The roof is built to the wrong height and the one documented facade is
misread. sculpt.py passes TOTAL = 8.1 m — stated in the README as the
chimney top, with ridge 7.6 m — as the gable ridge height, so the roof
is too tall and steep for the shallow, wide-overhanging gable in the
photo. On that gable, the light sign board is modelled as a dark,
window-like band and the single tall double-hung window as a dark
multi-pane opening, so the building's identifying sign/window pair
does not read as photographed. Everything beyond that gable — side and
rear window rhythm, basement windows, side door, chimney — is invented.

## Specific fixes for next round

1. Obtain the nomination (SHPO / NPS digitization request) or photos of
   the side and rear elevations; label every inferred bay until then
   and keep the provisional/substitute-photo flag.
2. Fix the ridge: build the gable to the documented ridge height
   (~7.6 m per README, verified against the photo pitch), reserving
   8.1 m for a chimney only if a chimney is evidenced; widen the eave
   overhang and make the gable knee braces / rafter tails legible at
   the scale shown in the photo instead of token brackets on all sides.
3. Model the sign as a light board with a dark border field above a
   single tall double-hung window (one-over-one), not as a dark
   window band over a multi-pane window.
4. Verify or remove the invented chimney, basement windows and side
   window rhythm; keep the raised concrete basement and projecting
   water table, which are correct, and make the platform railing dark
   simple metal as photographed rather than white.
5. Check wall/basement tones in the glTF (near-white clapboard is
   correct; the grey render wash is a renderer artifact, not scored),
   but separate painted basement concrete from clapboard so the water
   table reads.

Judge touched only this JUDGE.md; sculpt.py and README.md were not edited.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld. A provisional / substitute-photo model is not
passed on appearance alone.

Evidence checked: prior JUDGE.md (2.90 HELD), README.md stage-5 notes,
sculpt.py stage-5 code, and render.png, against the substitute-photo
evidence as recorded in the prior review (nomination not posted online;
NPS Text/Photos are placeholders; the single Alliance for Historic
Wyoming August 2024 close gable-end photo: white clapboard, "SAGE CREEK
COMMUNITY CLUB EST. CA. 1924" sign over one tall double-hung window,
bracketed eaves / rafter tails, raised concrete basement with water
table, side entry platform with dark metal railing). Candidate verified
equal to stage 5: `candidate.gltf` and `rounds/stage-5.gltf` are
identical (sha256
855c0b4cf953b51b86fe541c9096fc0a7828e40a2acec17826b41bf9ea232174),
and differ from the frozen stage 3.

Identity check: still PROVISIONAL / substitute-photo. The footprint
remains the strong part — top candidate
`52e7acca-19b2-4a75-83cd-de19df3b74b4` v2, 11.2 x 18.8 m rectangle,
polygon-overlap 1.00 against the NRHP polygon at 5677 Greybull
Highway, next candidate 234 m away, anchor unverified — but with no
nomination and one gable-end photo, side/rear elevations, door
position and stage-end orientation are inferred from hall typology.
That evidence base cannot PASS on appearance.

footprintProblem (single allowed value): none (`null`)

Regression check: the stage-5 fixes are real and no regression found —
gable ridge is now built to 7.6 m (the 8.1 m chimney-top figure is no
longer used as ridge, and the unevidenced chimney is removed, so total
height = ridge); eave overhang widened with legible exposed rafter
tails and gable knee braces; the documented gable has a light sign
board with dark border and lettering lines over a single tall
one-over-one double-hung window, not a dark multi-pane band; platform
railing is dark simple metal; grey concrete basement is separated from
the near-white clapboard by the projecting water table. Side/rear and
basement window rhythm remain inferred and are labelled as such.

### Scores (0–5)

- Massing/roof: 3.5
- Openings/bays: 2.5
- Features: 3.5
- Materials/color: 3.5
- Footprint fit: 3.5
- **Mean: 3.30**
- **Verdict: HELD**

### Largest remaining discrepancy

Everything beyond the one documented gable is invented: the tall
side-window rhythm, basement windows, side-door position and
stage-end orientation rest on hall typology, not evidence, which is
why openings/bays stays at 2.5 and the mean below 3.5 despite the
documented facade now reading correctly. Obtaining the nomination
(SHPO / NPS digitization) or side/rear photos is the only fix that
can lift this past the provisional ceiling.

Re-judge touched only this JUDGE.md; sculpt.py and README.md were not
edited.
