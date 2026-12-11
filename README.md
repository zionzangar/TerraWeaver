<p align="center"><img src="branding/terraweaver.svg" width="140" alt="TerraWeaver logo"></p>

# TerraWeaver

**Shape the land. Connect the world.**

World Building Toolkit for Godot — by Zion Zangar.

Terrain shaping, rivers, roads, vegetation and world-building tools for Terrain3D. Development preview **0.1.0-alpha.2**. Windows x86_64 / Godot 4.7. English and Czech editor catalogs.

## Development

This baseline applies a versioned patch to Terrain3D Scatter commit `06bd45bec5dfc8987074eebcbd1b379c60127f6b` (upstream 0.10.0), with its pinned godot-cpp submodule. Original copyright Leandro Bernal; MIT license retained in build. The internal addon path remains `addons/terrain3d_scatter` for the baseline. Do not install alongside upstream Scatter.

`terraweaver.patch.gz` is the full source changeset. Decompress with Python gzip, then apply from the upstream checkout. Build results are available from Actions after successful compilation. Alpha builds are not yet validated for production use.

## Roadmap

Interactive path drawing, improved junctions and bridges, water bodies, local terrain edits, adaptive mesh and streaming. These are planned rather than implemented features.


## TerraWeaver identities

New script-backed node types: TerraWeaverWorld (world controller), TerraWeaverArea (vegetation/terrain area), TerraWeaverPath (generic path), TerraWeaverRiver, TerraWeaverRoad, TerraWeaverCollider, TerraWeaverRiverSound. Resources: TerraWeaverLayer, TerraWeaverProfile, TerraWeaverPaintLayer, TerraWeaverCollisionShape and TerraWeaverCollisionEntry. The original native types remain internal bases; existing scenes are not automatically renamed. These script identities are the first step toward the hybrid editor architecture.

For native inspector group headings, set Godot's Editor Settings → Interface → Inspector → Default Property Name Style to Localized. TerraWeaver's Czech catalog contains all 40 native group labels. The editor's name-style preference controls whether they are shown. Current alpha does not override global editor preferences.

Alpha.2 refreshes collider configuration warnings independently of whether physics runs in the editor, so later edits to collision layers can clear stale warnings. Runtime validation is pending.
