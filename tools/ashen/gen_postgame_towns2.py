"""Ashen Requiem postgame: more townsfolk answer the Requiem choice (round 14). Run from repo root; re-runnable.
Same mechanism as gen_postgame_towns.py (two goto_if_set lines tagged '@ requiem2' in front of the NPC's msgbox; new
scripts and text between '@ >>> requiem towns 2' and '@ <<< requiem towns 2'), for people it didn't cover: clinic and
mart regulars, kids, the Spire's residents, the museum.
"""
import json, re

W = 33


def rd(p): return open(p).read()
def wr(p, s): open(p, 'w').write(s)


def text(label, paras):
    out = []
    for para in paras:
        words, lines, cur = para.split(), [], ''
        for w in words:
            if len(cur) + len(w) + (1 if cur else 0) > W:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w) if cur else w
        lines.append(cur)
        for i, l in enumerate(lines):
            out.append((l, i))
        out.append(None)
    out.pop()
    rows = []
    for k, item in enumerate(out):
        if item is None: continue
        l, i = item
        nxt = out[k + 1] if k + 1 < len(out) else 'END'
        end = '$' if nxt == 'END' else ('\\p' if nxt is None else ('\\n' if i == 0 else '\\l'))
        rows.append('\t.string "%s%s"\n' % (l, end))
    return '%s:\n' % label + ''.join(rows) + '\n'


# map -> [(local_id, burn paragraphs, seal paragraphs)]   (no speaker prefix: these people had none)
NPCS = {
 'SaltgateDocks_Clinic': [
  ('LOCALID_SALTGATE_CLINIC_PATIENT',
   ["They treat people for free now, same as POKéMON. The Covenant pays for it in ash-bricks, somehow."],
   ["The city runs this clinic now. People and POKéMON, same queue, no charge.", "Took eight years and a funeral."]),
  ('LOCALID_SALTGATE_CLINIC_MOTHER',
   ["The HALCYON logo's gone from the bandages. Somebody burned the whole stock in the street."],
   ["The new bandages are plain white. No logo.", "I didn't know I'd been flinching at it till it was gone."])],
 'SaltgateDocks_Mart': [
  ('LOCALID_SALTGATE_MART_SHOPPER',
   ["Prices came down when HALCYON's ships stopped. Funny how that works."],
   ["Potions went DOWN this week. I checked the tag twice."])],
 'OldRailBridge': [
  ('LOCALID_RAILBRIDGE_HIKER',
   ["Covenant crews pulled the high line's rivets for their furnaces. It's coming down by the yard now."],
   ["They're bolting the high line back together. I gave them my spare rivets. I'd been keeping them, just in case."])],
 'Rustline_Clinic': [
  ('LOCALID_RUSTLINE_CLINIC_MECHANIC',
   ["NADIA rebuilt the healing machine again. Third time. Now it hums in F sharp. She says that's the fire's key."],
   ["The city sent a new healing machine. NADIA took it apart, then put the old one back together with its parts.", "Still E flat."])],
 'WitheredWalk': [
  ('LOCALID_WITHERED_OLD_MAN',
   ["After the burn I opened the doors again. Ash, and an egg on the hearth. Warm.", "I haven't decided what to make of it."],
   ["An egg hatched in the old house this spring. First one in eight years.", "I sat on the step and laughed like a fool."]),
  ('LOCALID_WITHERED_GIRL',
   ["The pond's grey on top now, like a lid. The POKéMON still come up for air."],
   ["There are frogs in the pond! Real ones! FERN says that means the water's well."])],
 'Gardenshade': [
  ('LOCALID_GARDENSHADE_TWIN',
   ["Mama says the flowers woke up and went north with the Covenant.", "I don't think that's how flowers work."],
   ["The flowers woke up! Mama cried. Then I cried. Then we picked some."])],
 'Gardenshade_Clinic': [
  ('LOCALID_GARDENSHADE_CLINIC_PATIENT',
   ["The HALCYON doctor's gone. The Covenant medic says it was never stress.", "At least somebody said it."],
   ["They found my shift on the soil-truck logs. The city's paying for my treatment.", "My hair's coming back grey. I'll take grey."])],
 'Gardenshade_Mart': [
  ('LOCALID_GARDENSHADE_MART_SHOPPER',
   ["Still no seed packets. The Covenant says plant in ash, and wait."],
   ["SEED PACKETS! A whole rack! I bought one of everything."])],
 'Glassfields': [
  ('LOCALID_GLASS_SCAVENGER',
   ["The Covenant hauls the glass north and melts it into windows. Our sky, in their houses."],
   ["The PRESS printed what made the glass. Now people come out here and just stand.", "I sell them water. Seems wrong to charge."]),
  ('LOCALID_GLASS_GIRL',
   ["The berries came up red this year, not purple. Grandma says that's the ash talking."],
   ["They're putting the rest stop back! With a roof and everything!"])],
 'TheKiln': [
  ('LOCALID_KILN_SOAKER_1',
   ["Forty years at the furnace, and now the whole crater's one. The pool's still the only thing that helps."],
   ["The city doctor came to the springs and LOOKED at my burns. Wrote it down, too.", "First time anyone did."]),
  ('LOCALID_KILN_SOAKER_2',
   ["My husband tore up the pledge and fed it to the furnace. Best fire I ever saw."],
   ["He finally told me what they burned down there. Then he told the PRESS.", "I've never been prouder of that stubborn man."]),
  ('LOCALID_KILN_KID',
   ["Papa took me to the furnace door again! It's just a door now. The fire went somewhere else."],
   ["The furnace is shut for good. Papa's going to teach me to cast bells instead!"])],
 'TheKiln_Clinic': [
  ('LOCALID_KILN_CLINIC_WORKER',
   ["I'm staying on. The burns are healing now that nobody feeds the furnace. Slowly."],
   ["My report went into the city's inquiry. Page forty. Somebody finally read it."])],
 'OldHighway': [
  ('LOCALID_HIGHWAY_KID',
   ["I found another HALCYON badge in the ash! Mom let me throw it in the Covenant fire. It went POP."],
   ["I found a coin with the old city on it! The PRESS lady said it's from before. I'm keeping it forever."])],
 'Lanternrow': [
  ('LOCALID_LANTERN_TRADER',
   ["The TUTOR's busier than ever. Everyone wants their POKéMON to remember things.", "Funny, after a fire."],
   ["HALCYON's shops shut. Now everyone buys from us. I don't know what to do with honest customers."]),
  ('LOCALID_LANTERN_GENT',
   ["VESPER says the cards came up fire for a week. Then she stopped drawing."],
   ["VESPER read for the whole street at the lantern night. Free. She said the cards owed us one."])],
 'Lanternrow_Clinic': [
  ('LOCALID_LANTERN_CLINIC_PATRON',
   ["The lantern hall sings fire songs now. Hard on the voice. Good for the heart."],
   ["We sang the four hundred and twelve names at the lantern hall. It took all night. Nobody left."])],
 'Brineworks': [
  ('LOCALID_BRINE_WOMAN',
   ["No more rations. The Covenant opened new wells and handed out buckets. Nobody asks where they're from."],
   ["Water from the tap. Clean. I've filled every pot in the house twice just to watch it run."]),
  ('LOCALID_BRINE_OLD_HAND',
   ["The filters run cold now. Whatever was in them burned off with the CORE."],
   ["The city put me back on the plant as a tester. Forty years in, and finally someone wants my numbers."]),
  ('LOCALID_BRINE_BOY',
   ["The Tide Rats and Pipe Kings made peace. Now they fight the Covenant carts for scrap. Together."],
   ["The gangs are fixing pipes for the city now. My sister wears a hard hat! She hates it. She loves it."])],
 'Brineworks_Mart': [
  ('LOCALID_BRINE_MART_SHOPPER',
   ["FRESH WATER's cheap again. I still bought six. Habit."],
   ["Nobody buys bottled water anymore. The clerk keeps a pyramid of it for decoration."])],
 'HollowRoad': [
  ('LOCALID_HOLLOW_GIRL',
   ["The sea's grey now, not tea-coloured. Grandpa says grey is better than tea."],
   ["The sea's going blue at the edges! Grandpa says by summer you'll be able to see your feet."]),
  ('LOCALID_HOLLOW_PILGRIM',
   ["The pilgrims walk north now, not to the cathedral. They say the new city's waiting."],
   ["Pilgrims still come. But they walk back home after, now. That's new."])],
 'HollowWood': [
  ('LOCALID_HOLLOW_WOOD_HERMIT',
   ["Fifty years in this wood. The fire came back for what it missed.", "There's a green shoot in the giant's ashes. I'm watching it every morning."],
   ["The leaves came back. Small ones. Pale. Fifty years, and I've never been so glad to rake."]),
  ('LOCALID_HOLLOW_WOOD_BOY',
   ["The COVENANT lady came back for me. She asked if I wanted to go north. I said ask my mom."],
   ["I don't get lost in here anymore. Someone tied ribbons on the trees for every name. You just follow them."])],
 'OldQuarter': [
  ('LOCALID_OLDQ_BOY',
   ["The COVENANT moved their soup kitchen north. The cathedral took over. The soup's worse. Don't tell OSRIC."],
   ["The city runs the soup kitchen now, with the Covenant's old pots. Same soup. More bread."])],
 'OldQuarter_Clinic': [
  ('LOCALID_OLDQ_CLINIC_WIDOW',
   ["Human error, they wrote. The fire took the letter. I didn't try to save it."],
   ["The PRESS printed the control log. It wasn't human error. It was one human.", "I framed the page."])],
 'PylonWalk': [
  ('LOCALID_PYLON_KID',
   ["The rail doesn't hum anymore. Grandpa says the wires came down in the burn. I miss the humming."],
   ["The rail hums all day now! They're running power back to the SKYWAY. Grandpa says trains next!"])],
 'Skyway': [
  ('LOCALID_SKYWAY_KID',
   ["My flying game's harder now. The ash falls faster!"],
   ["I made a new flying game. You dodge the birds! There's SO many birds now."])],
 'Skyway_Clinic': [
  ('LOCALID_SKYWAY_CLINIC_PILOT',
   ["SKYE took her plane up the day the CORE burned. Flew right over it. Said she had to see it go."],
   ["SKYE's flying again. Mail runs, every morning. She says it's the first job she ever chose."])],
 'Skyway_Station': [
  ('LOCALID_STATION_SWEEPER',
   ["Nobody polishes the DIRECTOR's car now. I swept it out and left the door open for the birds."],
   ["They're turning the DIRECTOR's car into a reading room. I'm to keep it swept. Happily."])],
 'HalcyonSpire': [
  ('LOCALID_SPIRE_CITY_GIRL',
   ["Dad doesn't work on the fourth floor anymore. Nobody does. He says the DIRECTOR lied about everything."],
   ["Dad testified at the inquiry. He was so scared. I held his hand the whole time."]),
  ('LOCALID_SPIRE_CITY_MAN',
   ["There was no ceremony. There was a fire instead. I watched it from my balcony all night."],
   ["They sealed it, but not how HALCYON wanted. There's a stone with names on it.", "I went. I didn't know any of them. I stayed an hour anyway."]),
  ('LOCALID_SPIRE_CITY_JOGGER',
   ["The air tastes of smoke now, even here. I run anyway. I run toward it, mostly."],
   ["I run out to the KILN now and back. Twenty miles. I never went past the boulevard before."]),
  ('LOCALID_SPIRE_CITY_PAINTER',
   ["HALCYON stopped paying. So I paint what's there now. Turns out it's beautiful."],
   ["The museum bought my painting of the BRINEWORKS sea wall. The real one, not the brochure one."]),
  ('LOCALID_SPIRE_CITY_KID',
   ["Our teacher tore the CORE page out of the textbook. Then she told us the real story. Some kids cried."],
   ["We learned about the CORE again at school. A new book. The DIRECTOR isn't the hero in it."]),
  ('LOCALID_SPIRE_CITY_DOCKER',
   ["No more cement boats. Covenant barges come in empty and go out full of ash."],
   ["The harbor's open to everyone now. Fishing boats, ferries, a man with a rowboat full of lemons."])],
 'HalcyonSpire_Clinic': [
  ('LOCALID_SPIRE_CLINIC_PATIENT',
   ["They sent half the medicine to the KILN. Took the shelves with it. I'm not complaining."],
   ["Every clinic gets the same medicine now. The KILN got bandages AND prayers, plus everything we have."])],
 'HalcyonSpire_Museum': [
  ('LOCALID_SPIRE_MUSEUM_KID',
   ["The CORE model doesn't light up anymore. Somebody pulled the plug. Mom says good."],
   ["The CORE model has a new button! It shows the night as it really was. Then four hundred and twelve lights."]),
  ('LOCALID_SPIRE_MUSEUM_TEACHER',
   ["Children, gather round. Today we are here to learn the right questions."],
   ["Children, gather round. Today we read the names. All of them. Take your time."]),
  ('LOCALID_SPIRE_MUSEUM_SURVIVOR',
   ["The painting's gone. Burned, with half the museum's lies. I came to see the empty wall.", "It's the truest thing in here."],
   ["They asked me to tell what I saw that night, for the new exhibit. White. Then silence.", "This time they wrote down every word."])],
 'HalcyonSpire_1F': [
  ('LOCALID_SPIRE_LOBBY_VISITOR',
   ["I came to sell my land. There's nobody to buy it. So I'm going home to live on it."],
   ["The city's giving the land back. I came to sign for it. Same desk, different paper."]),
  ('LOCALID_SPIRE_LOBBY_CLERK',
   ["Welcome to... I don't know what we are now. The lobby's a shelter for the burnt-out families."],
   ["Welcome to the CINDERHALL RECORDS OFFICE! ...Nobody makes me say that. I just like it."])],
}

BEGIN, END = '@ >>> requiem towns 2\n', '@ <<< requiem towns 2\n'


def main():
    n = 0
    for m, npcs in NPCS.items():
        js = json.load(open('data/maps/%s/map.json' % m))
        p = 'data/maps/%s/scripts.inc' % m
        s = rd(p)
        i = s.find(BEGIN)
        if i != -1:
            j = s.index(END, i) + len(END)
            s = s[:i].rstrip('\n') + '\n' + s[j:]
        s = re.sub(r'\tgoto_if_set FLAG_REQUIEM_(BURN|SEAL), \w+  @ requiem2\n', '', s)
        block = BEGIN + '@ Burn/Seal lines for townsfolk (tools/ashen/gen_postgame_towns2.py)\n'
        for lid, burn, seal in npcs:
            label = next(o['script'] for o in js['object_events'] if o.get('local_id') == lid)
            m2 = re.search(r'^%s::\n(\tmsgbox \w+, MSGBOX_NPC\n)' % re.escape(label), s, re.M)
            assert m2, (m, label)
            s = s[:m2.start(1)] + ('\tgoto_if_set FLAG_REQUIEM_BURN, %s_Burn2  @ requiem2\n'
                                   '\tgoto_if_set FLAG_REQUIEM_SEAL, %s_Seal2  @ requiem2\n' % (label, label)) + s[m2.start(1):]
            tb = label.replace('_EventScript_', '_Text_')
            block += ('\n%s_Burn2::\n\tmsgbox %sBurn2, MSGBOX_NPC\n\tend\n\n%s_Seal2::\n\tmsgbox %sSeal2, MSGBOX_NPC\n\tend\n\n'
                      % (label, tb, label, tb))
            block += text(tb + 'Burn2', burn) + text(tb + 'Seal2', seal)
            n += 1
        block += END
        wr(p, s.rstrip('\n') + '\n\n' + block)
    print('requiem towns 2: %d people' % n)


if __name__ == '__main__':
    main()
