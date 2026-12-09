# Development Standards

一套用于约束开发过程、代码风格、架构设计和项目组织方式的 Codex skills，面向 TypeScript 全栈项目。

A set of Codex skills for guiding development practices, code style, architecture, and project organization, targeting TypeScript full-stack projects.

## Overview

本项目采用分层设计：通用规范作为基础，其余规范沿两条轴叠加——按项目类型（前端、后端）和按生命周期阶段（测试、交付）。规范内容来自持续整理的个人开发习惯，并会随着实际使用继续演进。

This project uses a layered structure: general standards provide the foundation, and the remaining standards are applied along two axes, by project type (frontend, backend) and by lifecycle stage (testing, delivery). The rules are based on continuously collected development preferences and may evolve through future use.

## Scope

这套规范适用的场景：

- 前端和后端都用 TypeScript，共享类型可以直接传递，不跨语言
- 一个人，或者一两个人加若干 agent 协作；没有评审委员会、发布窗口和值班轮岗
- 从零新建项目，或者改造一个已有的仓库
- 用 Git 管理，本地能执行命令
- 发布目标是单机或平台托管的环境，不依赖专职运维

它不覆盖：

- 非 TypeScript 的技术栈（Go、Rust、Python 等），这些语言各自的约定不在这个体系里
- 多人团队的流程合规：代码评审制度、发布火车、SLO 与值班
- 非 TypeScript 的原生工程：Swift、Kotlin、Rust 桌面端、嵌入式
- 大型遗留系统的渐进式迁移策略

This set of standards applies when:

- The frontend and the backend are both TypeScript, so shared types pass between them without a language boundary
- One or two people work alongside several agents; there is no review board, release train, or on-call rotation
- The project starts from scratch or reworks an existing repository
- Git is the version control and commands run locally
- Releases go to a single machine or a managed platform, without dedicated operations staff

It does not cover:

- Non-TypeScript stacks such as Go, Rust, or Python, whose conventions sit outside this system
- Multi-person process compliance: review boards, release trains, SLOs, and on-call
- Native projects outside TypeScript: Swift, Kotlin, Rust desktop, embedded
- Progressive migration strategy for a large legacy codebase

## Skills

### `development-standards`

通用开发规范，涵盖：

- TypeScript 全栈为前提，出现第二个可独立构建或部署的包即转 workspace
- 格式交给 Prettier、检查交给 ESLint，不在散文里约定风格
- 提交前对暂存文件自动格式化，ESLint 纳入统一验证命令
- 项目启动时确认用户身份，新手和专业走两条提问路径
- 启动最多两轮提问：首轮通用，次轮只针对专业用户；能读取的不问
- 需求文档和必要的流程图
- 前后端共享类型与泛型设计
- 严格类型安全和 schema 校验
- 错误不许被吞掉，日志用结构化字段
- 可替换基础能力与环境 API 的抽象
- 模块导出分组
- 发现复用模式后的及时重构
- 每个函数都有注释，API 文档由注释生成，不手写
- 函数行为变了，同一次改动里重写注释并重新生成文档
- 固定取值集合用 as const 对象加联合类型，不用 enum
- 一份 README 同时服务人和 agent，不维护双版本文档
- 扩展实现按目录生成索引，共享代码不对类型分支
- 从零创建项目时规划代码、文档和素材目录，布局先服从框架约定
- 创建项目时询问版本库包含代码还是整个项目
- 新建项目时初始化 Git，包管理器优先检测
- 工作日志和项目说明在 push、开 PR、合并前更新
- Git 提交和 Agent 协作约定
- 提供选项时优先推荐用户本机已安装的选项
- 业务逻辑不清晰时持续追问，直到剩下的未知都可逆
- 只对超出默认范围的不确定项询问用户

General development standards covering:

- TypeScript full-stack as the premise, switching to a workspace once a second independently buildable or deployable package appears
- Formatting owned by Prettier and lint rules by ESLint, not restated in prose
- Staged files formatted automatically before each commit, with ESLint inside the verification command
- Identify the user at kickoff, with separate question paths for beginners and professionals
- At most two kickoff rounds: one universal, one conditional on a professional role, with inspection before asking
- Requirements documents and necessary flowcharts
- Shared frontend/backend types and generic design
- Strict type safety and schema validation
- Errors that are never swallowed, with structured log fields
- Abstractions for replaceable infrastructure and environment APIs
- Grouped module exports
- Timely refactoring when reusable patterns emerge
- A comment on every function, with API documentation generated from those comments
- Behavior changes rewrite the comment and regenerate the documentation in the same change
- Fixed value sets defined as `as const` objects with union types, not enums
- A single README serving both humans and agents, with no separate AI version
- Extension points indexed from a directory, with shared code never branching on the implementation type
- Plan code, documentation, and assets directories for new projects, with framework layout taking precedence
- Ask whether the repository should contain the code or the entire project
- Initialize Git for new projects and inspect the package manager
- Update work logs and documentation before a push, a pull request, or a merge
- Git commits and agent collaboration
- Prioritizing options already installed on the user's machine
- Keep asking until business logic is clear or the remaining unknowns are reversible
- Asking only for decisions outside the stated defaults

### `frontend-development-standards`

前端项目规范，涵盖：

- UI 组件和业务组件的职责分离
- 组件父子关系和复用设计
- CSS in JS 与组件样式共置
- 可访问性：真实交互元素、标签、键盘可达、可见焦点
- 异步请求状态抽象
- Context Provider 聚合
- Design System 先行：语义 token 层同时定义 Light/Dark 两套取值
- 提供两个示例页覆盖双主题：专业用户确认后继续，新手展示后默认继续
- Light Mode 和 Dark Mode 必须都做，不做事后补加
- 多语言需求先询问用户
- C 端和内部产品的渲染策略

Frontend standards covering:

- Separation of UI and business components
- Parent-child component design and reuse
- Co-located component styles with CSS in JS
- Accessibility: real interactive elements, labels, keyboard reach, visible focus
- Abstraction of repeated async request state
- Context Provider composition
- Design System first: semantic tokens defined for both Light and Dark modes
- Two example pages covering both modes: confirmation blocks the professional path, while the beginner path continues unless the user objects
- Light Mode and Dark Mode are both required, never added after the fact
- Asking about multilingual support
- Rendering strategies for consumer-facing and internal products

### `backend-development-standards`

后端项目规范，涵盖：

- 可水平扩展的单体应用
- 各层级解耦
- 权限在服务端逐个端点判定，身份取自会话，默认拒绝
- 对外标识不可推测，自增主键只作内部使用
- 后端类型设计中的复用和重构
- 中间件建议交由用户裁决

Backend standards covering:

- Horizontally scalable monoliths
- Decoupled layers
- Server-side permission checks on every endpoint, identity from the session, denying by default
- Unguessable public identifiers, with sequential keys kept internal
- Reuse and refactoring in backend type design
- User review before adopting middleware

### `testing-standards`

测试规范，涵盖：

- 测试必须先被观察到失败才算成立
- 按边界测试：外部输入、持久化、第三方适配层
- 只在抽象层 mock
- 修缺陷先写复现测试，并先在旧代码上失败
- 需求验收标准与测试一一对应
- 覆盖率只作排查工具，不作发布门槛
- 面向 agent 的四条禁令
- 唯一的验证入口命令

Testing standards covering:

- A test counts only after it has been observed to fail
- Boundary coverage: external input, persistence, third-party adapters
- Mocking only at the abstraction layer
- Reproduce a defect in a test before fixing it
- Acceptance criteria mapped one-to-one to tests
- Coverage as a diagnostic, not a release gate
- Four restrictions on agent behavior
- A single verification entry command

### `deployment-standards`

交付规范，涵盖：

- CI 只跑同一条验证命令
- 锁文件提交入库，依赖审计进 CI
- `main` 永远可部署
- local、preview、production 三档环境
- 迁移一律向后兼容，不停机
- 回滚必须是一条命令，并在发布前演练过
- 上线只从打过 tag 的提交部署，tag 即线上版本的存档
- 版本号与 changelog 从提交信息生成
- 上线前必备的错误上报、业务日志和健康检查

Deployment standards covering:

- CI running the same single verification command
- A committed lockfile and a dependency audit in CI
- A `main` branch that is always deployable
- local, preview, and production environments
- Backward-compatible migrations without downtime
- A single-command rollback, exercised before the release
- Production deploys only from tagged commits, with the tag acting as the archive of what is live
- Version numbers and changelogs generated from commits
- Error reporting, business logging, and a health endpoint before launch

## Usage

将 `development-standards` 作为基础 skill 使用；其余 skill 按项目类型和生命周期阶段叠加加载。

Use `development-standards` as the base skill, then load additional skills by project type and lifecycle stage.

```text
Base, always loaded:
  development-standards

By project type:
  frontend-development-standards
  backend-development-standards

By lifecycle stage:
  testing-standards
  deployment-standards
```

## Project Structure

```text
skills/
├── development-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── frontend-development-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── backend-development-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── testing-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
└── deployment-standards/
    ├── SKILL.md
    └── agents/openai.yaml
```

## Installation

Codex 从 `~/.codex/skills` 加载 skill。把五个目录都装进去，然后重启会话，新 skill 才会被发现。

Codex loads skills from `~/.codex/skills`. Install all five directories there, then restart the agent session so the new skills are discovered.

```sh
mkdir -p ~/.codex/skills
for s in "$PWD"/skills/*; do
  ln -sfn "$s" ~/.codex/skills/"$(basename "$s")"
done
```

符号链接让安装副本与仓库始终一致，改完即生效，不用再手动同步。不接受符号链接的话就复制目录，并在每次改动后重新复制。

A symbolic link keeps the installed copy identical to this repository, so an edit here takes effect without copying again. If links are not acceptable, copy the directories and re-copy after every change.

## Validation

`python3 scripts/validate_skills.py` 检查 frontmatter、`agents/openai.yaml`、skill 之间的相对链接，以及 README 是否覆盖每个 skill。CI 在每次 push 和 pull request 时运行它。

`python3 scripts/validate_skills.py` checks frontmatter, the companion `agents/openai.yaml`, relative links between skills, and whether the README mentions every skill. CI runs it on every push and pull request.

## License

MIT © 2026 aaronzyf. See [LICENSE](LICENSE).

## Language

Skill 文件本身使用英文编写，README 提供中英文双语说明。

The skill files are written in English, while this README provides bilingual documentation.
