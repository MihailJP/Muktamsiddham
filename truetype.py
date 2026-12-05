#!/usr/bin/env fontforge

##############################################################################
#
# Muktamsiddham OTF source to TTF source conversion script
#
# This script only runs under FontForge with Python scripting support.
#
##############################################################################

import fontforge

font = fontforge.open("Outlines.sfd")
font.em = 2048
font.is_quadratic = True
font.selection.all()
font.addExtrema(); font.round()
font.simplify(); font.round()
font.addExtrema(); font.round()
font.autoHint()
font.fontname = "MuktamsiddhamT"
font.fullname = font.fontname
font.familyname = font.fontname
names = [((n[0], n[1], n[2] + "T") if (n[0] != 'English (US)') and(n[1] in ['Family', 'Fullname']) else n) for n in font.sfnt_names]
font.sfnt_names = names
font.save("OutlinesTT.sfd")
