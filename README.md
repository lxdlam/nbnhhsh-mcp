# 「能不能好好说话？」MCP 服务器

能给你的 LLM 提供直接查询[能不能好好说话](https://github.com/itorr/nbnhhsh)数据库的能力。

为什么要做这个东西？因为在一些翻译场景下，LLM 能提供更好的 context 支持，能选择更准确的释义项。

## 安装和体验

你可以在任意支持 Remote MCP 的客户端（比如 Claude Desktop 或者 ChatGPT 网页版）引入：

```text
https://nbnhhsh.fastmcp.app/mcp
```

快速体验。

如果需要本地安装，克隆这个项目，确保你有 `uv`，然后在你的工具添加类似于如下配置：

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "uv",
      "args": [
        "run",
        "/path/to/this/repo/main.py"
      ]
    }
  }
}
```

记得把上面的路径换了。

## 开发

代码很简单，10min 能读完。实在不行你也可以 Vibe 一下。