#!/usr/bin/env fontforge

##############################################################################
#
# Muktamsiddham OTF source to TTF source conversion script
#
# This script only runs under FontForge with Python scripting support.
#
##############################################################################

import fontforge
from sys import argv

font = fontforge.open(argv[2])

font.generate(argv[1], flags=('opentype', 'no-FFTM-table', 'no-mac-names'))
