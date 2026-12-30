---
name: deepwiki
description: 使用 DeepWiki 公开远程 MCP 查询任意公开 GitHub 仓库的架构文档与源码说明。
---

# DeepWiki 仓库问答

- 本插件通过免登录的 Streamable HTTP MCP 接入 `https://mcp.deepwiki.com/mcp`。
- 直接提供仓库名（如 `owner/repo`）即可让 Agent 读取 Wiki 结构或提问。
- 仅支持公开仓库，不会访问你的私有仓库或本地代码；不要在提问中粘贴私钥或令牌。
