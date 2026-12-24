#!/usr/bin/env python3
"""Ashen Requiem: route and gym trainers' battle lines in Cinderhall's voice (re-runnable; run from the repo root).

The first chapters' trainers had lines that could sit in any region ("Wow, you're fast.", "Shattered!"). Each label here
gets a new text: the trainer's place, the burn, HALCYON or the COVENANT, the eight years since the ASHFALL. Labels are replaced
in place in their map's scripts.inc (the text block keeps its label, so nothing else changes).
"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ashenlib import textblock

LINES = {
    'OldRailBridge': {
        'TimmyIntro': "I know every train that ran on this line! The last one was the 02:30 shuttle. It never came back.",
        'TimmyDefeat': "Off the rails... like everything else.",
        'DaleIntro': "Nothing bites in this canal since the ash came down. My POKéMON bite, though!",
        'DaleDefeat': "Reeled in. By a kid from the ferry.",
    },
    'Rustline_Gym': {
        'KirkIntro': "First rule of the yard: never stand on the tracks. Second rule: HALCYON owns the tracks now.",
        'KirkDefeat': "Ran over. NADIA's going to laugh.",
        'ShawnIntro': "I welded these barriers out of the cars HALCYON scrapped. You won't get past my work!",
        'ShawnDefeat': "Bad weld... I'll redo it tonight.",
        'BenIntro': "My PAWNIARD sharpens itself on the old rail. Eight years of rust, and it's still hungry!",
        'BenDefeat': "Blunted on the first swing!",
        'VivianIntro': "Steel doesn't burn. That's why everything in RUSTLINE that survived is made of it!",
        'VivianDefeat': "Stripped my gears... you're tougher than steel.",
    },
    'WitheredWalk': {
        'BrandiIntro': "I picnic where the flower fields used to be. Mum says they'll come back. Battle?",
        'BrandiDefeat': "My lunch went flying into the dust...",
        'MelinaIntro': "I run this road every morning, ash or no ash. Try to keep up!",
        'MelinaDefeat': "Out of breath... the dust gets in your lungs out here.",
        'AishaIntro': "My grandfather farmed this whole walk. Now I train on it. Show me what you've got!",
        'AishaDefeat': "Hah! Good form! Grandpa would've liked you.",
    },
    'Gardenshade_Gym': {
        'JaredIntro': "These trellis gates only turn one way. FERN says that's how roots grow, too!",
        'JaredDefeat': "Turned around... and pruned.",
        'FlintIntro': "My seeds grew in soil FERN carried in by the bucket. Hard as rock now!",
        'FlintDefeat': "Cracked open. Still, they sprouted.",
        'AshleyIntro': "This gym is the only place in GARDENSHADE where flowers still bloom. I won't let you trample them!",
        'AshleyDefeat': "Wilted... but the roots are fine.",
        'RosaIntro': "Outside it smells of smoke. In here, it smells sweet. Breathe it in!",
        'RosaDefeat': "My perfume's gone flat... like the town.",
    },
    'Glassfields': {
        'HeidiIntro': "Only cactus POKéMON grow out here since the ASHFALL turned the sand to glass!",
        'HeidiDefeat': "Ouch, a prickly loss.",
        'BeckyIntro': "Watch your step! The glass crust breaks and the hot sand under it swallows you!",
        'BeckyDefeat': "I sank... right through the crust.",
        'BryanIntro': "Climbed every slag heap between here and THE KILN. Let's rumble!",
        'BryanDefeat': "Rolled right over me, like a loose cinder.",
    },
    'TheKiln_Gym_1F': {
        'GeraldIntro': "Twenty years at the pour. The night of the ASHFALL we kept the fires lit for the clinic. This is nothing!",
        'DanielleIntro': "I stoke the number two furnace. Eight years and it hasn't gone out once. Neither will I!",
        'JaceIntro': "Down here in the ash pit, it's my heat!",
        'JeffIntro': "Hot floor, hot slag, hot battle! BRAM hires tough!",
        'EliIntro': "I haul coal by day and dig out cinders by night. You're next!",
    },
    'OldHighway': {
        'JaylenIntro': "The highway's open again for the first time in eight years! First one through battles me!",
        'JaylenDefeat': "Wow, you drive the ash off fast.",
    },
    'Lanternrow_Gym': {
        'BlakeIntro': "VESPER taught me to read the lanterns. Yours burns bright. Let's see how bright!",
        'BlakeDefeat': "Didn't see that one in the flame.",
        'MauraIntro': "Shh. The cards keep showing the same tower, burning. And you. Battle!",
        'MauraDefeat': "The cards were right about you, at least.",
        'SamanthaIntro': "Your aura is all soot. Everyone's is, in this town. Let me clear it!",
        'SamanthaDefeat': "Your aura... got brighter.",
        'VirgilIntro': "My mind is a locked room. I locked it the night the CORE lit up the sky. Try the door!",
        'VirgilDefeat': "The door's open now...",
        'HannahIntro': "I dream about the white flash every night. Last night, you were in it. You lost!",
        'HannahDefeat': "Dreams lie, I guess. Good.",
        'NateIntro': "A gentleman never reads another man's mail. Or mind. Unless HALCYON is paying.",
        'NateDefeat': "Quite right. Well played.",
        'SylviaIntro': "Hehehe... the four hundred and twelve told me your name.",
        'SylviaDefeat': "The spirits went quiet... they like you.",
        'CliffordIntro': "I've played cards with VESPER since before the ASHFALL. Never won once.",
        'CliffordDefeat': "Not today either, it seems.",
        'MaceyIntro': "You look like you carry a lot of ash on your shoulders. Let me take your mind off it!",
        'MaceyDefeat': "Okay, that worked on me instead.",
        'NicholasIntro': "I counted every step you took from the LANTERN PRESS to here. Battle me!",
        'NicholasDefeat': "I lost count.",
    },
    'FloodgateRoad': {
        'PatIntro': "The street lamps on the levee burned out eight years ago. My LANTURN lights the road now!",
        'PatDefeat': "Lights out...",
        'MarcelIntro': "Rain on the canal, ash in the rain, lightning in the ash! My team loves it!",
        'MarcelDefeat': "Grounded in the grey mud!",
        'CaleIntro': "Bugs come out after the rain washes the ash off the leaves! So do I!",
        'CaleDefeat': "Squished in the mud.",
    },
    'Brineworks_Gym': {
        'JoshIntro': "Feel that hum in the floor? The twins wired this gym off the old CORE line!",
        'JoshDefeat': "Short circuit!",
        'TommyIntro': "I play guitar on the sea wall for the dock crews. My POKéMON play louder!",
        'TommyDefeat': "Feedback overload...",
        'MarcIntro': "GROUND types fear nothing in the BRINEWORKS! Too bad mine are ELECTRIC!",
        'MarcDefeat': "Grounded, me...",
    },
    'HollowRoad': {
        'IvanIntro': "Nothing lives in the dead lake anymore. Except my POKéMON!",
        'IvanDefeat': "Line snapped.",
        'BillyIntro': "I'm not scared of HOLLOW WOOD! Even if it burned from the inside out! Battle me to prove it!",
        'BillyDefeat': "Okay, maybe I'm a little scared.",
    },
    'HollowWood': {
        'LyleIntro': "The only bugs left in here are the ones tough enough to live in ash. Like mine!",
        'LyleDefeat': "Not tough enough...",
    },
    'OldQuarter_Gym': {
        'JocelynIntro': "Tea with the departed? OSRIC lets us set a cup for each of them. Steep a little longer, dear!",
        'JocelynDefeat': "Oversteeped...",
        'LauraIntro': "I sing the names of the four hundred and twelve. The ghosts sing back. Listen!",
        'LauraDefeat': "The hymn is over.",
        'CristianIntro': "I dug half the graves in the OLD QUARTER that winter. I keep them tidy, and the challengers out!",
        'CristianDefeat': "Swept away.",
        'LilithIntro': "Do you believe in curses? Everyone in CINDERHALL does now!",
        'LilithDefeat': "Cursed myself...",
    },
    'PylonWalk': {
        'PhilIntro': "My birds nest on the dead pylons. Nobody else is mad enough to go near them.",
        'PhilDefeat': "Grounded! Ha!",
        'JennaIntro': "I count the flocks for the RANGERS. They're coming back to the burn zone! You're scaring them!",
        'JennaDefeat': "Okay, okay! You win! Shh!",
    },
    'SpireRoad': {
        'HayateIntro': "You walked right past me! I learned to hide in the trees while HALCYON's patrols went by!",
        'HayateDefeat': "The tree has fallen...",
    },
}


def main():
    n = 0
    for m, table in LINES.items():
        p = 'data/maps/%s/scripts.inc' % m
        s = open(p).read()
        for key, text in table.items():
            label = '%s_Text_%s' % (m.split('_Gym')[0] + ('_Gym' if '_Gym' in m else ''), key)
            if m == 'TheKiln_Gym_1F':
                label = 'TheKiln_Gym_Text_%s' % key
            pat = re.compile(r'^%s:\n(?:\t\.string ".*"\n)+' % re.escape(label), re.M)
            assert pat.search(s), (m, label)
            s = pat.sub(lambda mm: textblock(label, text).rstrip('\n') + '\n', s, count=1)
            n += 1
        open(p, 'w').write(s)
    print('trainer lines: %d rewritten' % n)


if __name__ == '__main__':
    main()
