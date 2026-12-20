# GitHub Flow 协作与 Commit 规范

## 一、分支管理

采用 **GitHub Flow**，以 `main` 作为主分支，通过功能分支完成开发。

| 分支 | 用途 |
|---|---|
| `main` | 主分支|
| `feature/<name>` | 新功能 |
| `fix/<name>` | Bug 修复 |
| `docs/<name>` | 文档编写与修改 |

命名示例：
- `feature/user-login`
- `feature/data-processing`
- `fix/input-error`
- `docs/update-readme`

## 二、协作流程

1. **领取任务**：明确各成员的开发任务，避免工作重复。
2. **创建分支**：从最新的 `main` 创建个人分支。
3. **本地开发**：在自己的分支上修改代码，及时提交 Commit。
4. **同步代码**：开发前及时拉取最新的 `main`，必要时解决冲突。
5. **提交 PR**：功能完成后，向 `main` 提交 Pull Request。
6. **代码审查**：由其他成员检查代码，确认功能正确、没有明显问题。
7. **合并代码**：审查通过后合并 PR，必要时删除已完成的功能分支。

*注：对于少量更新，可以直接推送到`main`，但也应规范地命名 Commit。*

**基本约束：**
- 原则上禁止直接向 `main` 推送大量功能性代码。
- 不要将未经测试或尚未完成的功能合并到 `main`。
- 每个 PR 尽量只包含一项相对独立的任务。
- 提交前检查修改内容，避免提交临时文件、编译产物及个人配置文件。

## 三、Commit 命名规范

采用 Conventional Commits 格式：

```text
<type>(<scope>): <description>
```

其中：
- `type`：提交类型，说明修改性质。
- `scope`：影响范围，可选，说明涉及的模块。
- `description`：简要描述本次修改。

### 1. 常用 type

| Type | 含义 | 示例 |
|---|---|---|
| `feat` | 新增功能 | `feat(login): add user login` |
| `fix` | 修复错误 | `fix(parser): handle empty input` |
| `docs` | 文档修改 | `docs: update README` |
| `refactor` | 代码重构 | `refactor(core): simplify logic` |
| `test` | 测试相关 | `test: add unit tests` |
| `style` | 代码格式调整 | `style: format source code` |
| `chore` | 配置或杂项 | `chore: update gitignore` |

### 2. 命名要求

- 使用英文描述，简明扼要。
- 描述应以动词开头，例如 `add`、`fix`、`update`、`remove`。
- 每次 Commit 尽量只包含一个明确的修改目的。
- 避免使用 `update`、`test`、`修改了一下` 等含义不明确的信息。

### 3. 示例

```text
feat(matrix): implement matrix multiplication
fix(input): handle invalid input
docs: add project introduction
refactor(sort): simplify sorting algorithm
test: add boundary case tests
```

## 四、合并策略

使用 **Squash Merge**：

将一个 PR 中的多个开发 Commit 合并为主分支上的一个 Commit，使 `main` 的历史记录保持简洁。

合并时应使用符合上述命名规范的提交信息。

---
