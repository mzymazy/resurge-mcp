from pathlib import Path
import zipfile
root=Path(__file__).parents[1]; out=root/'release'/'resurge-contributor-pack.zip'
files=['release/adapter-contribution-template.md','release/second-sdk-experiment-template.json','docs/ecosystem-validation.md','docs/ecosystem-submission.md','docs/contributor-workflow.md','evaluations/validate_ecosystem_case.py','evidence/ecosystem-case.example.json','conformance/README.md']
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for rel in files:z.write(root/rel,rel)
print(out, out.stat().st_size)
