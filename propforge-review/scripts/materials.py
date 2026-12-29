"""Original procedural material recipes. All color values are linear RGB."""
import bpy

# Families share node structure. Each preset has a material-specific color, roughness and pattern scale.
FAMILIES = {
    "Walnut": (0.0, (4, 75, 100), .075, [
        ("Honey",.40,.20,.086,.40,35),("Oiled",.26,.107,.041,.31,41),
        ("Burl",.29,.124,.057,.41,22),("Charred",.075,.032,.019,.58,37),
        ("Red",.35,.102,.049,.37,46),("Chocolate",.15,.058,.023,.40,54),
        ("Tiger",.31,.15,.061,.35,28),("Black",.095,.048,.028,.35,44),
        ("Weathered",.24,.151,.096,.65,31),("Amber",.41,.18,.059,.33,42)]),
    "Blued Steel": (.92, (4, 64, 64), .045, [
        ("Midnight",.047,.063,.090,.29,80),("Oil Blue",.069,.100,.139,.23,90),
        ("Satin",.083,.099,.125,.38,72),("Graphite",.072,.079,.089,.46,89),
        ("Storm",.120,.15,.19,.34,83),("Worn",.135,.142,.150,.52,59),
        ("Deep Navy",.027,.043,.075,.30,94),("Warm Blue",.098,.104,.123,.37,68),
        ("Smoke",.071,.088,.104,.47,61),("Polished",.095,.12,.16,.20,106)]),
    "Engraving Metal": (.95, (7, 49, 49), .045, [
        ("Antique Silver",.55,.51,.43,.34,77),("Brushed Silver",.58,.59,.60,.39,111),
        ("Coin Silver",.68,.64,.55,.30,98),("Pewter",.38,.39,.40,.48,74),
        ("Blackened Silver",.19,.205,.22,.49,78),("Copper",.59,.23,.13,.42,68),
        ("Gilded Silver",.63,.51,.29,.31,73),("Old Brass",.49,.29,.085,.37,59),
        ("Bright Brass",.78,.51,.16,.29,82),("Nickel",.61,.62,.60,.27,98)]),
    "Leather": (0.0, (1, 1, 1), .19, [
        ("Oxblood",.25,.048,.034,.49,84),("Saddle",.28,.115,.046,.53,68),
        ("Black Grain",.048,.036,.030,.55,103),("Russet",.34,.12,.052,.48,70),
        ("Walnut Stain",.17,.065,.030,.58,85),("Suede",.27,.18,.105,.86,109),
        ("Cognac",.38,.17,.061,.50,72),("Tan",.42,.26,.13,.62,91),
        ("Burnished",.23,.079,.031,.39,96),("Weathered Brown",.19,.117,.079,.73,76)]),
    "Field Paint": (.06, (1, 1, 1), .11, [
        ("Dune",.53,.36,.19,.62,102),("Olive",.205,.25,.11,.62,92),
        ("Rescue Orange",.71,.20,.045,.48,79),("Slate",.20,.26,.33,.54,93),
        ("Ivory",.69,.62,.46,.53,102),("Sage",.29,.36,.25,.65,103),
        ("Ochre",.59,.37,.10,.58,81),("Deep Teal",.052,.19,.19,.54,100),
        ("Clay",.40,.19,.108,.62,96),("Charcoal",.084,.089,.085,.65,104)]),
}

def make(family, preset):
    metal, stretch, bump, _ = FAMILIES[family]
    name, red, green, blue, roughness, scale = preset
    material = bpy.data.materials.new(f"PF {family} - {name}")
    material.use_fake_user = True
    material.asset_mark()
    material.asset_data.description = f"{family}. Edit the named color, scale and roughness nodes."
    material.diffuse_color = (red, green, blue, 1)
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.location = (540, 80)
    nodes.get("Material Output").location = (850, 80)
    bsdf.inputs["Metallic"].default_value = metal
    rough = nodes.new("ShaderNodeValue")
    rough.label = "Surface Roughness"
    rough.location = (310, 165)
    rough.outputs[0].default_value = roughness
    links.new(rough.outputs[0], bsdf.inputs["Roughness"])

    coord = nodes.new("ShaderNodeTexCoord")
    coord.location = (-870, 40)
    vector = nodes.new("ShaderNodeVectorMath")
    vector.operation = "MULTIPLY"
    vector.label = "Pattern Direction"
    vector.inputs[1].default_value = stretch
    vector.location = (-650, 40)
    links.new(coord.outputs["Object"], vector.inputs[0])
    noise = nodes.new("ShaderNodeTexNoise")
    noise.label = "Pattern Scale"
    noise.location = (-420, 40)
    noise.inputs["Scale"].default_value = scale / max(stretch)
    noise.inputs["Detail"].default_value = 3.2
    links.new(vector.outputs[0], noise.inputs["Vector"])
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.label = "Material Colors"
    ramp.location = (-170, 250)
    contrast = .38 if family == "Walnut" else .17
    for entry, value, pos in zip(ramp.color_ramp.elements, (1-contrast, 1+contrast), (.22,.79)):
        entry.position = pos
        entry.color = tuple(min(1, channel*value) for channel in (red,green,blue))+(1,)
    links.new(noise.outputs["Fac"], ramp.inputs[0])
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    normal = nodes.new("ShaderNodeBump")
    normal.location = (280,-110)
    normal.label = "Micro Surface"
    normal.inputs["Strength"].default_value = bump
    normal.inputs["Distance"].default_value = .009
    links.new(noise.outputs["Fac"], normal.inputs["Height"])
    links.new(normal.outputs[0], bsdf.inputs["Normal"])
    return material

def library():
    return [make(name, preset) for name, values in FAMILIES.items() for preset in values[3]]
