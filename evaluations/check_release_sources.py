from pathlib import Path
required=['README.md','docs/whitepaper.md','docs/north-star.md','docs/terminal-goal.md','replay.sh','conformance','evidence','release']
missing=[x for x in required if not Path(x).exists()]
print({'ready':not missing,'missing':missing})
