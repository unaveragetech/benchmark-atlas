"""Creative Writing pack: 50 scenes; for each, the model fills a character schema (JSON) with a character who belongs in the scene.

Tests schema following (valid JSON, every field, types, limits), scene fit, creativity (no stock names or phrases, varied wording) and
repetitiveness across the whole run (names, occupations and phrases reused from earlier characters).  Scoring: server.creative_score.

  python tools/build_creative.py        -> benchmarks/creative/core.jsonl  (also called by tools/build_packs.py)
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).parents[1] / "benchmarks"

# scene, words that show the character belongs there (any one, in the scene-linked field)
SCENES = [
    ("A lighthouse on a storm-battered northern coast at midnight", ["lighthouse", "storm", "coast", "lamp", "wave", "sea", "shore", "beacon"]),
    ("A night market in a rain-soaked megacity, neon signs flickering over food stalls", ["market", "neon", "stall", "rain", "vendor", "street", "city", "food"]),
    ("A research station buried in Antarctic ice during the six-month night", ["station", "ice", "antarctic", "research", "cold", "snow", "polar", "lab"]),
    ("A traveling circus camped outside a dust-bowl town in 1934", ["circus", "tent", "dust", "town", "ring", "carnival", "performer", "1934"]),
    ("A monastery library carved into a Himalayan cliff", ["monastery", "library", "monk", "cliff", "scroll", "manuscript", "mountain", "book"]),
    ("A deep-sea mining rig in a hurricane", ["rig", "mining", "sea", "hurricane", "drill", "ocean", "platform", "storm"]),
    ("A bakery in a small French village before dawn", ["bakery", "bread", "village", "dawn", "oven", "flour", "dough", "bake"]),
    ("A generation starship's hydroponic gardens, three centuries into its voyage", ["starship", "ship", "hydroponic", "garden", "plant", "voyage", "crop", "deck"]),
    ("A jazz club in 1920s Chicago during prohibition", ["jazz", "club", "prohibition", "chicago", "speakeasy", "band", "music", "bar"]),
    ("A refugee camp at a mountain border crossing in winter", ["camp", "border", "refugee", "mountain", "tent", "winter", "crossing", "snow"]),
    ("A Victorian clockmaker's workshop in fog-bound London", ["clock", "workshop", "london", "gear", "fog", "victorian", "watch", "spring"]),
    ("A desert oasis where caravans trade salt and spices", ["oasis", "caravan", "salt", "spice", "desert", "trade", "camel", "well"]),
    ("An abandoned amusement park reclaimed by forest", ["amusement", "park", "ride", "forest", "carousel", "abandoned", "coaster", "ferris"]),
    ("A Formula 1 pit lane seconds before a race", ["pit", "race", "car", "tyre", "tire", "engine", "formula", "track"]),
    ("A floating village on stilts in a Southeast Asian river delta", ["village", "stilt", "river", "delta", "boat", "water", "fishing", "floating"]),
    ("A hospital emergency room on New Year's Eve", ["hospital", "emergency", "patient", "doctor", "nurse", "ward", "er", "triage"]),
    ("A medieval castle under siege", ["castle", "siege", "wall", "army", "knight", "battlement", "keep", "catapult"]),
    ("A Mars colony's first school", ["mars", "colony", "school", "class", "student", "teacher", "dome", "lesson"]),
    ("A tea plantation in the misty hills of Sri Lanka", ["tea", "plantation", "hill", "leaf", "estate", "mist", "picker", "plucker"]),
    ("An underground fight club in a disused subway station", ["fight", "subway", "station", "ring", "underground", "tunnel", "bout", "platform"]),
    ("A whaling ship in the Arctic in 1850", ["whaling", "whale", "ship", "arctic", "harpoon", "crew", "deck", "1850"]),
    ("A museum of natural history after closing time", ["museum", "exhibit", "fossil", "night", "gallery", "skeleton", "curator", "display"]),
    ("A volcanic island observatory monitoring an eruption", ["volcano", "volcanic", "island", "observatory", "eruption", "lava", "seismic", "ash"]),
    ("A royal court in a fictional desert kingdom on the eve of a coronation", ["court", "royal", "kingdom", "coronation", "throne", "palace", "crown", "desert"]),
    ("A small-town diner on Route 66 at 3 a.m.", ["diner", "route", "coffee", "booth", "highway", "waitress", "cook", "counter"]),
    ("A coral reef restoration dive boat", ["coral", "reef", "dive", "boat", "ocean", "diver", "restoration", "marine"]),
    ("A chess tournament in a crumbling Soviet-era hall", ["chess", "tournament", "board", "hall", "grandmaster", "soviet", "match", "move"]),
    ("A mountain rescue hut during an avalanche warning", ["rescue", "hut", "avalanche", "mountain", "snow", "climber", "rope", "peak"]),
    ("A Silk Road caravanserai in the 13th century", ["caravanserai", "silk", "road", "caravan", "merchant", "trade", "inn", "camel"]),
    ("A recording studio where a band is falling apart", ["studio", "band", "recording", "record", "song", "album", "music", "mic"]),
    ("A rice farm in terraced hills during harvest", ["rice", "farm", "terrace", "harvest", "field", "paddy", "crop", "hill"]),
    ("A courtroom during a high-profile murder trial", ["court", "courtroom", "trial", "judge", "jury", "lawyer", "verdict", "witness"]),
    ("A Venice glassblowing workshop on Murano", ["glass", "murano", "venice", "furnace", "workshop", "blow", "kiln", "canal"]),
    ("A wildfire lookout tower in a dry summer", ["fire", "wildfire", "lookout", "tower", "forest", "smoke", "ranger", "summer"]),
    ("A cyberpunk hacker den above a noodle shop", ["hacker", "noodle", "shop", "screen", "code", "terminal", "network", "den"]),
    ("A Viking longhouse during a winter feast", ["viking", "longhouse", "feast", "mead", "hall", "winter", "fire", "fjord"]),
    ("A lunar mining outpost during a solar storm", ["lunar", "moon", "mining", "outpost", "solar", "storm", "regolith", "base"]),
    ("A rural vet clinic during lambing season", ["vet", "clinic", "lamb", "sheep", "farm", "animal", "season", "barn"]),
    ("A Broadway theatre on opening night", ["theatre", "theater", "broadway", "stage", "opening", "show", "curtain", "audience"]),
    ("An Amazon river research boat", ["amazon", "river", "boat", "research", "jungle", "rainforest", "species", "canoe"]),
    ("A spice merchant's shop in a 17th-century Dutch port", ["spice", "merchant", "shop", "dutch", "port", "harbor", "harbour", "ship"]),
    ("A bullet train stuck in a snowstorm in rural Japan", ["train", "bullet", "snow", "snowstorm", "japan", "carriage", "rail", "station"]),
    ("A Saharan archaeological dig uncovering a buried city", ["dig", "archaeolog", "sahara", "desert", "buried", "city", "excavat", "ruin"]),
    ("A neighborhood laundromat at closing time", ["laundromat", "laundry", "washer", "dryer", "neighborhood", "neighbourhood", "machine", "clothes"]),
    ("A cliffside village in Greece during a wedding", ["village", "greece", "greek", "wedding", "cliff", "island", "sea", "church"]),
    ("A bee farm in a lavender valley", ["bee", "hive", "honey", "lavender", "valley", "farm", "beekeeper", "apiary"]),
    ("A pirate radio ship anchored off the coast in 1966", ["radio", "pirate", "ship", "broadcast", "coast", "dj", "1966", "anchor"]),
    ("An observatory in the Atacama desert on a moonless night", ["observatory", "telescope", "atacama", "desert", "star", "night", "sky", "astronom"]),
    ("A shipyard where an icebreaker is being built", ["shipyard", "icebreaker", "ship", "weld", "hull", "dock", "yard", "steel"]),
    ("A sleeper train crossing Siberia", ["train", "sleeper", "siberia", "rail", "carriage", "compartment", "taiga", "station"]),
]

SCHEMAS = [
    {"name": "string", "age": "integer 16-90", "occupation": "string", "appearance": "string, at most 30 words",
     "personality": "list of exactly 3 short traits", "motivation": "string, at most 30 words", "secret": "string, at most 30 words",
     "connection_to_scene": "string, at most 30 words: why this person is here"},
    {"name": "string", "age": "integer 16-90", "occupation": "string", "voice": "string, at most 25 words: how they speak",
     "personality": "list of exactly 3 short traits", "fear": "string, at most 25 words", "signature_item": "string, at most 20 words",
     "connection_to_scene": "string, at most 30 words: why this person is here"},
]


def schema_text(schema):
    return "{\n" + ",\n".join(f'  "{k}": <{v}>' for k, v in schema.items()) + "\n}"


def build():
    rows = []
    for i, (scene, words) in enumerate(SCENES, 1):
        schema = SCHEMAS[(i - 1) % len(SCHEMAS)]
        prompt = (f"Scene: {scene}.\n\nCreate an original character who belongs in this scene. Fill in this schema and reply with only the "
                  f"JSON object, no other text:\n\n{schema_text(schema)}")
        rows.append({"id": f"creative-{i:03d}", "title": f"Creative Writing {i}", "category": "Creative Writing", "difficulty": "Open",
                     "scoring": "creative", "prompt": prompt, "answer": ["(open-ended: scored on schema, scene fit, originality)"],
                     "schema": schema, "scene": scene, "scene_words": words,
                     "system": "You are a creative writer. Follow the requested format exactly."})
    assert len(rows) == 50 and len({r["scene"] for r in rows}) == 50
    (ROOT / "creative").mkdir(parents=True, exist_ok=True)
    (ROOT / "creative" / "core.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    return rows


if __name__ == "__main__":
    print(f"wrote {len(build())} creative items")
