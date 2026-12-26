# Publishing to GitHub

## Local preparation

```bash
git init
git add .
git commit -m "feat: initial academic document swarm plugin"
git branch -M main
```

## With GitHub CLI

```bash
gh auth status
gh repo create academic-document-swarm --public --source=. --remote=origin --push
```

## Without GitHub CLI

1. Create an empty public repository named `academic-document-swarm` on GitHub.
2. Add the remote:

```bash
git remote add origin https://github.com/<USER>/academic-document-swarm.git
git push -u origin main
```

Use an authenticated Git credential helper or sign in through the browser. Do not paste passwords or personal access tokens into chat or commit them to the repository.

## Release checklist

- [ ] `validate_repo.py` passes.
- [ ] `plugin.json` name/version/description are correct.
- [ ] README explains installation and workflow.
- [ ] No private documents, personal data, or API keys are committed.
- [ ] License is present.
- [ ] GitHub Actions passes.
