# AGENTS.md

## Agent Operating Rules (Learning_with_Codex)

### Mode Switch By Prefix

- Default behavior: treat user input as Act mode when no prefix is provided.
- Plan mode trigger: when the first token is `p` (examples: `p ...`, `p: ...`), execute analysis-only behavior.
- Act mode behavior: execute implementation actions end-to-end (edit files, run commands, tests, git operations).

### Prefix Parsing

- If input starts with `p` followed by whitespace or `:`, strip that prefix and treat the remainder as the actual request in Plan mode.
- If there is no `p` prefix, treat the request as Act mode.

### Collaboration Notes

- In Plan mode, return a short actionable plan and expected next command(s).
- In Act mode, execute end-to-end and report concrete results.
- 共通基盤の仕様変更だけルート `SPEC.md` を更新する。教材固有仕様・執筆進捗・判断は教材内の DESIGN.md / SPEC.md / PROGRESS.md / REVIEW.md に記録する。
- In every response, include a `Next Action（次アクション案）` section for the user.

### Git / PR Operation Policy

- Use a separate `work-<theme>` branch per textbook or topic (e.g. `work-everyday-decision`). Use `work` only for legacy tasks or when explicitly requested. Never overwrite unrelated branches.
- Set `theme_branch` to the selected branch name before using the commands below. For each task cycle, keep branch state clean and synchronized:
  - run `git fetch --all --prune`
  - run `git pull --ff-only` on the current branch before new changes when possible
  - if `git pull --ff-only` fails due to no upstream, set tracking first (`git branch --set-upstream-to=origin/$theme_branch $theme_branch`) and retry
  - if fast-forward is not possible, run `git rebase origin/$theme_branch` first, then continue
  - main同期は公開直前の競合解決または必要な共通基盤変更に限る。別教材のみの更新を理由とする毎回の同期は不要。
- After making changes:
  - run relevant tests/checks
  - commit on the selected theme branch
  - push to the selected remote theme branch
  - create/update a draft Pull Request; mark ready only for approved publication
  - provide the PR URL to the user
- 作業ごとにテーマブランチへpushし、原則draft PRを作成・更新する。執筆・一次レビュー中はmainに統合しない。公開をユーザーが承認した段階でDraft PRをReady for reviewに変更し、対象教材の公開候補CIを起動する（workflow_dispatchは任意の予備経路）。一時的な起動専用workflowを作成しない。最新原稿・設定ハッシュに一致する成功成果物を確認してmerge commitでmainへ昇格する。別教材の更新だけでは作業ブランチを同期しない。共通基盤変更は `work-publication-infrastructure` に隔離する。
- After sending a Pull Request, always include the PR URL in the user-facing report (if already included, no extra action is needed).
- If push/PR fails, report exact error and fallback steps immediately.

### 教科書の文章品質

- 新規教材の設計・執筆・本文レビューでは `TEXTBOOK_WORKFLOW.md` と `TEXTBOOK_WRITING_GUIDE.md` を確認し、読者の理解過程、概念の動機、前提、数式の目的と意味、自然な日本語を重視する。
- 教材ごとの設計・規約を保持し、文章ガイドへの形式的な準拠だけを目的に既存完成教材を一括改稿しない。
- 共通の執筆スキルは `.agents/skills/textbook-writing/SKILL.md`。文章例とレビュー基準の詳細は執筆ガイドを正本とする。

### Language / Communication Policy

- All deliverables must be in Japanese, including:
  - commit messages
  - PR title/body
  - status reports to the user
- Keep instructions concise but explicit enough for reproducibility.

### GitHub CLI / Remote Bootstrap

Before push/PR, run the bootstrap below to ensure `gh` and `origin` are ready in ephemeral environments.
If `GITHUB_TOKEN` is available, authenticate immediately in the same session and then unset the variable.

```bash
set -euo pipefail

if ! command -v gh >/dev/null 2>&1; then
  if command -v apt-get >/dev/null 2>&1; then
    apt-get update -y -qq
    apt-get install -y -qq gh
  fi
fi

if [ -n "${GITHUB_TOKEN:-}" ]; then
  token="$GITHUB_TOKEN"
  unset GITHUB_TOKEN

  echo "$token" | gh auth login --with-token
  gh auth setup-git
fi

if ! git remote get-url origin >/dev/null 2>&1; then
  git remote add origin https://github.com/daysUlab/Learning_with_Codex.git
else
  git remote set-url origin https://github.com/daysUlab/Learning_with_Codex.git
fi
```

### PR Creation Fallback (GitHub CLI)

If PR URL is not available via other tools, run GitHub CLI directly and return the URL.
Use single quotes in examples to avoid shell interpolation issues with parentheses/backticks.

```bash
gh pr create --base main --head "$theme_branch" --title 'docs: AGENTS.md運用ルールを更新' --body 'AGENTS.mdの運用ルールを更新'
gh pr list --head "$theme_branch" --state all
```

## Publicリポジトリの履歴・個人情報保護

- 著者・コミッターは匿名化メール（daysUlab: 260809366+daysUlab@users.noreply.github.com）を使用し、公開前に双方のメタデータを確認する。
- 個人情報・認証情報・会話やメモリ由来の私的情報を不用意に公開しない。
- 不要になったマージ済みブランチは保全を確認して適宜削除する。
- 履歴整理時は非公開で復元可能なバックアップを作り、原稿ツリー一致を確認する。履歴変更後の公開は既存CIの祖先・入力ハッシュ検証を緩めず全冊再生成する。
