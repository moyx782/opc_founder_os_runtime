# GitHub Setup

```bash
git init
git add .
git commit -m "init opc founder os runtime"
git branch -M main
git remote add origin https://github.com/<your-name>/opc-founder-os-runtime.git
git push -u origin main
```

CI will run on push and pull request:

- install package
- ruff lint
- pytest
- smoke test
- package release zip
