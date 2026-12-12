<p align="center"><img src="branding/terraweaver.svg" width="140" alt="TerraWeaver logo"></p>

# TerraWeaver
**Shape the land. Connect the world.**

World Building Toolkit for Godot — Zion Zangar. Terrain shaping, rivers, roads, vegetation and world building for Terrain3D. Windows x86_64 / Godot 4.7.

## Installation (alpha.3)
Download the compiled Windows ZIP from Releases, not the automatically generated Source code ZIP. Extract into the project root, then enable TerraWeaver under Project > Project Settings > Plugins. Remove the previous addon from test projects first; native class names have changed and old scenes are not automatically migrated.

## Identity
Native classes: TerraWeaverWorld, TerraWeaverArea, TerraWeaverPath, TerraWeaverCollider, TerraWeaverRiverSound, TerraWeaverLayer, TerraWeaverProfile, TerraWeaverPaintLayer, TerraWeaverCollisionShape, TerraWeaverCollisionEntry and related rules. Script presets: TerraWeaverRiver and TerraWeaverRoad. Addon folder: addons/terraweaver.

For Czech group headings choose Editor Settings > Interface > Inspector > Default Property Name Style > Localized. All 40 group labels are covered by the catalog. The addon does not change global Godot preferences.

## History
- 0.1.0-alpha.1 — upstream 0.10.0 baseline, localization and initial fixes; CI artifact.
- 0.1.0-alpha.2 — script-backed branding, collider warning refresh, locale group catalog.
- 0.1.0-alpha.3 — native branding, standard plugin activation, data-directory warning localization. Build and interactive validation required.

## Development
Pinned upstream Terrain3D Scatter commit 06bd45bec5dfc8987074eebcbd1b379c60127f6b with godot-cpp submodule. MIT license and original copyright Leandro Bernal retained. Apply terraweaver.patch.gz, then rebrand_alpha3.py from the upstream root. CI builds Debug and Release separately with SCons cache. Do not install alongside upstream Scatter.

## Roadmap
Interactive drawing, improved junctions and bridges, water bodies, local terrain edits, adaptive mesh and streaming are planned rather than implemented.
