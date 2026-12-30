# Antigravity Android 精选中文插件市场

面向 **Antigravity Android** 新用户的安全、开箱即用、全中文插件市场清单。

## 清单地址（App 直接添加）

```
https://raw.githubusercontent.com/Ikmjun/agyapp-marketplace/main/marketplace.json
```

## 收录原则
- **开箱即用**：优先收录无需自建 OAuth 凭据、在手机端实测可用的纯技能 / 免登录公开 MCP。
- **安全可信**：拒绝硬编码密钥与不明来源二进制；所有包通过脚本与 GitHub Actions 自动构建并写入 SHA256，客户端严格校验。
- **轻量化**：每个技能包只聚焦一个明确场景，避免一包几十个技能拖慢上下文。

## 已收录插件（v1.1.0 · 共 9 个）

### 免登录公开远程 MCP（实测 HTTP 200 可用）
- **DeepWiki 仓库问答（`deepwiki`）**：`https://mcp.deepwiki.com/mcp`，查询任意公开 GitHub 仓库的自动 Wiki 与架构。
- **实时天气查询（`public-weather`）**：`https://demo-weather.sidetrip.ai/mcp`，基于 Open-Meteo 查询全球城市天气与空气质量。

### 精选中文技能包（Apache-2.0）
- **手机实用助手（`phone-assistant`）**：查询设备状态、整理文件与常用控机引导。
- **Git 协作助手（`git-helper`）**：diff 审查、提交信息起草、冲突排查与防密钥泄露检查。
- **第三方 MCP 接入指南（`mcp-guide`）**：指导通过「设置 → MCP 服务」安全接入第三方服务。
- **图表与架构图设计（`diagram-design`）**：干净、窄屏友好的内联 HTML/SVG 图表与流程图规范。
- **UI 细节与规范审查（`ui-polish`）**：排查信息层级、截断、深浅色对比度与防误触。
- **代码审查与排查（`code-review`）**：根因定位、最小改动、线程安全与单测验证。
- **Android Compose 开发助手（`android-compose`）**：Compose 布局防塌陷、弹窗作用域与异步避坑清单。

## 投稿 / 更新
1. 在 `plugins/<插件名>/` 下新增 `plugin.json` 与 `skills/`（或 `mcp_config.json`）。
2. 提交 PR；合并后推送新 tag（如 `v1.1.1`），GitHub Actions 会自动打包 `.zip`、重算 SHA256、更新 `marketplace.json` 并发布 Release。
