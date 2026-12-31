---
nrhp_ref: 78001026
name: Bishop National Bank of Hawaii
state: hawaii
county: Kauai
city: Waimea
address: HI 50
gers_id: 02059ded-9fea-4344-aa65-171f1fc492f3
status: held
held_reason: 'identity assumptive: nearest footprint 24.8m, live alternative 9d033411
  at 26.1m not excluded; geometry passed judge bar'
lon: -159.66679156666666
lat: 21.956335566666667
eave_height_m: 5.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001026
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: 'identity assumptive: nearest footprint 24.8m, live alternative 9d033411
    at 26.1m not excluded; geometry passed judge bar'
  sculptor_agent: 26c44e85-6977-48c7-bb0f-044e807a6006
  judge_agent: 1b555abf-99ab-4fc4-b612-4139cda60133
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.66679156666666
  lat: 21.956335566666667
  method: footprint-ring-vertex-mean
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009ee117a856f563c0806c4892d6f435405fe6e03e57f563c0cfcd48ced3f43540b3d0ce6956f563c045ad7a0acaf435403a083a5a55f563c0fb308c05cff435408dd5e6ff55f563c07a67599cd6f435404599b27856f563c076824765d4f435409ee117a856f563c0806c4892d6f43540
  bbox:
  - -159.6669001
  - 21.9562079
  - -159.666669
  - 21.9563997
publishable: false
---

# 78001026 — Bishop National Bank of Hawaii

## Evidence

Section 7: "single-story concrete structure built in the Neo-Classic
bank style"; "the first floor was constructed three feet off the
ground to protect against flooding. This presented an opportunity for
the architect to create an important entry porch. Stairs lead up to
the main entry, which is flanked on each side by two classic columns
of simple Ionic order supporting an entablature above which a dental
[cornice] with crown mould surrounds the building, topped by a
partially ballustraded parapet. Also, on each side of the entry are
two rectilinear window openings."

Photos PDF p.1 viewed (p.2 is the caption: "Front elevation, facing
West", winter 1975): symmetrical pale concrete facade, central double
door up steps with a window above, two tall multi-pane windows each
side, Ionic columns flanking the entry and pilasters outboard, sign
frieze, dentil cornice, balustraded parapet centre, flat roof behind,
raised plinth. No dimensions are given in the nomination.

## Match decision — AMBIGUOUS, assumptive nearest

Three candidates cluster 24.8–30.6 m from the NRHP point, none named,
none point-in-footprint, and the nomination gives no dimensions, so
identity cannot be verified from size alone. Sculpted candidate is
the nearest, `02059ded` (24.8 m, 278.2 m²), flagged assumptive:
its long SW side is 19.5 m facing WSW — consistent with the
west-facing front elevation and with the facade width estimated from
the photo (five bays, door-height scale ⇒ roughly 18–20 m) — and its
15.8 m depth with a stepped-in NE rear corner reads as a bank block
with a rear service notch. Rejected, with counter-evidence recorded:
`9d033411` (26.1 m, 385.9 m²) is a clean 23.3×16.6 m rectangle whose
regular form also fits a Neo-Classical bank, but its 23.3 m facade is
wide against the photo bay scale and it is farther from the point;
`337e70f9` (30.6 m, 200.2 m², irregular 17.6×14.5 m) is farthest and
its plan is the least bank-like. If a judge/coordinator can verify
identity from imagery, reassignment to `9d033411` is the live
alternative; the sculpt is rooted in `02059ded` meanwhile and the
anchor is marked unverified.

## Stages

1. Massing: L-shaped single-story block (NE notch), raised plinth,
   flat roof slabs, parapet around the full perimeter.
2. Openings/features: central entry + window above, two tall windows
   each side, Ionic columns, entablature, steps, outer pilasters,
   side/rear windows in facade rhythm (inferred).
3. Materials/refinement: dentil cornice band, balustraded parapet
   across the facade, sign frieze (lettering not modelled), column
   capitals, water-table band at the raised floor line.

## Materials / heights

Pale concrete walls (ashlar texture), grey flat roof, dark glass
accent, cream trim. Floor raised 0.91 m is nomination-stated (3 ft);
eave/entablature 5.4 m and parapet total 6.1 m are photo-proportion
inference against the 19.5 m facade.

## Gaps / inference

Match identity assumptive (above); side/rear fenestration inferred;
interior coffered ceiling/skylight not modelled; sign lettering
omitted.

## Judge reviews

# Judge — 78001026 Bishop National Bank of Hawaii

- Sculptor agent: 26c44e85-6977-48c7-bb0f-044e807a6006
- Judge agent: 1b555abf-99ab-4fc4-b612-4139cda60133 (independent, did not sculpt)
- Method + evidence viewed (pages): Independent/blind-ish first pass — read nomination Section 7 description and viewed Photos PDF p.1 (front elevation, caption p.2: facing West, winter 1975) before reading the sculptor README; rendered candidate.gltf with pipeline/render_gltf_png.py plus independent z-buffered 4-azimuth/elevation renders and a plan overlay against candidates.json footprint localPts for chosen 02059ded and alternatives 9d033411/337e70f9 (anchor vertex-mean), then checked README claims against the render.
- Final scores: 3.5/3.5/3/4/4.5 = 3.70
- Largest discrepancy: The partially balustraded parapet that crowns the facade in the photo is rendered as a solid low parapet band — no balusters read in any elevation — and the sign frieze is blank, so the entablature zone is plainer than the nomination/photo; this is a feature shortfall, not a massing failure.
- Regression/detail pass findings: Massing/roof (3.5): single-story L-notched block, flat roof behind parapet, raised plinth and entry steps match Section 7 (floor 3 ft up); entry "porch" is columns plus an entablature strip rather than a projecting porch, and the plinth reads thin. Openings/bays (3.5): front rhythm is correct — central double door with window above, two tall windows each side, outer pilasters — matching the photo's five-bay symmetry; side/rear windows (three on one side, two on the rear, etc.) are invented in facade rhythm with no photo evidence, and tall windows are simplified to four lites vs the photo's multi-pane/louvered units. Features (3): Ionic columns, pilasters, dentil cornice band and steps are present; balustraded parapet and sign lettering do not read (README claims a balustraded parapet across the facade — not visible in the candidate render). Materials/color (4): pale concrete walls, cream trim and dark glass are right; flat roof grey is plausible but large and unbroken. FootprintFit (4.5): plan overlay is excellent — walls sit on the 02059ded footprint (model 24.38×21.83 m vs footprint 23.86×21.20 m), with only steps/cornice outside the ring.
- Identity: assumptive — no candidate is named or point-in-footprint; chosen 02059ded is nearest (24.8 m, 278.2 m²) with a ~19.5 m west-facing facade consistent with the photo bay scale, but alternative 9d033411 (26.1 m, 385.9 m², clean 23.3×16.6 m rectangle) also fits a Neo-Classical bank plan and 337e70f9 (30.6 m) cannot be excluded from the nomination alone (no dimensions given). Geometry pass below does not verify identity; reassignment to 9d033411 remains a live coordinator decision if imagery can verify it.
- Verdict: **PASS**
- Fix round instructions: none required for geometry (pass bar met: mean 3.70, no category below 3, footprintFit 4.5). Optional polish only: make the central balustraded parapet section actually read as balusters and add the sign frieze band; identity verification is a separate coordinator task, not a sculpt fix.
