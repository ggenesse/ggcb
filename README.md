# GGCB – Genesse Contextual Bio

Local-first genealogy tools integrating with GRAMPS to generate contextual biographies
and maintain an audit-grade archive (provenance notes + SHA256 checksums).

## 🚀 Quick start

Install (editable):
```bash
pip install -e .

Available Commands:

ggcb load --input <file>
ggcb analyze --master <graph.json> --imported <graph.json> --output diff.json
ggcb export --diff diff.json
ggcb gramps --input <file.gramps>
ggcb merge --input <file.gramps> --merge <merge_plan.json>
ggcb verify --input <file.gramps>

Integrity Pipeline:

load → analyze → export → merge → verify → audit

Project Links

Changelog: changelog.md
Maintainer:  Gerard Genesse


Save and exit:
- **Ctrl + O**, then **Enter**
- **Ctrl + X**

---

### ✅ Step 2 — Commit and push the README
```bash
git add README.md
git commit -m "Add project README"
git push





