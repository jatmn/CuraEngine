# CuraEngine issue 544

Slice [wall-with-hole.stl](wall-with-hole.stl) in its original orientation. The horizontal bore is 6 mm across and centered 8 mm above the bed. The wall measures 16 × 6 × 16 mm.

Put [fdmprinter.def.json](https://github.com/Ultimaker/Cura/raw/8169ee22b0a4a6d7b9c740586c6d35ada726cca4/resources/definitions/fdmprinter.def.json) and [fdmextruder.def.json](https://github.com/Ultimaker/Cura/raw/8169ee22b0a4a6d7b9c740586c6d35ada726cca4/resources/definitions/fdmextruder.def.json) alongside the STL. Use each build of CuraEngine on your PATH and open the resulting G-code in Cura Preview with Line Type colors.

```sh
CURA_ENGINE_SEARCH_PATH=. CuraEngine slice -m2 --force-read-parent \
  -j fdmprinter.def.json -j fdmextruder.def.json \
  -s layer_height=0.2 -s layer_height_0=0.2 -s wall_line_count=2 \
  -s top_layers=4 -s bottom_layers=4 -s initial_bottom_layers=4 \
  -s infill_sparse_density=20 -s infill_line_distance=4 \
  -s relative_extrusion=true -s adhesion_type=none \
  -s support_enable=true -s support_structure=normal -s support_type=everywhere \
  -s support_use_towers=true -s support_offset=0.8 \
  -s support_top_distance=0.2 -s support_bottom_distance=0.2 \
  -s support_infill_sparse_thickness=0.2 -s support_brim_enable=false \
  -s support_roof_enable=false -s support_bottom_enable=false \
  -s support_interface_enable=false -s support_tower_maximum_supported_diameter=3 \
  -l wall-with-hole.stl -o wall.gcode
```

| [Before](https://github.com/Ultimaker/CuraEngine/commit/bd3670f00010fd0b40471ff4b7d235ae3292185d) | [After](https://github.com/jatmn/CuraEngine/commit/fc8c9085e94128bf2e6f16a9ff951343f59b664d) |
| --- | --- |
| ![Before, a separate cyan support sticks up below the hole](before.png) | ![After, support remains at the hole](after.png) |

The same camera and Cura 5.14.1 preview settings were used for both screenshots. A second detached column is hidden on the far side. The original G-code has no support extrusion on layers 23 and 24, between the columns and the support starting at layer 25. Layer numbers here start at zero.

For a control, slice [bracket.stl](bracket.stl) with the same command, substituting the file name and setting `support_offset=0`. Its 0.6 mm square hanging tip needs a tower. Compare with `support_use_towers=false` to see the effect of that setting.
