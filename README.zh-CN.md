# TypeScript 全栈开发规范

[English](README.md) | **简体中文**

一套面向 TypeScript 全栈项目的 agent skills，用于约束开发过程、代码风格、架构设计和项目组织方式。每个 skill 就是一个带 `SKILL.md` 的目录，任何从目录加载 skill 的宿主都能用；Codex 只是其中之一，不是前提。

## 概览

本项目采用分层设计：通用规范作为基础，其余规范沿三条轴叠加——按项目类型（前端、后端）、按生命周期阶段（测试、交付）和按视觉方向。规范内容来自持续整理的个人开发习惯，并会随着实际使用继续演进。

## 适用范围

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

## 技能

### `development-standards`

通用开发规范，涵盖：

- TypeScript 全栈为前提，出现第二个可独立构建或部署的包即转 workspace
- 只保留一个与 UI 无关的共享包，装数据结构和纯函数，对 browser、native、node 三端中立；UI 组件和设计令牌留在各应用内
- 格式交给 Prettier、检查交给 ESLint，不在散文里约定风格
- 格式化作为验证命令的第一步，提交钩子只检查不改写，ESLint 纳入同一条命令
- 项目启动时确认用户身份，新手和专业走两条提问路径
- 启动最多两轮提问：首轮通用，次轮只针对专业用户；能读取的不问
- 第一个功能前先落架构骨架：响应信封、错误目录、校验入口、存储抽象、数据库命名、生成的模块骨架
- 需求文档和必要的流程图
- 前后端共享类型与泛型设计
- 严格类型安全和 schema 校验
- 错误不许被吞掉，日志用结构化字段
- 错误带稳定码和类型化参数，文案由消费方按码解析，不匹配文案字符串
- 可替换基础能力与环境 API 的抽象
- 模块导出分组
- 发现复用模式后的及时重构
- 每个函数都有注释，API 文档由注释生成，不手写
- 函数行为变了，同一次改动里重写注释并重新生成文档
- 固定取值集合用 as const 对象加联合类型，不用 enum
- 一份 README 同时服务人和 agent，不维护 AI 读版；翻译文件只重复同样的章节
- 扩展实现按目录生成索引，共享代码不对类型分支
- 从零创建项目时规划代码、文档和素材目录，布局先服从框架约定
- 生成器优先：有标准形状的东西用工具生成，挑最小的生成器、非交互执行，产物仍需审查
- 创建项目时询问版本库包含代码还是整个项目
- 新建项目时初始化 Git，包管理器优先检测
- 工作日志和项目说明在 push、开 PR、合并前更新
- Git 提交按意图划分、可单独回退；验证变绿即一个提交点
- 提供选项时优先推荐用户本机已安装的选项
- 业务逻辑不清晰时持续追问，直到剩下的未知都可逆
- 只对超出默认范围的不确定项询问用户

### `frontend-development-standards`

前端项目规范，涵盖：

- UI 组件和业务组件的职责分离
- 一个页面一个文件夹，入口组件只做组装，变长后拆到页面内的组件
- 组件父子关系和复用设计
- CSS in JS 与组件样式共置
- 可访问性：真实交互元素、标签、键盘可达、可见焦点
- 错误文案按码从界面语言包取，不匹配 message 文本
- 异步请求状态抽象
- Context Provider 聚合
- Design System 先行：语义 token 层同时定义 Light/Dark 两套取值
- Design System 做成应用内真实页面：基础令牌、每个组件的状态矩阵、两个 mock 数据示例页；token 只在一个模块定义、只走一条发布通道，规格见 `references/ui-design.md`
- Light Mode 和 Dark Mode 必须都做，不做事后补加
- 多语言需求先询问用户
- C 端和内部产品的渲染策略

### `backend-development-standards`

后端项目规范，涵盖：

- 可水平扩展的单体应用
- 新建模块和资源用框架生成器，不手工拼文件
- 错误码目录只存码、状态和参数，业务错误与程序错误分开
- 密码只存每用户独立加盐的 Argon2id 或 bcrypt 哈希，不用快速摘要，测试要证明同一密码两次哈希结果不同
- 数据库表名、列名一律 `snake_case`，由代码里的 camelCase 确定性推导
- 各层级解耦
- 权限在服务端逐个端点判定，身份取自会话，默认拒绝
- 对外标识不可推测，自增主键只作内部使用
- 测试涉及的查询核对真实执行计划，索引列上的全表扫描按缺陷处理
- 后端类型设计中的复用和重构
- 中间件建议交由用户裁决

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

### `ui-design-standards`

视觉方向规范，涵盖：

- 先定方向的顺序：产品类型与使用姿态、密度、风格家族、配色、字体、动效
- 需求冲突时的优先级阶梯，可访问性、触控、性能排在风格之前
- 每个视觉选择都要给证据：服务什么产品类型、满足什么约束、拒绝了哪个默认做法
- 评审硬线：两种模式下正文对比度 4.5:1、点击区 44px、尊重 reduced-motion、不用 emoji 当图标
- 十二个按产品类型的起步方向，是候选而不是规则
- 项目自己的设计系统和令牌优先于任何候选，原始 hex 不进组件
- 配色由一个主色、一条中性色阶和状态色构成，另给密度档位与字体阶数
- 内置 ui-ux-pro-max 数据集的离线快照与检索脚本，按 commit 固定、整体刷新，只作证据，不作第二套规则

## 使用方式

将 `development-standards` 作为基础 skill 使用；其余 skill 按项目类型和生命周期阶段叠加加载。

```text
基础，始终加载：
  development-standards

按项目类型：
  frontend-development-standards
  backend-development-standards

按生命周期阶段：
  testing-standards
  deployment-standards

按视觉方向：
  ui-design-standards
```

## 项目结构

```text
skills/
├── development-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── frontend-development-standards/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/ui-design.md
├── backend-development-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── testing-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
├── deployment-standards/
│   ├── SKILL.md
│   └── agents/openai.yaml
└── ui-design-standards/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/visual-direction.md
    └── vendor/
        ├── data/
        ├── scripts/
        ├── LICENSE
        └── SOURCE.md
```

## 安装

把六个目录装进你所用的 agent 的 skill 目录。Codex 读的是 `~/.codex/skills`；其他宿主各有自己的路径，指向本仓库的 `skills/` 即可。装完重启会话，新 skill 才会被发现。

```sh
SKILLS_DIR=${SKILLS_DIR:-~/.codex/skills}
mkdir -p "$SKILLS_DIR"
for s in "$PWD"/skills/*; do
  ln -sfn "$s" "$SKILLS_DIR/$(basename "$s")"
done
```

符号链接让安装副本与仓库始终一致，改完即生效，不用再手动同步。不接受符号链接的话就复制目录，并在每次改动后重新复制。

## 校验

`python3 scripts/validate_skills.py` 检查 frontmatter、`agents/openai.yaml`、skill 之间的相对链接、README 的语言互链，以及两份 README 是否都覆盖了每个 skill。CI 在每次 push 和 pull request 时运行它。

## 许可

MIT © 2026 aaronzyf。见 [LICENSE](LICENSE)。

## 语言

Skill 文件本身使用英文编写。文档提供英文和简体中文两版，两份文件保持相同的章节结构。

---

由 Aaron 维护 — https://www.aaronzyf.com
