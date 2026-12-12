from pathlib import Path
import re, json, sys
root=Path(sys.argv[1] if len(sys.argv)>1 else ".").resolve()
old=root/"project/addons/terrain3d_scatter"
new=root/"project/addons/terraweaver"
names=dict(zip(
"TerrainScatter TerrainArea TerrainPath TerrainCollider RiverSoundMarker ScatterLayer ScatterProfile ScatterPaintLayer ScatterCollisionShape ScatterCollisionEntry ScatterRule ScatterAvoidRule ScatterAttractRule ScatterTerrainInfluence ScatterGroundPaint ScatterPathRule ScatterEditorPlugin".split(),
"TerraWeaverWorld TerraWeaverArea TerraWeaverPath TerraWeaverCollider TerraWeaverRiverSound TerraWeaverLayer TerraWeaverProfile TerraWeaverPaintLayer TerraWeaverCollisionShape TerraWeaverCollisionEntry TerraWeaverRule TerraWeaverAvoidRule TerraWeaverAttractRule TerraWeaverTerrainInfluence TerraWeaverGroundPaint TerraWeaverPathRule TerraWeaverEditorPlugin".split()))
rx=re.compile(r"\b("+"|".join(names)+r")\b")
def convert(s):
    return rx.sub(lambda m:names[m[0]],s).replace("addons/terrain3d_scatter","addons/terraweaver").replace("libterrain3d_scatter","libterraweaver").replace("terrain3d_scatter.gdextension","terraweaver.gdextension").replace("terrain3d_scatter_init","terraweaver_init").replace("Terrain3D Scatter","TerraWeaver").replace("0.1.0-alpha.2","0.1.0-alpha.3")
for base in ("src","doc_classes","tests","project"):
    for p in (root/base).rglob("*"):
        if p.is_file() and p.suffix in {".cpp",".h",".xml",".py",".gd",".gdextension",".godot",".tscn",".tres",".json",".gdshader",".gdshaderinc",".md",".txt"} and ".godot" not in p.parts:
            s=p.read_text(encoding="utf8"); t=convert(s)
            if s!=t: p.write_text(t,encoding="utf8")
p=root/"SConstruct"; p.write_text(convert(p.read_text(encoding="utf8")),encoding="utf8")
for p in (root/"doc_classes").glob("*.xml"):
    if p.stem in names: p.rename(p.with_name(names[p.stem]+".xml"))
old.rename(new)
for p in new.glob("terrain3d_scatter.gdextension*"):
    p.rename(p.with_name(p.name.replace("terrain3d_scatter","terraweaver")))
for p in (new/"terraweaver").glob("*.gd"):
    if p.stem not in {"TerraWeaverRiver","TerraWeaverRoad"}:
        p.unlink()
        uid=p.with_suffix(".gd.uid")
        if uid.exists(): uid.unlink()
(new/"VERSION").write_text("0.1.0-alpha.3\n",encoding="utf8")
p=root/"src/register_types.cpp"; s=p.read_text(encoding="utf8")
s=s.replace("GDREGISTER_INTERNAL_CLASS(TerraWeaverEditorPlugin);","GDREGISTER_CLASS(TerraWeaverEditorPlugin);")
s=re.sub(r"^.*EditorPlugins::(?:add|remove)_by_type<TerraWeaverEditorPlugin>\(\);\n","",s,flags=re.M)
for cls in ("ScatterVolume","ScatterPath","ScatterCollider"):
    s=s.replace("GDREGISTER_CLASS("+cls+")","GDREGISTER_INTERNAL_CLASS("+cls+")")
p.write_text(s,encoding="utf8")
(new/"plugin.cfg").write_text('[plugin]\nname="TerraWeaver"\ndescription="World Building Toolkit for Godot"\nauthor="Zion Zangar"\nversion="0.1.0-alpha.3"\nscript="plugin.gd"\n',encoding="utf8")
(new/"plugin.gd").write_text("@tool\nextends TerraWeaverEditorPlugin\n",encoding="utf8")
p=root/"src/terrain_scatter.cpp"; s=p.read_text(encoding="utf8")
a="No data directory specified. This node's data files go to "
b=" for now. Select a directory in data_directory (e.g. res://scatter_data/main) then save the scene."
assert a in s and b in s
s=s.replace('String("'+a+'")','scatter_tr("'+a+'")').replace('"'+b+'");','scatter_tr("'+b+'"));')
p.write_text(s,encoding="utf8")
for lang in ("en","cs"):
    p=new/"locale"/(lang+".json"); d=json.loads(p.read_text(encoding="utf8"))
    d[a]=a if lang=="en" else "Není nastaven adresář dat. Soubory tohoto uzlu se zatím ukládají do "
    d[b]=b if lang=="en" else ". Vyberte adresář dat (např. res://scatter_data/main) a poté uložte scénu."
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
print("TerraWeaver alpha.3 identity applied")

