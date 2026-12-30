# Antigravity Android 精选中文插件市场

面向 **Antigravity Android** 新用户的安全、开箱即用、全中文插件市场清单。

## 清单地址（App 直接添加）

```
https://raw.githubusercontent.com/Ikmjun/agyapp-marketplace/main/marketplace.json
```

## 收录原则
- **开箱即用**：优先收录无需自建 OAuth 凭据、在手机端实测可用的纯技能 / 安全工具 / 开源 MCP 配置。
- **安全可信**：拒绝硬编码密钥与不明来源二进制；所有包通过 GitHub Actions 自动构建并写入 SHA256，客户端严格校验。
- **许可证透明**：优先收录 Apache-2.0 / MIT / BSD 等宽松开源协议插件。

## 已收录插件（v1.0.0）
- **手机实用助手（`phone-assistant`）**：查询设备状态、整理文件与常用控机引导。
- **Git 协作助手（`git-helper`）**：diff 审查、提交信息起草、冲突排查与防密钥泄露检查。
- **第三方 MCP 接入指南（`mcp-guide`）**：指导通过「设置 → MCP 服务」安全接入第三方服务。

## 投稿 / 新增插件
1. 在 `plugins/<插件名>/` 下新增 `plugin.json` 与 `skills/`（或 `mcp_config.json`）。
2. 提交 PR；维护者审核合并后推送新 tag（如 `v1.0.1`），GitHub Actions 会自动打包 `.zip`、计算 SHA256、更新 `marketplace.json` 并发布 Release。
