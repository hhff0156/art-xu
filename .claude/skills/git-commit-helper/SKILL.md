---
name: git-commit-helper
description: Generate conventional commit messages from the staged git diff. 触发关键词:"写 commit message / 帮我写提交信息 / 生成 commit / 规范化提交" 或 "git commit / write commit message / conventional commit". 不适用:真正执行 push/开 PR(只生成信息);不改代码、不解决冲突。输出必须为规范化 commit(type 前缀 + ≤72 字 subject + 空行 + body + Co-Authored-By 尾注),严禁散文式整段说明。
allowed-tools: Bash, Read
---

# Git Commit Helper Skill

Generate conventional commit messages from your git diff.

## 不适用场景

- ❌ 实际执行 push 或开 PR
- ❌ 改动代码本身
- ❌ 解决 merge 冲突

## When I Activate

- ✅ `git commit` without message
- ✅ User asks "what should my commit message be?"
- ✅ Staged changes exist
- ✅ User mentions commit or conventional commits
- ✅ Before creating commits

## MUST(强制输出契约)

> 不可绕过的硬规则。违反任一条 = 失败,必须重写后再交付。

1. **首行**必须匹配 `^(feat|fix|docs|style|refactor|perf|test|build|ci|chore)(\(.+\))?: .+`,且长度 **≤72** 字符。
2. 首行之后必须空一行,再接 body。
3. body 解释 **WHY**(为何改 / 影响),不复述 HOW;可用 `-` 列点。
4. 必须以 **`Co-Authored-By: <name> <email>`** 尾注结尾(团队约定;有配置身份用配置值,否则保留占位提示用户替换)。
5. 首行**不得**以 `.` / `。` 结尾;type 后小写;祈使语气(add 而非 added)。
6. 输出**仅** commit message 本身——不得夹带解释性散文、markdown 包裹、"更新了……"式叙述段落。

### 唯一标准模板(照此产出,勿另堆多套格式)

```
<type>(<scope>): <≤72 字祈使 subject>

<为什么改 / 影响;可用 - 列点>

Co-Authored-By: <name> <email>
```

## What I Generate

### Conventional Commit Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style (formatting, no logic change)
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `test`: Test additions or fixes
- `build`: Build system changes
- `ci`: CI/CD changes
- `chore`: Maintenance tasks

## Examples

### Feature Addition

```bash
# You staged:
git add auth.service.ts login.component.tsx

# I analyze diff and suggest:
feat(auth): add JWT-based user authentication

- Implement login/logout functionality
- Add token management service
- Include auth guards for protected routes
- Add unit tests for auth service

Closes #42

Co-Authored-By: Claude <noreply@anthropic.com>
```

### Bug Fix

```bash
# You staged:
git add UserList.tsx

# I suggest:
fix(components): resolve memory leak in UserList

Fixed subscription not being cleaned up in useEffect,
causing memory leak when component unmounts.

Closes #156

Co-Authored-By: Claude <noreply@anthropic.com>
```

### Breaking Change

```bash
# You staged:
git add api/users.ts

# I suggest:
feat(api): update user API response format

Changed response structure to include metadata
for better pagination and filtering support.

BREAKING CHANGE: User API now returns { data, metadata }
instead of direct array. Update client code accordingly.
```

### Documentation Update

```bash
# You staged:
git add README.md docs/api.md

# I suggest:
docs: update API documentation with authentication examples

- Add authentication flow diagrams
- Include cURL examples for protected endpoints
- Document error responses
```

## 反例(禁止输出)

一次真实失败输出(field report 20260527-090000),**禁止**这样产出:

```
更新了 score_mcp.py 把 max_tokens 从 4000 提到 8000 因为 Gemini 这种推理模型会先消耗大量 reasoning token 导致返回的 JSON 被中途截断解析失败
```

错在:① 整段散文、无 ≤72 字 subject 行;② 无 type 前缀(应 `fix:`);③ 首行后无空行;④ 漏 `Co-Authored-By:` 尾注。正确写法见上方「MUST 唯一标准模板」,该场景标准答案见回归用例 `gch-001`。

## Analysis Process

### Step 1: Check Staged Changes
```bash
git diff --staged --name-only
git diff --staged
```

### Step 2: Categorize Changes
- New files → feat
- Modified files → fix, refactor, or feat
- Deleted files → chore or refactor
- Test files → test
- Documentation → docs

### Step 3: Analyze Content
- What was changed?
- Why was it changed?
- What's the impact?
- Are there breaking changes?

### Step 4: Generate Message

**Subject line:**
- **≤72 字符(硬上限);目标 ≤50**,超 72 必须重写(消除旧版 50/72 混淆:72 是硬上限,50 是建议)
- Imperative mood ("add" not "added")
- No period at end(首行不以 `.` 或 `。` 结尾)
- Lowercase after type

**Body:**
- Explain WHAT and WHY, not HOW
- Wrap at 72 characters
- Bullet points for multiple changes

**Footer:**
- Breaking changes: `BREAKING CHANGE: description`
- Issue references: `Closes #123`, `Fixes #456`
- **必含 `Co-Authored-By: <name> <email>` 尾注**(团队约定)

### Step 5: Self-Check(交付前逐项自检,任一不过则重写)

- [ ] 首行匹配 `^(feat|fix|docs|style|refactor|perf|test|build|ci|chore)(\(.+\))?: ` 且 ≤72 字
- [ ] 首行与 body 间有一个空行
- [ ] body 说明 WHY 而非仅复述 diff
- [ ] 结尾含 `Co-Authored-By:` 尾注
- [ ] 首行不以 `.` / `。` 结尾
- [ ] 输出只有 commit message,无散文式解释

## Message Components

### Type Selection

```yaml
feat: New functionality
  - New components, features, capabilities

fix: Bug fixes
  - Resolving issues, fixing bugs

refactor: Code improvements
  - No functional changes, better code structure

perf: Performance
  - Speed improvements, optimization

docs: Documentation
  - README, comments, guides

test: Testing
  - Adding or fixing tests

style: Formatting
  - Code style, linting, formatting

chore: Maintenance
  - Dependencies, build config, tooling
```

### Scope Selection

Common scopes:
- Component name: `feat(UserCard): ...`
- Module: `fix(auth): ...`
- Package: `chore(api): ...`
- Area: `docs(readme): ...`

### Subject Guidelines

✅ Good:
- `add user authentication`
- `fix memory leak in component`
- `update API documentation`

❌ Bad:
- `added user authentication` (past tense)
- `fixes bug` (too vague)
- `Update API docs.` (period at end)

## Advanced Examples

### Multiple Changes

```bash
# Multiple files in auth feature
feat(auth): implement complete authentication system

- Add JWT token generation and validation
- Implement password hashing with bcrypt
- Create login/logout API endpoints
- Add auth middleware for protected routes
- Include refresh token functionality

Closes #42, #43, #44
```

### Refactoring

```bash
# Code restructuring
refactor(api): extract database logic into repository pattern

Moved database queries from controllers to repository classes
for better separation of concerns and testability.

No functional changes or API modifications.
```

### Performance Improvement

```bash
# Optimization
perf(queries): optimize user data fetching

- Implement query batching to eliminate N+1 queries
- Add database indices on frequently queried columns
- Cache user profile data with 5-minute TTL

Performance improvement: 80ms → 12ms average response time
```

## Git Integration

### Pre-commit Hook

I work great with pre-commit hooks:

```bash
#!/bin/sh
# .git/hooks/prepare-commit-msg

# If no commit message provided, trigger skill
if [ -z "$2" ]; then
  # Skill suggests message based on staged changes
  echo "# Suggested commit message (edit as needed)" > "$1"
fi
```

### Amending Commits

```bash
# Poor initial message
git commit -m "fix stuff"

# Amend with better message
# I suggest improved message based on changes
git commit --amend
```

## Sandboxing Compatibility

**Works without sandboxing:** ✅ Yes
**Works with sandboxing:** ✅ Yes

**May need network access for:**
- Fetching issue details from GitHub API
- Checking if issue numbers are valid

**Sandbox config (optional):**
```json
{
  "network": {
    "allowedDomains": [
      "api.github.com"
    ]
  }
}
```

## Customization

### Custom Commit Types

Edit SKILL.md to add company-specific types:

```yaml
deploy: Deployment
migrate: Database migrations
hotfix: Production hotfixes
```

### Custom Scopes

Train the skill to recognize your project structure:

```yaml
Common scopes: auth, api, ui, database, admin, mobile
```

### Message Templates

Customize message format for your team:

```bash
# Standard format
feat(scope): subject

# Your custom format
[JIRA-123] feat(scope): subject
```

## Tips for Best Messages

1. **Be specific**: "fix login button" not "fix bug"
2. **Use imperative mood**: "add" not "added" or "adds"
3. **Include context**: Why this change was needed
4. **Reference issues**: Always include issue numbers
5. **Breaking changes**: Always flag in footer

## Common Patterns

### Frontend Changes
```
feat(ui): add responsive navigation menu
fix(components): resolve prop validation warning
style(css): update button hover effects
```

### Backend Changes
```
feat(api): add user pagination endpoint
fix(database): resolve connection pool exhaustion
perf(queries): add database indices for user lookups
```

### Infrastructure Changes
```
ci: add automated deployment pipeline
build: update dependencies to latest versions
chore(docker): optimize container image size
```

## Related Tools

- **code-reviewer skill**: Reviews code before commit
- **@docs-writer sub-agent**: Generates changelog from commits
- **/review command**: Pre-commit code review

## Integration

### With code-reviewer

```bash
# 1. Write code
# 2. code-reviewer flags issues
# 3. Fix issues
# 4. Stage changes
# 5. I generate commit message
git commit  # Uses my suggested message
```

### With /review Command

```bash
# 1. Make changes
/review --scope staged  # Review before commit
# 2. Address findings
# 3. Stage final changes
# 4. I generate commit message
git commit
```

## Learn More

- [Conventional Commits](https://www.conventionalcommits.org/)
- [Git Best Practices](../../standards/git-workflows/)
- [Customization Guide](../../TEMPLATES.md)
