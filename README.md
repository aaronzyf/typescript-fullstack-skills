# Development Standards

一套用于约束开发过程、代码风格、架构设计和项目组织方式的 Codex skills。

A set of Codex skills for guiding development practices, code style, architecture, and project organization.

## Overview

本项目采用分层设计：通用规范作为基础，前端和后端规范按项目类型叠加使用。规范内容来自持续整理的个人开发习惯，并会随着实际使用继续演进。

This project uses a layered structure: general standards provide the foundation, while frontend and backend standards are applied according to the project type. The rules are based on continuously collected development preferences and may evolve through future use.

## Skills

### `development-standards`

通用开发规范，涵盖：

- TypeScript 优先和 workspace 项目组织
- 项目开始时确认用户身份并按身份决定提问范围
- 需求文档和必要的流程图
- 前后端共享类型与泛型设计
- 严格类型安全和 schema 校验
- 可替换基础能力与环境 API 的抽象
- 模块导出分组
- 发现复用模式后的及时重构
- 函数级注释与双版本文档
- 自动生成可扩展代码的索引
- 从零创建项目时规划代码、文档和素材目录
- 创建项目时询问版本库包含代码还是整个项目
- 创建项目时询问包管理器并初始化 Git
- 工作日志和项目说明在提交前更新
- Git 提交和 Agent 协作约定
- 提供选项时优先推荐用户本机已安装的选项
- 业务逻辑不清晰时先持续追问
- 不确定时先询问用户

General development standards covering:

- TypeScript-first development and workspace organization
- Identify the user and scope questions by role
- Requirements documents and necessary flowcharts
- Shared frontend/backend types and generic design
- Strict type safety and schema validation
- Abstractions for replaceable infrastructure and environment APIs
- Grouped module exports
- Timely refactoring when reusable patterns emerge
- Function-level comments and two documentation versions
- Generated indexes for extensible code
- Plan code, documentation, and assets directories for new projects
- Ask whether the repository should contain the code or the entire project
- Asking for a package manager and initializing Git for new projects
- Update work logs and project documentation before commits
- Git commits and agent collaboration
- Prioritizing options already installed on the user's machine
- Keep asking until business logic is clear
- Asking the user before making uncertain decisions

### `frontend-development-standards`

前端项目规范，涵盖：

- UI 组件和业务组件的职责分离
- 组件父子关系和复用设计
- CSS in JS 与组件样式共置
- 异步请求状态抽象
- Context Provider 聚合
- Design System 先行，并提供两个示例页面供用户确认
- Light Mode 和 Dark Mode
- 多语言需求先询问用户
- C 端和内部产品的渲染策略

Frontend standards covering:

- Separation of UI and business components
- Parent-child component design and reuse
- Co-located component styles with CSS in JS
- Abstraction of repeated async request state
- Context Provider composition
- Design System before full UI design, with two example pages for user confirmation
- Light Mode and Dark Mode
- Asking about multilingual support
- Rendering strategies for consumer-facing and internal products

### `backend-development-standards`

后端项目规范，涵盖：

- 可水平扩展的单体应用
- 各层级解耦
- 后端类型设计中的复用和重构
- 中间件建议交由用户裁决

Backend standards covering:

- Horizontally scalable monoliths
- Decoupled layers
- Reuse and refactoring in backend type design
- User review before adopting middleware

## Usage

将 `development-standards` 作为基础 skill 使用；如果项目包含前端或后端工作，同时加载对应的专属 skill。

Use `development-standards` as the base skill. When working on frontend or backend code, also apply the corresponding specialized skill.

```text
General project:
  development-standards

Frontend project:
  development-standards
  frontend-development-standards

Backend project:
  development-standards
  backend-development-standards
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
└── backend-development-standards/
    ├── SKILL.md
    └── agents/openai.yaml
```

## Language

Skill 文件本身使用英文编写，README 提供中英文双语说明。

The skill files are written in English, while this README provides bilingual documentation.
