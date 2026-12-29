# JUDGE 84002489 Methodist-Episcopal Church of Marysville — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 4, openingsBays 3.5, features 4, materials 3.5, footprintFit 2.5, mean 3.5
- Largest discrepancy: Church form/belfry strong, but footprint identity is assumptive reassignment ~105 m from NRHP point (queue cabin rejected, Grand/3rd candidate inferred); vestibule/belfry proud of rectangle. Side 6/6 rhythm weak in render.
- Judge fix: Stage 4: rotated-frame corner boards, side window head strips, side belfry louver slats. Rendered iteration-4-judge.png.
- Final scores (stage 4 where applied): massingRoof 4, openingsBays 4, features 4, materials 3.5, footprintFit 2.5, mean 3.6
- Verdict: HELD
- Reason: Mean 3.6 but FootprintFit=2.5 <3, so fails pass rule. Judge set HELD=True in sculpt.py and regenerated candidate (held=true in extras) so it cannot be promoted by mistake. Held pending field/satellite confirmation of footprint identity; form itself publishable-quality.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
