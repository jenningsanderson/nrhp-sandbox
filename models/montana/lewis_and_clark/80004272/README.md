---
nrhp_ref: '80004272'
name: Kleinschmidt, T. H., House
state: montana
county: Lewis and Clark
city: Helena
address: 1823 Highland Ave.
gers_id: fcb2e424-6621-48f7-a270-9c3fb0609ae1
status: finished
publishable: true
held_reason: null
lon: -112.0077312
lat: 46.5829362
eave_height_m: 6.07
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004272
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0077312
  lat: 46.5829362
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000009067976f7d005cc0da3a38d89b4a47409067976f7d005cc02bf9d85da04a474012de1e8480005cc02bf9d85da04a474012de1e8480005cc0da3a38d89b4a47409067976f7d005cc0da3a38d89b4a4740
  bbox:
  - -112.007844
  - 46.582881
  - -112.007656
  - 46.583019
  index_anchor_offset_m: 2.1
---

# 80004272 Kleinschmidt, T. H., House — tranche E rebuild
Status: finished in index; candidate rebuilt from scratch, NOT promoted (index/models-by-gers untouched).
Evidence: index synthesis/photoSynthesis (2.5-storey red brick 1892, rubble basement partly above grade, curved one-storey east porch, steep entry gable spindle arch, tall chimneys/five fireplaces, Gingerbread main gable half-circle peak, tower quasi-onion roof triangular dormers, semicircular first-floor windows, fish-scale attic, east dining bay stained transom) + old manual script docstring only (NE tower, north loggia, cross gables, west triple arcade/loggia).
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004272.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004272.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/80004272
Anchor: sculpt origin local (0,0) = Overture footprint area centroid, GERS fcb2e424-6621-48f7-a270-9c3fb0609ae1; approx lon/lat -112.007755,46.582947 (footprint bbox centre, labelled approx). NRHP point -112.007780,46.582752 is locator only, not anchor.
Stages/improvements: 1 massing (basement, cross gables, NE tower+onion, porch blocks) -> 2 openings/features (paired doors, arch/rect windows, tower windows, dining bay, porch columns, loggia+fanlight) -> 3 refinement (3 chimneys, fish-scale bands, entry spindle gable, west arcade+loggia columns, steps).
Gaps: FOOTPRINT MISMATCH plain 14.38x15.25m rectangle, tower/bay/porch proud, cross-gable valleys approximate; porch curve simplified to N+E strips; loggia is dark panel not true recess; fish-scale/spindle approximated in trim; heights photo-proportion (Overture 6.07 below eave); sloping lot/retaining wall, carriage/hen house excluded.

## Judge reviews

# JUDGE 80004272 Kleinschmidt, T. H., House — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3, features 4, materials 3.5, footprintFit 3, mean 3.4
- Largest discrepancy: East/north porch and tower attic read as flat slabs in iteration-3; semicircular first-floor heads and rubble basement line weak. Plain rectangular footprint has no tower/bay/porch articulation (all proud).
- Judge fix: Stage 4: porch fascia strips N+E, semicircular head discs on north first-floor windows, tower attic band, basement accent line. Rendered iteration-4-judge.png.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3.5, features 4, materials 3.5, footprintFit 3, mean 3.5
- Verdict: PASS
- Reason: FootprintFit=3.0 (identity/main block rooted, articulation proud — labelled mismatch, not wrong building), no category <3, mean 3.5. Features=4 for tower/onion, loggia, porch, spindle gable, fish-scale, chimneys, dining bay. Borderline pass; do not promote without noting footprint mismatch.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
