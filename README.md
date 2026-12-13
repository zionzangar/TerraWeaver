<p align="center"><img src="branding/terraweaver.svg" width="140" alt="TerraWeaver logo"></p>

# TerraWeaver
**Shape the land. Connect the world.**

World Building Toolkit for Godot — Zion Zangar. Terrain shaping, rivers, roads, vegetation and world building for Terrain3D. Windows x86_64 / Godot 4.7.

## Installation
Download the compiled Windows ZIP from Releases, not the automatically generated Source code ZIP. Extract into the project root, then enable TerraWeaver under Project > Project Settings > Plugins. Remove the previous addon from test projects first; native class names have changed and old scenes are not automatically migrated.

## Identity
Native classes: TerraWeaverWorld, TerraWeaverArea, TerraWeaverPath, TerraWeaverCollider, TerraWeaverRiverSound, TerraWeaverLayer, TerraWeaverProfile, TerraWeaverPaintLayer, TerraWeaverCollisionShape, TerraWeaverCollisionEntry and related rules. Script presets: TerraWeaverRiver and TerraWeaverRoad. Addon folder: addons/terraweaver.

For Czech group headings choose Editor Settings > Interface > Inspector > Default Property Name Style > Localized. All 40 group labels are covered by the catalog. The addon does not change global Godot preferences.

## Draw roads and rivers

Select a TerraWeaverWorld and choose a drawing mode in the 3D toolbar. In point-by-point mode, click each control point. In terrain mode, click A and B, then click further section ends as needed. Set the number of control points per section before placing its end. The search evaluates terrain heights across a corridor, preferring gentler grades for roads and downhill travel for rivers. Increase the point count for sharp bends or use shorter sections around difficult terrain.

To connect a tributary or side road, select the receiving path first and enable **Join selected path**. Draw toward it and click near its centreline to snap the mouth or junction. The viewport shows the draft before it modifies the scene. **Backspace** removes the last point or section, **Esc** cancels, and **Enter** creates the route as a single undo action. If automatic terrain updates are paused or disabled, use **Scatter all** to apply the confirmed geometry to the terrain.

The fixed-level tributary mesh uses the receiving water surface at the mouth, tapers its width in the overlap, and stays below the receiving surface there. Simulated networks continue to use their separate simulation workflow.

## Road junctions and endpoints

A connected side road keeps its own surface settings. Within the joined road surface, the two roads' shoulder and slope paint are suppressed around the connection. For an approach that ends at a bridge deck, place its endpoint and set its heading to match the deck edge, then enable **Clip start** or **Clip end** in Cross-section. Clipping stops terrain shaping and paint past the endpoint cross-section. Independent protection of the river channel and automatic deck alignment are planned.

Vegetation wind direction can follow Sky3D or Horizon3D via **Follow sky wind**.

## History
- 0.1.0-alpha.1 — upstream 0.10.0 baseline, localization and initial fixes; CI artifact.
- 0.1.0-alpha.2 — script-backed branding, collider warning refresh, locale group catalog.
- 0.1.0-alpha.3 — native branding, standard plugin activation, data-directory warning localization. Build and interactive validation required.
- 0.1.0-alpha.4 — interactive route drawing, terrain-guided sections, snapped junctions, safer edit previews, confluence geometry and water material reload fixes.

- 0.1.0-alpha.5 - Terrain3D asset names, more Czech labels, road junction paint cleanup, path endpoint clipping and optional Horizon3D wind direction.

## Development
Pinned upstream Terrain3D Scatter commit 06bd45bec5dfc8987074eebcbd1b379c60127f6b with godot-cpp submodule. MIT license and original copyright Leandro Bernal retained. Apply terraweaver.patch.gz, run rebrand_alpha3.py, then apply terraweaver-alpha4.patch and the follow-up patches in the order shown in the Windows build workflow. CI builds Debug and Release separately with SCons cache. Do not install alongside upstream Scatter.

## Roadmap
Planned features include combined junction surfaces, bridges, water bodies, local terrain edits, adaptive meshes and streaming.
