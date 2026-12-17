"""New characters for RDR2 chapters I-IV (17 Dec 2026), built from the lore2 / arthur3 kit (no game references used).
All are full-body looks (full=True) for the wider framing. Draw with DRAW[name](x, t, Q) through person().
Kids: lore2 kid face + body_w/body_h/body_y like JACK, legs and arms shortened with leg_s / arm_s (studio2d/body.py)."""
import lore2, arthur3, cast4

F = dict(full=True)
KIDBODY = dict(full=True, kid=True, body_w=.7, body_h=1.25, body_y=-40, neck_w=.68, leg_s=.5, arm_s=.62, hand_s=.8)

# ---- chapter I
LYLE = dict(lore2.ARTHUR, **F, skin='#c8916a', hair='#2e2016', beardc='#2a1c12', browc='#24180e', stubble=.75, beard=False, moustache='arthur',
            old=.5, lines=True, hollow=1., crease=.7, ruddy=.3, scars=None, frown=.6, lid=.5, brow_bushy=True,
            shirt='#7a6e5a', stripes=False, vest=None, coat='#3e342a', coat_collar='#2a221c', coat_open=120, bandana='#5a2a1e',
            hat='#2a2420', hat_kind='wide', band='#1a1410', feather=False, strap=None, pants='#3a3430', boots='#2a1e14')
ARTHUR_KID = dict(dict(lore2.JACK, **KIDBODY), skin='#e4ae86', hair='#5a3a22', browc='#4a2e1a', iris='#6a8aa0', top='kid', freckles=False,
                  shirt='#9a8a6e', collar='band', collar_c='#9a8a6e', coat=None, scarf=None, suspenders='#4a3626', frown=.7, smile=0., lid=.55, brow_ang=8, size=.72,
                  pants='#4a4038', boots='#3a2616')
ARTHUR_TEEN = dict(arthur3.ARTHUR3, **F, beard_v='none', skin='#e4ac80', hair_hi=.22, body_w=.84, leg_s=.94, strap=None, size=.94,
                   shirt='#8a8270', stripes=False, vest=None, coat='#4a3e32', coat_collar='#3a3026', coat_open=110, bandana='#3a3430',
                   hat_c='#5a4a3c', band='#3a2a1e', concho=False, xf={'hat': (.74, .74, 0, -122)}, pants='#40403c', boots='#3a2a1c', gunbelt=None)
DUTCH_YOUNG = dict(lore2.DUTCH, **F, old=0., lines=False, crease=0., hollow=.3, smile=.6, coat='#2c2832', coat_collar='#1a181e', coat_open=110,
                   pants='#2a2830', boots='#1a1614', gunbelt='#2a2220', grip_c='#e8e0d0')
HOSEA_YOUNG = dict(lore2.HOSEA, **F, hair='#5e4e3a', browc='#4a3c2c', old=.15, lines=False, hollow=.6, crease=.1, smirk=.6,
                   coat='#5a4a3a', coat_collar='#3a3028', coat_open=120, hat='#4a3e32', hat_kind='bowler', band='#2a2018',
                   pants='#4a4238', boots='#2e2218')
JOHN_KID = dict(dict(lore2.JACK, **KIDBODY), skin='#dcaa88', hair='#2a1e16', browc='#1e140e', iris='#6a7a6a', top='kid', freckles=False,
                shirt='#8a7e6a', collar='band', collar_c='#8a7e6a', coat='#5a4a3a', coat_collar='#4a3c2e', coat_open=60, double=False, scarf=None,
                frown=.8, smile=0., lid=.55, brow_ang=8, pants='#3e3a36', boots='#2e2016', leg_s=.56, arm_s=.66, size=.8)

# ---- chapter II
ARTHUR_SUIT = dict(arthur3.ARTHUR3, **F, shirt='#e8e4da', stripes=False, vest='#3a3440', stitch=False, pencil=False, strap=None, bandana=None, tie='#2a2430',
                   coat='#2a2832', coat_collar='#1a181e', coat_open=120, pants='#2a2832', boots='#1a1614', gunbelt=None)
ISAAC_TODDLER = dict(dict(lore2.JACK, **KIDBODY), skin='#f2c8aa', hair='#7a5a3a', top='kid', freckles=False, shirt='#c8b89a', coat=None, scarf=None,
                     smile=.2, lid=.75, leg_s=.34, arm_s=.55, body_h=1.05, body_y=-36, size=.56, pants='#6a5a48', boots='#4a3626')
MARY_FATHER = dict(lore2.STRAUSS, **F, hair='#d8d4cc', browc='#b8b4ac', glasses=None, bowtie=None, tie='#2a2a3a', moustache='micah', beardc='#d0ccc4',
                   vest='#3a3a44', coat='#2a2a34', coat_collar='#1a1a22', coat_open=110, collar='wing', frown=.8, smile=0., brow_ang=8,
                   pants='#2a2a30', boots='#141416')
SHOPKEEPER = dict(lore2.MILTON, **F, hair='#7a6a5a', hat=None, badge=False, coat=None, tie=None, bowtie='#6a2a22', vest='#6a5a44', vest_stripes=None,
                  overalls='#e0d8c4', shirt='#e8e4d8', collar='band', collar_c='#e8e4d8', old=.6, frown=.2, smile=0., lid=.7, brow_ang=-8, ruddy=.8,
                  pants='#4a4440', boots='#2a2018')

# ---- chapter IV
PEARSON = dict(lore2.UNCLE, **F, hair='#6a4a30', beardc='#6a4a30', browc='#5a3e26', hat=None, body_w=1.18, overalls='#e4dcc8', shirt='#8a6e52',
               stripes=False, vest=None, rolled=True, smile=.3, old=.4, ruddy=1., pants='#4a3e34', boots='#2e2218')
ARCHIE = dict(dict(lore2.JACK, **KIDBODY), skin='#e6c2a6', hair='#8a6a46', top='kid', freckles=True, shirt='#b8ae9a', coat=None, scarf=None,
              suspenders='#5a4a3a', frown=.4, smile=0., lid=.7, brow_ang=-8, pants='#5a5248', boots='#3a2a1e', leg_s=.54, size=.74)

for _n, _v in list(globals().items()):        # a None value means 'not this part': drop it so the kit's defaults apply
    if isinstance(_v, dict) and _v.get('full'): globals()[_n] = {k: v for k, v in _v.items() if v is not None}

LOOKS = dict(lyle=LYLE, arthur_kid=ARTHUR_KID, arthur_teen=ARTHUR_TEEN, dutch_young=DUTCH_YOUNG, hosea_young=HOSEA_YOUNG, john_kid=JOHN_KID,
             arthur_suit=ARTHUR_SUIT, isaac=ISAAC_TODDLER, mary_father=MARY_FATHER, shopkeeper=SHOPKEEPER, pearson=PEARSON, archie=ARCHIE)
DRAW = {k: lore2.front for k in LOOKS}
for k in ('arthur_teen', 'arthur_suit'): DRAW[k] = arthur3.draw
