# Antigravity Android 精选中文插件市场

面向 **Antigravity Android** 新用户的安全、开箱即用、全中文插件市场清单。

## 清单地址（App 直接添加）

```
https://raw.githubusercontent.com/Ikmjun/agyapp-marketplace/main/marketplace.json
```

## 收录原则
- **开箱即用**：优先收录无需自建 OAuth 凭据、在手机端实测可用的纯技能 / 免登录公开 MCP。
- **安全可信**：拒绝硬编码密钥与不明来源二进制；所有包由 GitHub Actions 自动构建并写入 SHA256，客户端严格校验。
- **轻量化**：每个技能包聚焦一个明确场景，避免一包几十个技能拖慢上下文。

## 已收录插件（v1.2.0 · 共 16 个）

### 免登录公开远程 MCP（实测 HTTP 200 可用）
- **Context7 最新官方文档（`context7`）**：`https://mcp.context7.com/mcp`，实时查询主流库最新官方文档。
- **DeepWiki 仓库问答（`deepwiki`）**：`https://mcp.deepwiki.com/mcp`，查询任意公开 GitHub 仓库的自动 Wiki 与架构。
- **实时天气查询（`public-weather`）**：`https://demo-weather.sidetrip.ai/mcp`，基于 Open-Meteo 查询全球城市天气与空气质量。

### 开发与安全技能包（Apache-2.0）
- **需求拆解与分步开发（`spec-plan-build`）**：明确需求、最小方案、分步实施与验证。
- **代码与配置安全审计（`security-audit`）**：密钥泄露、命令注入、路径穿越与权限检查。
- **代码审查与排查（`code-review`）**：根因定位、最小改动、线程安全与单测回归。
- **Git 协作助手（`git-helper`）**：diff 审查、提交信息起草、冲突排查与防密钥泄露。
- **Android Compose 开发助手（`android-compose`）**：滚动塌陷、弹窗作用域与异步避坑清单。

### 设计、写作、调研与实用技能包（Apache-2.0）
- **图表与架构图设计（`diagram-design`）**：窄屏友好、深浅色自适应的内联 HTML/SVG 图表。
- **UI 细节与规范审查（`ui-polish`）**：排版层次、截断、深浅色对比度与防误触。
- **中文去 AI 味润色（`humanizer-zh`）**：剔除模板套话与翻译腔，还原自然中文表达。
- **资料调研与引用写作（`research-writer`）**：提纲规划、多源核验与事实/推测标注。
- **文档与 PDF 精读提取（`doc-summarizer`）**：先看结构再用脚本提取，不撑爆上下文。
- **近期动态与资讯核查（`recent-trends`）**：核对发布日期、版本号与交叉印证。
- **手机实用助手（`phone-assistant`）**：查询设备状态、整理文件与常用控机引导。
- **第三方 MCP 接入指南（`mcp-guide`）**：通过「设置 → MCP 服务」安全接入第三方服务。

## 发布流程
修改 `plugins/` 后推送新 tag（如 `v1.2.1`），GitHub Actions 会自动打包 `.zip`、重算 SHA256、更新 `marketplace.json` 并发布 Release。
