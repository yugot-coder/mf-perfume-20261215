import os

ENTRY = "La Vie-inspired kitchen blend (original, from public notes only) - makes 50.0g. All notes are fragrance oils.\nTop: blackcurrant 1.0g, pear 1.5g. Heart: iris 1.0g, jasmine 1.5g, orange blossom 1.0g. Base: praline 2.0g, vanilla 2.0g, patchouli 0.5g, tonka bean 1.5g. Perfumer's alcohol 38.0g.\n1) Tare a clean glass bottle on a 0.1g scale. Add base oils first, then heart, then top; swirl 30 seconds.\n2) Pour in the alcohol slowly, cap, and shake gently 1 minute until clear.\n3) Label with the date. Macerate 14 days in a dark cupboard, shaking 10 seconds daily, then rest 2 days and decant into a spray bottle.\nSafety: patch-test one drop on your inner wrist and wait 24 hours before wearing; do not use it if skin itches or reddens."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt','w',encoding='utf-8') as fh:
    fh.write(ENTRY)
