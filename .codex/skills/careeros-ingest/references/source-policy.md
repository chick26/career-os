# Source and page-reading policy

## Evidence boundary

- Gmail：保存 message reference、接收时间、明确职位事实和必要的短摘要；不保存完整邮件。
- 公开职位页：保存完整可见 JD、抓取时间和 canonical URL。
- 投递前复核：重新读取精确页面并与已有 Snapshot 比较；不证明页面之后仍有效。

## Agent chooses the observation tool

不要按来源平台写固定路由。

- 静态、公开、无需会话的页面：优先使用直接网页读取或 `curl`。
- JavaScript 渲染、需要当前会话、直接读取不完整，或需要投递前确认当前页面：使用本地浏览器。
- 页面提供结构化公共 API：可以读取该 API，但必须保留公开职位页 URL。
- 页面内容和工具结果冲突：保留冲突并降低证据等级，不自动调和。

## Stop conditions

遇到以下情况停止，不绕过、不建立隐藏 fallback：

- 登录或身份验证；
- CAPTCHA、Cloudflare 或其他 challenge；
- 明确限流；
- 不清楚的导航或跳转；
- 页面无法确认是目标职位；
- 继续操作可能触发 Save、Apply、消息或表单提交。

停止后保持 `alert-only`，或在 Weekly Brief 中写入 `unresolved` 项。

## Link handling

优先使用 Connector 返回的明确链接。只有链接被邮件跳转包装且无法使用时，才做纯语法
展开，并改为保存无个人追踪参数的公开 canonical URL；不要把原始包装链接写入 Markdown。
链接处理不负责判断职位、解析字段或访问页面。
