#!/usr/bin/env python3
"""Ashen Requiem: townsfolk pass 2 (re-runnable; run after the other people placers: gen_static, gen_letters, gen_strays,
gen_photos, gen_toys). Sixteen new ordinary people on the emptiest maps, two each, placed like the Static (reachable open
floor, away from warps/signs/people, out of trainer sight). Each has a line for the story and a BURN / SEAL line after
the Requiem (FLAG_REQUIEM_BURN / FLAG_REQUIEM_SEAL). Scripts sit between `@ >>> townsfolk2` / `@ <<< townsfolk2`.
"""
import re, sys
sys.path.insert(0, 'tools/ashen')
import gen_letters as gl
import gen_strays as gs

text = gl.text
TAG = 'townsfolk2'
gs.TAG = TAG

# map, key, gfx, target, story line(s), burn line, seal line
FOLK = [
    ('OldRailBridge', 'LINESMAN', 'OBJ_EVENT_GFX_HIKER', (10, 60),
     ['LINESMAN: I walked this bridge twice a day for thirty years, checking bolts.',
      'Nobody pays me now. I still check them. Somebody ought to know if it\'s going to fall.'],
     'LINESMAN: The COVENANT wants the high line for their pilgrims. I told them the bolts are fine. They are.',
     'LINESMAN: The city hired me back! Same bolts, same walk. They even gave me a hat.'),
    ('OldRailBridge', 'ANGLER', 'OBJ_EVENT_GFX_FISHERMAN', (6, 30),
     ['ANGLER: Fish in the canal glow a little at night. I throw those back.',
      'The ones that don\'t glow, I throw back too. Can\'t be too careful.'],
     'ANGLER: More of them glow now. Pretty, in a way. Still throwing them back.',
     'ANGLER: Caught one today with nothing wrong with it at all. I nearly cried.'),
    ('OldHighway', 'HITCHER', 'OBJ_EVENT_GFX_MAN_4', (40, 14),
     ['HITCHER: Been waiting for a ride north since spring.',
      'Only trucks on this road are HALCYON\'s, and they don\'t stop for anybody.'],
     'HITCHER: The COVENANT convoys stop. They want you to walk the rest of the way, though. Penance.',
     'HITCHER: Got a ride yesterday, first in a year. Nice fellow. I got out here to wait for another, just to feel it again.'),
    ('OldHighway', 'SIGNPAINTER', 'OBJ_EVENT_GFX_ARTIST', (66, 14),
     ['SIGN PAINTER: I painted every road sign in CINDERHALL. Every one.',
      'Now they\'re all pointing at towns that aren\'t there. I keep meaning to paint them over.'],
     'SIGN PAINTER: The COVENANT asked me to paint "NORTH" on everything. Just "NORTH". I did it. It pays.',
     'SIGN PAINTER: New signs! Real names, real distances. My hands shook doing the first one.'),
    ('HollowWood', 'FORAGER', 'OBJ_EVENT_GFX_WOMAN_3', (30, 12),
     ['FORAGER: Mushrooms grow fat in the burnt heart of the wood.',
      'I don\'t eat them. I sell them to people from the SPIRE who think they\'re rustic.'],
     'FORAGER: The SPIRE folk are gone. The COVENANT eats the mushrooms raw. Says the ash is holy. I don\'t argue.',
     'FORAGER: FERN\'s people tested my mushrooms. Half are safe now! I ate one. It tasted like a forest.'),
    ('HollowWood', 'BIRDER', 'OBJ_EVENT_GFX_BUG_CATCHER', (14, 34),
     ['BIRDER: I count the birds every week. Used to be forty kinds in here.',
      'This week, eleven. Last week, twelve. I keep counting anyway.'],
     'BIRDER: Nine kinds this week. The ash does it. I write them down so someone remembers.',
     'BIRDER: Fourteen kinds! FOURTEEN! A STARLY came back. I had to sit down.'),
    ('Gardenshade', 'BEEKEEPER', 'OBJ_EVENT_GFX_MAN_3', (24, 20),
     ['BEEKEEPER: My COMBEE hives died the first summer.',
      'I keep the boxes painted anyway. If anything ever comes back, it should have somewhere to live.'],
     'BEEKEEPER: Still no bees. The boxes are grey with ash now. I paint them again every Sunday.',
     'BEEKEEPER: A COMBEE moved into box three! Just one. I\'ve named her HOPE, which is embarrassing.'),
    ('Gardenshade', 'GRANDMA', 'OBJ_EVENT_GFX_OLD_WOMAN', (10, 18),
     ['GRANDMA: My grandson sends me pictures from the SPIRE. Green lawns, blue water.',
      'I tell him the garden\'s doing lovely. He doesn\'t need to know.'],
     'GRANDMA: He wrote that the SPIRE\'s emptying out. He wants to come home. I told him the garden\'s lovely.',
     'GRANDMA: He\'s coming home next month. I planted his old bed with FERN\'s seedlings. It really is lovely now.'),
    ('PylonWalk', 'LINEWORKER', 'OBJ_EVENT_GFX_HIKER', (30, 16),
     ['LINEWORKER: These pylons still carry power. To the SPIRE. Only to the SPIRE.',
      'The towns they cross get none of it. We string it right over their roofs.'],
     'LINEWORKER: The SPIRE\'s dark half the night now. The COVENANT cut a line. I didn\'t see who. Honest.',
     'LINEWORKER: We\'re running taps down to the towns. First house lit up last week. Whole street came out to look.'),
    ('PylonWalk', 'KITE_GIRL', 'OBJ_EVENT_GFX_GIRL_3', (14, 16),
     ['GIRL: I fly my kite between the pylons. Mom says not to, because of the wires.',
      'But up there the wind\'s clean. You can feel it on the string.'],
     'GIRL: The wind smells like a campfire every day now. My kite\'s gone grey.',
     'GIRL: I made a new kite! It\'s blue. Like the sky is now. Did you know the sky is blue?'),
    ('OldQuarter', 'BELLRINGER', 'OBJ_EVENT_GFX_OLD_MAN', (28, 24),
     ['BELL-RINGER: I rang the cathedral bells at 03:15 that night. Nobody had told us to.',
      'We just knew. I ring them at 03:12 every year now. Some people come out and stand in the street.'],
     'BELL-RINGER: The COVENANT wants the bells rung every hour now. My arms aren\'t what they were.',
     'BELL-RINGER: They asked me to ring for the memorial. Four hundred and twelve times. I did all of them.'),
    ('OldQuarter', 'NOVICE', 'OBJ_EVENT_GFX_MANIAC', (6, 18),
     ['NOVICE: I joined the COVENANT for the soup. I stayed for the singing.',
      'I don\'t really believe the fire is holy. Don\'t tell OSRIC. Or do. I think he knows.'],
     'NOVICE: They say the fire was a blessing. I watched my street burn. I sing anyway. It helps.',
     'NOVICE: OSRIC says we can believe what we like now, as long as we feed people. I\'m still here. The soup\'s still good.'),
    ('TheKiln', 'GLASSBLOWER', 'OBJ_EVENT_GFX_BLACK_BELT', (8, 18),
     ['GLASSBLOWER: Sand from the GLASSFIELDS melts at half the heat it used to.',
      'Something cooked it first. The glass comes out faintly green. Sells like mad at the SPIRE.'],
     'GLASSBLOWER: The COVENANT wants green glass for their lanterns. I make them by the crate.',
     'GLASSBLOWER: FERN tested my glass. Too hot to sell! I\'m making clear glass from shipped sand now. It\'s dull. I love it.'),
    ('TheKiln', 'FOUNDRY_KID', 'OBJ_EVENT_GFX_BOY_1', (22, 16),
     ['BOY: My dad works the night furnace. He comes home smelling like burnt pennies.',
      'BRAM says I can be a smith when I\'m big. I\'m practising on spoons.'],
     'BOY: Dad works days now, at the COVENANT forge. He still smells like pennies.',
     'BOY: The night furnace is shut for good! Dad\'s home for dinner every day. It\'s weird. Good weird.'),
    ('Skyway', 'CONDUCTOR', 'OBJ_EVENT_GFX_MAN_2', (24, 20),
     ['RETIRED CONDUCTOR: I punched tickets on the express for twenty years. Never missed a stop.',
      'The cars are still up there on the line. Nobody\'s told them they\'re not going anywhere.'],
     'RETIRED CONDUCTOR: They\'re scrapping the line for the COVENANT forges. I go and watch. Somebody should.',
     'RETIRED CONDUCTOR: SKYE wants me to train the new crews. Me! I\'ve bought new shoes.'),
    ('Skyway', 'LAUNDRESS', 'OBJ_EVENT_GFX_WOMAN_4', (30, 12),
     ['LAUNDRESS: I hang the washing out at dawn and fetch it in grey by noon.',
      'Everyone up here wears grey now. Saves arguing about colours.'],
     'LAUNDRESS: Grey by ten now. I\'ve stopped hanging it out. We dry it indoors by the stove.',
     'LAUNDRESS: Washing came in WHITE today. White! I stood there holding a sheet like a fool.'),
]


def main():
    blocks = {}
    for m, key, gfx, target, story, burn, seal in FOLK:
        lid = 'LOCALID_TF2_%s_%s' % (re.sub(r'(?<!^)([A-Z])', r'_\1', m).upper(), key)
        k = key.title().replace('_', '')
        S, T = '%s_EventScript_Tf2%s' % (m, k), '%s_Text_Tf2%s' % (m, k)
        gl.place(m, lid, gfx, target, S)
        blk = '''%(S)s::
	goto_if_set FLAG_REQUIEM_BURN, %(S)sBurn
	goto_if_set FLAG_REQUIEM_SEAL, %(S)sSeal
	msgbox %(T)s, MSGBOX_NPC
	end

%(S)sBurn::
	msgbox %(T)sBurn, MSGBOX_NPC
	end

%(S)sSeal::
	msgbox %(T)sSeal, MSGBOX_NPC
	end

''' % {'S': S, 'T': T}
        blk += text(T, story) + text(T + 'Burn', [burn]) + text(T + 'Seal', [seal])
        blocks[m] = blocks.get(m, '') + blk
    for m, blk in blocks.items():      # one block per map (put_block replaces the map's block)
        gs.put_block(m, blk)
    print('townsfolk2:', len(FOLK))


if __name__ == '__main__':
    main()
