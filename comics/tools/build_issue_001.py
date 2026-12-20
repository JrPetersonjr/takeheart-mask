"""Builds comics/issue-001/issue.json and SCRIPT.md for TAKEHEART Comics #001.
Every caption is Johnny's own text from the origin story, in order. Nothing here invents lore."""
import json, sys, pathlib
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)

TH = "TAKEHEART"
def P(shot, desc, cap=None, chars=None, sfx=None, dialogue=None, note=None):
    d = {"shot": shot, "description": desc}
    if chars: d["characters"] = chars
    if cap: d["caption"] = cap if isinstance(cap, list) else [cap]
    if dialogue: d["dialogue"] = dialogue
    if sfx: d["sfx"] = sfx
    if note: d["note"] = note
    return d
def C(name, pose, model=None, **k):
    d = {"name": name, "pose": pose}
    if model: d["model"] = model
    d.update(k); return d

HERO = dict(model="hero.glb")
masked = lambda pose, **k: C(TH, pose, **HERO, look="masked", **k)
young = lambda pose, **k: C("TAKEHEART (before the mask)", pose, look="hoodie, face kept in shadow", **k)

pages = []
def page(chapter, layout, *panels, title=None, note=None):
    p = {"page": len(pages) + 1, "chapter": chapter, "layout": layout, "panels": []}
    if title: p["chapter_title"] = title
    if note: p["note"] = note
    for i, x in enumerate(panels, 1):
        x = {"id": f"p{p['page']:02d}-{i}", **x}; p["panels"].append(x)
    pages.append(p)

cover = {
  "page": 0, "layout": "cover",
  "art": {"background": "cover-back.jpg", "foreground": "cover-front.webp", "hero": "hero.glb",
          "note": "Use the existing Issue 1 cover from the repo's 3D cover page: city at night, low camera, TAKEHEART looking down at the reader."},
  "text": {"masthead": "TAKEHEART COMICS • ISSUE #001", "title": "DETENTION OF THE MIND", "subtitle": "The Last Honest MC",
           "kicker": "ORIGIN STORY • THE TAKEHEART UNIVERSE"},
}

# ---- Prologue
page("Prologue", "splash",
  P("wide, low angle", "A ruined city skyline under a dying moon. One radio tower still stands, broadcasting rings of sound outward across the sky like ripples. No people visible.",
    ["The world didn't end with a nuclear explosion.", "It ended with a frequency."], sfx=["hmmmmmmmmm"]))
page("Prologue", "tiers-4",
  P("medium", "Crowds in a street, earbuds and phones glowing, eyes glazed. The frequency rings pass through their heads.",
    "A virus spread across the airwaves, infecting the minds of millions and slowly destroying the art of hip-hop."),
  P("close", "A lyric sheet: the words dissolving into scribbles and static as we watch.",
    ["Lyrics became meaningless. Originality became extinct.", "Substance was replaced with noise."]),
  P("wide", "A record label tower rebuilt as a factory. Conveyor belts carry identical artists in plastic packaging, barcodes on their necks.",
    "Record labels became factories, artists became products,"),
  P("medium", "A giant microphone bolted shut with a padlock, wired into a speaker that points down at a crowd.",
    "and the culture that once gave a voice to the voiceless became a machine designed to silence anyone who refused to follow orders."))
page("Prologue", "tiers-3",
  P("wide", "The broadcast tower close up. The words THE MUMBLE VIRUS form out of the sound waves themselves, as a title.",
    "They called it THE MUMBLE VIRUS."),
  P("medium", "Flashback tint (warmer colour). A small underground club before the collapse. A lone figure on stage, back to us, mic in hand.",
    "But before the collapse, there was a different kind of MC.", chars=[young("mic_low_back_to_camera")]),
  P("close", "The figure half turned, face hidden in the hood's shadow. Only the mic and his hand catch the light.",
    "His name was TAKEHEART.", chars=[young("hood_turn_three_quarter")]))

# ---- Chapter 1
page("Chapter 1", "tiers-3", 
  P("wide", "Chapter title over a cramped bedroom: crates of records, notebooks, a cheap mic taped to a lamp.",
    ["TAKEHEART didn't come from privilege.", "He came from struggle, disappointment, rejection, and years of sharpening his craft in the shadows."],
    chars=[young("sit_writing_notebook")]),
  P("montage, 3 inset images", "Records stacked like textbooks; a battle on an old TV like a classroom; him mouthing along to a verse.",
    ["He grew up studying the greats. Their records were his textbooks.", "Their battles were his classrooms."], chars=[young("lean_toward_screen")]),
  P("close", "His hand gripping a microphone like a weapon, a light cutting across it.",
    "Their words taught him that a microphone could be more powerful than a weapon and that a well-placed verse could shake an entire generation."),
  title="THE BETRAYAL")
page("Chapter 1", "wide-plus-2",
  P("wide", "Posters of legends on his wall, painted larger than life. He stands small in front of them.",
    ["He idolized the legends.", "He wanted to stand beside them, learn from them, and eventually earn his place among them."],
    chars=[young("stand_looking_up")], note="Legends shown as silhouettes or paintings. No real artists' likenesses."),
  P("medium", "A staircase up to a gold throne at the top of an industry tower. He climbs toward it.",
    "But the closer he got to the throne,", chars=[young("climb_stairs")]),
  P("medium", "Same throne, seen up close: rotten, cracked, wired with cables, executives crowding round it.",
    "the uglier the kingdom became."))
page("Chapter 1", "grid-2x2-plus-wide",
  P("medium", "A legend he admired holding up his notebook page as their own, under spotlights.",
    ["The very people he admired deceived him.", "Some stole his ideas."]),
  P("medium", "A handshake in the foreground; behind his back, the other hand signs a contract with someone else.",
    "Others smiled in his face while working behind his back.", chars=[young("handshake")]),
  P("medium", "Gatekeepers in suits holding a heavy door shut while he knocks.",
    "Industry gatekeepers refused to open doors, fearing that an independent voice with genuine ability might expose how artificial their entire system had become.",
    chars=[young("knock_on_door")]),
  P("close", "An executive's desk. A stamp marked REJECTED over his demo.",
    ["He was told he wasn't marketable.", "Too lyrical. Too different. Too difficult to control."]),
  P("wide", "A line of identical, smiling, packaged artists. He stands apart at the end of the line, the only one not in a box.",
    ["They didn't want another great MC.", "They wanted another obedient product."], chars=[young("stand_apart_arms_down")]))

# ---- Chapter 2
page("Chapter 2", "tiers-3",
  P("medium", "He crumples a rejection letter and feeds it into a magazine clip like a bullet.",
    "Instead of surrendering, TAKEHEART turned every rejection into ammunition.", chars=[young("load_clip")]),
  P("wide", "An underground battle circle in a basement or parking garage. A crowd in a ring. He steps in facing a line of opponents.",
    "He entered the underground battlegrounds, challenging respected lyricists, established veterans, and legendary wordsmiths who believed his ambition exceeded his ability.",
    chars=[young("step_into_circle")]),
  P("medium", "Mid battle: him and an opponent face to face, mics up, the crowd roaring.",
    ["Every battle was a test of survival.", "Every opponent represented another wall standing between him and greatness."],
    chars=[young("battle_point_at_opponent"), C("Opponent", "battle_lean_in")],
    dialogue=[{"speaker": TH, "text": "[Johnny's battle bars go here]"}]),
  title="THE BATTLEGROUND")
page("Chapter 2", "wide-plus-3",
  P("wide", "A record deal and a stack of cash on a table offered to him. He walks past it toward the circle.",
    ["He wasn't fighting for a record deal. He wasn't fighting for fame or validation.", "He was fighting to prove that authenticity still had a pulse."],
    chars=[young("walk_past")]),
  P("small", "An opponent laughing at him.", "Some opponents underestimated him.", chars=[C("Opponent", "laugh")]),
  P("small", "Another opponent backing away, sweating.", "Others feared what he represented.", chars=[C("Opponent", "back_away")]),
  P("medium", "Him alone after a battle, writing in his notebook under a bare bulb, knuckles taped.",
    ["But every encounter sharpened his instincts, strengthened his pen, and hardened his heart.", "He learned something along the way:",
     "Legends aren't born from the people who acknowledge you. They're built by surviving the people who try to bury you."],
    chars=[young("sit_writing_notebook")]))

# ---- Chapter 3
page("Chapter 3", "splash-plus-2",
  P("splash", "The collapse: the label towers glowing, frequency rings blanketing the city, crowds standing still, staring up.",
    ["Then came the collapse.", "The Mumble Virus consumed the music industry. Genuine lyricism disappeared from mainstream culture."]),
  P("medium", "Masked enforcers dragging an underground MC away, his notebook falling in the gutter.",
    "The remaining underground artists were hunted, silenced, or corrupted by the new system."),
  P("wide", "Wasteland streets. Propaganda speakers on every pole. A label building now marked like a broadcast fortress.",
    ["Civilization crumbled beneath a generation that had forgotten how to think for itself.",
     "The cities became wastelands. Radio towers broadcasted hypnotic frequencies. Record labels transformed into propaganda facilities, programming the minds of the surviving population."]),
  title="THE APOCALYPSE")
page("Chapter 3", "tiers-4",
  P("wide", "His old bedroom, empty. Records gone, a single mic cable on the floor.", "TAKEHEART disappeared."),
  P("medium, split", "Left: a wanted poster with DECEASED stamped on it. Right: a propaganda billboard with a figure in a hood, captioned as a convert.",
    ["Some believed he had been killed.", "Others claimed he had surrendered and joined the new order."]),
  P("close", "Black panel with small type.", "Neither was true."),
  P("wide", "A hidden bunker in an abandoned transmission station: walls of notebooks, oscilloscopes tracing the frequency, records preserved in sealed cases. He works by lamp light, back to us.",
    ["He had entered isolation, preserving his knowledge, studying the evolution of the virus, and preparing for the moment when hip-hop would need him most.",
     "He wasn't just protecting music.", "He was protecting the art of thinking."], chars=[young("study_at_desk_back_to_camera")]))

# ---- Chapter 4
page("Chapter 4", "wide-plus-3-small",
  P("wide", "Years later. The ruins of a forgotten city. A green signal light blinks from a buried station.",
    "Years later, deep inside the ruins of a forgotten city, a signal emerged from an abandoned underground transmission station."),
  P("small, extreme close", "An oscilloscope line jumping in a heartbeat shape.", "A heartbeat.", sfx=["ba-dum"]),
  P("small, extreme close", "A gloved hand closing around a microphone.", "A microphone."),
  P("small, extreme close", "A speaker cone shaking dust off as sound pushes out.", "A voice."),
  title="THE LAST OF A DYING BREED")
page("Chapter 4", "splash",
  P("splash, low angle", "THE REVEAL. TAKEHEART rises out of the station hatch under a huge dying moon. Midnight-blue battle armor disguised as streetwear, hood up. The mask: broken black heart, the letter T. Match the 3D cover: looking down at the reader.",
    ["TAKEHEART had returned.",
     "Dressed in midnight-blue battle armor disguised as streetwear, wearing a mask marked by a broken black heart, he emerged beneath the glow of a dying moon."],
    chars=[masked("hero_stand_look_down", camera="low, like the cover")]))
page("Chapter 4", "tiers-2",
  P("close, triptych across the tier", "Three insets on the mask: the broken heart, the mask's edge, the letter T.",
    "The broken heart represented every betrayal he had endured. The mask represented the emotions he could no longer afford to show. The letter T represented the name they tried to erase.",
    chars=[masked("head_detail")]),
  P("wide", "He turns his back on a ruined label building, its sign hanging.",
    ["He wasn't interested in rebuilding the industry.", "He intended to destroy the system that destroyed the culture."],
    chars=[masked("walk_away_from_building")]))
page("Chapter 4", "grid-5-plus-wide",
  P("small", "Mission panel 1: him squaring up to a legend's silhouette in a battle circle.", ["His mission was simple:", "Challenge the remaining rap legends and expose the difference between reputation and ability."], chars=[masked("battle_ready")]),
  P("small", "Mission panel 2: him pulling a lyricist out of a holding cell.", "Rescue the surviving lyricists who refuse to surrender their craft.", chars=[masked("reach_out_hand")]),
  P("small", "Mission panel 3: a propaganda tower sparking and toppling, his silhouette in front.", "Destroy the propaganda towers broadcasting the Mumble Virus.", chars=[masked("stand_silhouette")]),
  P("small", "Mission panel 4: an underground circle lit back up, crowd returning.", "Reignite the underground battle scene.", chars=[masked("mic_raised")]),
  P("small", "Mission panel 5: notebooks and records passed hand to hand in a crowd.", "Restore substance, originality, and intelligence to hip-hop."),
  P("wide", "He stands on a rooftop facing the city's towers in the distance.",
    ["But there was one thing he understood better than anyone:", "The greatest battle wasn't against another MC.", "It was against a world that had forgotten how to listen."],
    chars=[masked("rooftop_stand")]),
  note="Mission list kept as Johnny wrote it, one panel per item.")

# ---- Chapter 5
page("Chapter 5", "tiers-3",
  P("medium", "His fists, his mask and his mic laid on a table, all set aside.",
    "TAKEHEART's greatest weapon was never his fists, his mask, or even his microphone."),
  P("close", "A brain made of interlocking lyrics and gears, glowing inside a silhouette of his head.", "It was his mind."),
  P("wide", "Industry executives in a boardroom looking at a screen showing him, a shadow falling over them.",
    ["The same industry that rejected him had unknowingly created the very monster that would challenge its existence.",
     "He had been deceived by idols, rejected by gatekeepers, betrayed by collaborators, and tested by legends.",
     "But every disappointment became another brick in the foundation of his legacy."]),
  title="DETENTION OF THE MIND")
page("Chapter 5", "tiers-3",
  P("medium", "He walks through the open doors the gatekeepers once held shut. The doors are torn off.",
    ["He no longer needed permission to be great.",
     "He no longer needed the approval of the people who couldn't recognize greatness when it stood in front of them."],
    chars=[masked("walk_through_doorway")]),
  P("wide", "He climbs the broadcast tower from Page 1 as the frequency rings pulse.",
    ["He had survived the end of hip-hop.", "Now he was coming to reclaim it."], chars=[masked("climb")]),
  P("medium", "The boardroom again, executives staring at blank screens.",
    ["They wanted a generation without substance.", "They created a world without conscience.", "But they forgot one thing..."]))
page("Closing", "splash",
  P("splash", "Title page. TAKEHEART at the top of the tower, mic raised, moon behind, the city below. The title type sits under him.",
    None, chars=[masked("mic_raised_top_of_tower")],
    note='Title type: "TAKEHEART" / "THE LAST HONEST MC" / "DETENTION OF THE MIND". Quote at the foot: "You can silence a voice. You can bury a legend. But you can\'t kill a message that refuses to die." Footer: "TAKEHEART COMICS • ISSUE #001".'))

issue = {
  "format": "takeheart-comic/1",
  "title": "DETENTION OF THE MIND", "subtitle": "The Last Honest MC", "series": "TAKEHEART COMICS", "issue": 1,
  "source": "Origin story written by Johnny (TAKEHEART universe). Captions are his text, in order.",
  "page_size": {"width": 1024, "height": 1536, "note": "Same 2:3 size as the existing cover."},
  "characters": {
    "TAKEHEART": {"model": "hero.glb", "look": "Midnight-blue battle armor disguised as streetwear, hood. Mask marked by a broken black heart and the letter T."},
    "TAKEHEART (before the mask)": {"model": None, "look": "Same build in a plain hoodie. Face always kept in shadow, since his face isn't designed yet."},
    "Opponent": {"model": None, "look": "Generic battle rappers. Silhouettes or invented faces, never real artists."},
  },
  "pose_note": "Pose names are plain-English placeholders. Map them to the comic creator's own preset names once the local crew reports them (task COMIC01).",
  "cover": cover, "pages": pages,
}
(out / "issue.json").write_text(json.dumps(issue, indent=2, ensure_ascii=False) + "\n")

# ---- readable script
L = ["# TAKEHEART COMICS • ISSUE #001", "## DETENTION OF THE MIND: The Last Honest MC", "",
     "*Origin story by Johnny. Every caption below is his own text, kept as written and in order. Panel descriptions are art directions for the creator.*", "",
     "Speech and battle bars are left as placeholders for Johnny to write.", "", "---", "", "## Cover", ""]
for k, v in cover["text"].items(): L.append(f"- **{k.title()}:** {v}")
L += [f"- **Art:** {cover['art']['note']}", ""]
for p in pages:
    head = f"## Page {p['page']}: {p['chapter']}" + (f", {p['chapter_title']}" if p.get("chapter_title") else "")
    L += ["---", "", head, "", f"*Layout: {p['layout']}*", ""]
    if p.get("note"): L += [f"*{p['note']}*", ""]
    for i, x in enumerate(p["panels"], 1):
        L.append(f"**Panel {i}** ({x['shot']}). {x['description']}")
        for c in x.get("characters", []): L.append(f"- *{c['name']}*, pose: {c['pose']}")
        for c in x.get("caption", []): L.append(f"- CAPTION: {c}")
        for d in x.get("dialogue", []): L.append(f"- {d['speaker'].upper()}: {d['text']}")
        for s in x.get("sfx", []): L.append(f"- SFX: {s}")
        if x.get("note"): L.append(f"- NOTE: {x['note']}")
        L.append("")
L += ["---", "", "## Creator notes (not printed in this issue)", "",
      "From Johnny's notes, kept for later issues:", "",
      "- The album *Detention of the Mind* works as the first installment; each song can be a chapter, battle, betrayal or psychological test.",
      "- The twist for later: the Mumble Virus wasn't just made to change music. It was designed to make people stop questioning the world around them. Issue #001 doesn't reveal it.", ""]
(out / "SCRIPT.md").write_text("\n".join(L))
print(len(pages), "pages,", sum(len(p["panels"]) for p in pages), "panels")
