#!/usr/bin/env python3
"""Word counts of the rendered manuscript (manuscript/build/manuscript.md): main text = Introduction through
Conclusions (excluding abstract, statements, references, legends, tables); abstract separately."""
import re
from pathlib import Path
t = (Path(__file__).resolve().parents[1] / "manuscript/build/manuscript.md").read_text()
t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
main = t[t.index("# 1 Introduction"):t.index("# Figure legends")]
abst = t[t.index("# Abstract") + len("# Abstract"):t.index("# 1 Introduction")]
if "# Supplementary Material" in main:  # the short Supplementary Material section is not main text
    main = main[:main.index("# Supplementary Material")]
print(f"main text words: {len(main.split())}\nabstract words: {len(abst.split())}")
