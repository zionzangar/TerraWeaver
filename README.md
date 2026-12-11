<p align="center"><img src="branding/terraweaver.svg" width="140" alt="TerraWeaver logo"></p>

# TerraWeaver

**Shape the land. Connect the world.**

World Building Toolkit for Godot — by Zion Zangar.

Terrain shaping, rivers, roads, vegetation and world-building tools for Terrain3D. Development preview **0.1.0-alpha.1**. Windows x86_64 / Godot 4.7. English and Czech editor catalogs.

## Development

This baseline applies a versioned patch to Terrain3D Scatter commit `06bd45bec5dfc8987074eebcbd1b379c60127f6b` (upstream 0.10.0), with its pinned godot-cpp submodule. Original copyright Leandro Bernal; MIT license retained in build. The internal addon path remains `addons/terrain3d_scatter` for the baseline. Do not install alongside upstream Scatter.

`terraweaver.patch.gz` is the full source changeset. Decompress with Python gzip, then apply from the upstream checkout. Build results are available from Actions after successful compilation. Alpha builds are not yet validated for production use.

## Roadmap

Interactive path drawing, improved junctions and bridges, water bodies, local terrain edits, adaptive mesh and streaming. These are planned rather than implemented features.
