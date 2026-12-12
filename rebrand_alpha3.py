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
    return rx.sub(lambda m:names[m[0]],s).replace("addons/terrain3d_scatter","addons/terraweaver").replace("libterrain3d_scatter","libterraweaver").replace("terrain3d_scatter.gdextension","terraweaver.gdextension").replace("terrain3d_scatter_init","terraweaver_init").replace("Terrain3D Scatter","TerraWeaver").replace("0.1.0-alpha.2","0.1.0-alpha.4")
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
(new/"VERSION").write_text("0.1.0-alpha.4\n",encoding="utf8")
p=root/"src/register_types.cpp"; s=p.read_text(encoding="utf8")
s=s.replace("GDREGISTER_INTERNAL_CLASS(TerraWeaverEditorPlugin);","GDREGISTER_CLASS(TerraWeaverEditorPlugin);")
s=re.sub(r"^.*EditorPlugins::(?:add|remove)_by_type<TerraWeaverEditorPlugin>\(\);\n","",s,flags=re.M)
for cls in ("ScatterVolume","ScatterPath","ScatterCollider"):
    s=s.replace("GDREGISTER_CLASS("+cls+")","GDREGISTER_INTERNAL_CLASS("+cls+")")
p.write_text(s,encoding="utf8")
(new/"plugin.cfg").write_text('[plugin]\nname="TerraWeaver"\ndescription="World Building Toolkit for Godot"\nauthor="Zion Zangar"\nversion="0.1.0-alpha.4"\nscript="plugin.gd"\n',encoding="utf8")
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
print("TerraWeaver alpha.4 identity applied")


route_messages = {'en': {'River': 'River', 'Draw route': 'Draw route', 'Road: point by point': 'Road: point by point', 'River: point by point': 'River: point by point', 'Road: terrain route A to B': 'Road: terrain route A to B', 'River: terrain route A to B': 'River: terrain route A to B', 'Select a TerraWeaver world or path. Draft in the 3D view, Enter to create, Backspace to remove the last section, Esc to cancel.': 'Select a TerraWeaver world or path. Draft in the 3D view, Enter to create, Backspace to remove the last section, Esc to cancel.', 'Join selected path': 'Join selected path', 'Select the receiving river or road before drawing. End the draft near its centreline to snap the connection.': 'Select the receiving river or road before drawing. End the draft near its centreline to snap the connection.', 'Points per section': 'Points per section', 'Control points per A to B section, including both ends. Use more points to preserve bends.': 'Control points per A to B section, including both ends. Use more points to preserve bends.', 'Create route': 'Create route', 'Join a river to a river, or a road to a road.': 'Join a river to a river, or a road to a road.', 'No route in this terrain corridor. Try a closer endpoint or more points.': 'No route in this terrain corridor. Try a closer endpoint or more points.', 'Tributary': 'Tributary', 'Side road': 'Side road', 'Road': 'Road', 'Create TerraWeaver route': 'Create TerraWeaver route', 'Connection snapped. Enter to create or Backspace to revise.': 'Connection snapped. Enter to create or Backspace to revise.', 'Click the start on Terrain3D. Esc cancels.': 'Click the start on Terrain3D. Esc cancels.', 'Click the next section end. Enter creates the route, Backspace removes the last section.': 'Click the next section end. Enter creates the route, Backspace removes the last section.', 'Click another point. Enter creates the route, Backspace removes the last point.': 'Click another point. Enter creates the route, Backspace removes the last point.'}, 'cs': {'River': '\u0158eka', 'Draw route': 'Kreslit trasu', 'Road: point by point': 'Cesta bod po bodu', 'River: point by point': '\u0158eka bod po bodu', 'Road: terrain route A to B': 'Cesta A\u2013B podle ter\xe9nu', 'River: terrain route A to B': '\u0158eka A\u2013B podle ter\xe9nu', 'Select a TerraWeaver world or path. Draft in the 3D view, Enter to create, Backspace to remove the last section, Esc to cancel.': 'Vyberte TerraWeaverWorld nebo trasu. Kreslete ve 3D pohledu. Enter vytvo\u0159\xed trasu, Backspace odebere posledn\xed \xfasek a Esc kreslen\xed zru\u0161\xed.', 'Join selected path': 'Napojit na vybranou trasu', 'Select the receiving river or road before drawing. End the draft near its centreline to snap the connection.': 'P\u0159ed kreslen\xedm vyberte c\xedlovou \u0159eku nebo cestu. Posledn\xed bod um\xedst\u011bte bl\xedzko jej\xed osy, aby se p\u0159ichytil.', 'Points per section': 'Bod\u016f na \xfasek', 'Control points per A to B section, including both ends. Use more points to preserve bends.': 'Po\u010det bod\u016f ka\u017ed\xe9ho \xfaseku A\u2013B v\u010detn\u011b konc\u016f. V\xedce bod\u016f l\xe9pe zachov\xe1 zat\xe1\u010dky.', 'Create route': 'Vytvo\u0159it trasu', 'Join a river to a river, or a road to a road.': '\u0158eku lze napojit na \u0159eku a cestu na cestu.', 'No route in this terrain corridor. Try a closer endpoint or more points.': 'V tomto p\xe1su ter\xe9nu se nepoda\u0159ilo naj\xedt trasu. Zkuste bli\u017e\u0161\xed konec nebo v\xedce bod\u016f.', 'Tributary': 'P\u0159\xedtok', 'Side road': 'Odbo\u010dka', 'Road': 'Cesta', 'Create TerraWeaver route': 'Vytvo\u0159it trasu TerraWeaver', 'Connection snapped. Enter to create or Backspace to revise.': 'Napojen\xed p\u0159ichyceno. Enter vytvo\u0159\xed trasu, Backspace vr\xe1t\xed posledn\xed \xfapravu.', 'Click the start on Terrain3D. Esc cancels.': 'Klikn\u011bte na za\u010d\xe1tek v Terrain3D. Esc kreslen\xed zru\u0161\xed.', 'Click the next section end. Enter creates the route, Backspace removes the last section.': 'Klikn\u011bte na konec dal\u0161\xedho \xfaseku. Enter vytvo\u0159\xed trasu, Backspace odebere posledn\xed \xfasek.', 'Click another point. Enter creates the route, Backspace removes the last point.': 'Klikn\u011bte na dal\u0161\xed bod. Enter vytvo\u0159\xed trasu, Backspace odebere posledn\xed bod.'}}
for lang, messages in route_messages.items():
    p = new / 'locale' / (lang + '.json')
    catalog = json.loads(p.read_text(encoding='utf8'))
    catalog.update(messages)
    p.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
