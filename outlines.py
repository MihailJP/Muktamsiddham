#!/usr/bin/env fontforge

##############################################################################
#
# Muktamsiddham OTF source to TTF source conversion script
#
# This script only runs under FontForge with Python scripting support.
#
##############################################################################

import fontforge
from math import radians

font = fontforge.open("Muktamsiddham.sfd")
font.strokedfont = False

strokeType = {
	'section01': ('circular', 40),
	'section02': ('circular', 40),
	'section03': ('circular', 40),
	'section04': ('circular', 40),
	'section05': ('circular', 40),
	'section06': ('circular', 40),
	'section07': ('circular', 40),
	'section08': ('circular', 40),
	'section09': ('circular', 30),
	'section11': ('circular', 40),
	'section12': ('circular', 40),
	'section13': ('circular', 40),
	'section14': ('circular', 40),
	'section15': ('circular', 35),
}

for glyph in font.glyphs():
	if glyph.isWorthOutputting():
		if glyph.glyphname not in strokeType:
			glyph.stroke("eliptical",100,40,radians(-30.0),"square","round")
		elif strokeType[glyph.glyphname][0] == 'circular':
			glyph.stroke("circular",strokeType[glyph.glyphname][1],"square","round")
		else: # this should not occur
			raise ValueError("unsupported stroke type")

font.selection.all()
font.addExtrema();font.round()
font.simplify();font.round()
font.removeOverlap();font.round()
font.simplify();font.round()
font.addExtrema();font.round()

latinFont = fontforge.open("LatinGlyphs.sfd")
font.encoding = "UnicodeBmp"
codepoints = set()
for glyph in latinFont.glyphs():
	if glyph.isWorthOutputting():
		assert glyph.unicode >= 0
		try:
			font[glyph.unicode] # Check if the glyph already exists
			# Already exists: do nothing
		except TypeError: # No such glyph yet
			codepoints.add(glyph.unicode)
for i in range(2):  # paste twice to ensure accents
	for glyph in latinFont.glyphs():
		if glyph.isWorthOutputting() and glyph.unicode in codepoints:
			assert glyph.unicode >= 0
			latinFont.selection.select(glyph.glyphname)
			latinFont.copy()
			font.selection.select(("unicode",),glyph.unicode)
			font.paste()
font.encoding = "Original"

font.importLookups(latinFont, latinFont.gsub_lookups)
font.importLookups(latinFont, latinFont.gpos_lookups)

font.autoHint()

font.save("Outlines.sfd")
