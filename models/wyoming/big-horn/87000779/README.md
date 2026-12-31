---
nrhp_ref: '87000779'
name: US Post Office--Basin Main
state: wyoming
county: Big Horn
city: Basin
address: 402 W. C St.
gers_id: 26368791-7913-46a8-955d-cf9a18a89a7f
status: finished
lon: -108.03940095
lat: 44.3814407
eave_height_m: 5.7
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000779
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.03940095
  lat: 44.3814407
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000099b5b9d683025bc0695ec42dd530464038fd344987025bc087a5811fd53046409d21664087025bc09b7e3febd0304640fed9eacd83025bc07d3782f9d030464099b5b9d683025bc0695ec42dd5304640
  bbox:
  - -108.0395072
  - 44.3813757
  - -108.0392947
  - 44.3815057
publishable: true
held_reason: null
---

# 87000779 - US Post Office--Basin Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (all 200,
no 429), Section 7 read, photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: one-story buff-brick Neo-classical post office (1919) on raised basement; five-bayed symmetrical front (south) around slightly projecting central salient; single entry framed by reeded flat pilasters supporting wooden entablature + semicircular-arched window; small 4/4 sash windows with roundel insets flanking entry; large 12/12 wing windows, flat arches, inset panels above; plain frieze, dentils, slightly projecting cornice; hipped red tile roof with flat top (built-up tar); cast-concrete detailing/stairs; brick basement to concrete water table; original glass entry portico removed.
- Photos viewed: front south elevation (arched entry, roundels, wing windows, UNITED STATES POST OFFICE / BASIN WYOMING lettering, entry stairs) and side elevation (4 tall windows with panels, rear chimney).

## Match decision

Top candidate `26368791` accepted: Overture name 'US Post Office', point-in-footprint, score 107.9, 16.74 x 14.18 m, Overture height 6.48 m. No footprintProblem beyond salient projection modelled 0.33 m proud of the front edge. Anchor unverified.

## Stages

1. Massing: raised-basement block, central salient, hipped red-tile roof with flat tar top, rear chimney.
2. Openings/features: arched entry + door/transom, pilasters/entablature, 4/4 windows + roundels, 12/12 wing windows + panels, entry stairs, 4 tall side windows/side, basement windows, generic rear openings.
3. Materials/refinement: water table, basement base, frieze/dentils/cornice, lettering ticks. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Buff brick, red glazed tile hip, cast-concrete trim, dark glazing. Water table 1.35 m, eave/cornice 5.7 m, flat roof top 7.3 m.

## Gaps

- Rear elevation openings generic (not photographed in viewed photos).
- Lettering as relief ticks, not text.

## Judge reviews

# Judge — 87000779 US Post Office--Basin Main (stage 3)

Independent judge, not the sculptor. Judged against nomination Section 7
(one-story buff-brick Neo-classical post office on raised basement,
five-bayed symmetrical south front around slightly projecting central
salient, single entry with reeded flat pilasters, wooden entablature and
semicircular-arched window, small 4/4 windows with roundel insets flanking
entry, large 12/12 wing windows with inset panels above, plain frieze,
dentils, projecting cornice, hipped red-tile roof with flat tar top,
cast-concrete detailing/stairs) and photos ph-1/ph-3/ph-5. Triangulation/
panel seams in renders discounted as render artifacts, not geometry.
Pass bar: mean ≥3.5, no category <3, footprint ≥3.

| Category | Score |
|---|---|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 4.0 |
| **Mean** | **3.6** |

Verdict: PASS

Identity flag: none — named Overture footprint, point-in, 16.74×14.18 m;
salient/steps project slightly proud of the front edge as built. Anchor
unverified (routine).

## Largest discrepancy

Roof form: the hipped red-tile roof reads too steep and pyramid-like, and
the flat tar top is a box intersecting the hip slopes rather than a clean
truncated hip. In ph-1/ph-3 the roof is a shallow hip (rise roughly a
quarter of wall height) with a small flat top; the model's 1.6 m rise over
a 4.6 m inset, plus the protruding flat-top box, overstates it. This is
the main silhouette error; the facade below it is substantially right.

Other findings: five-bay composition, central salient, arched entry,
roundels, wing windows with panels, four tall side windows, basement
windows, water table, frieze/dentils/cornice and entry stairs are all
present and correctly placed. Deductions: 12/12 and 4/4 sash are plain
dark panes with no muntin division; entry stairs lack the photographed
cheek walls/rails; lettering is relief ticks; chimney is squat and
wide-capped vs the tall narrow stack in ph-5; rear openings are generic/
unevidenced; red tile is oversaturated and basement brick is not
differentiated from the buff facade brick.

## Fixes

1. Rebuild the roof as a shallow truncated hip: lower rise, inset the
   flat tar top cleanly into the slopes with no intersecting box.
2. Add muntin grids to the 12/12 wing/side windows and 4/4 entry-flanking
   windows; keep openings regular (no irregular complexity).
3. Add stair cheek walls/rails, slim and raise the chimney, and mute the
   roof red toward glazed tile.
4. Differentiate basement brick/concrete from facade buff brick; label or
   remove generic rear openings if no evidence can be found.
