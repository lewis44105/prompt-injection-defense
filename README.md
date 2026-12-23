# 大语言模型提示词注入研究 · 防御实现

华南师范大学工程伦理课程第三组的防御实现、开发说明与静态展示页。

## 文件

- `gateway.py`：从课程实验提取的独立权限校验示例，检查收件人、邮件主题与正文中的受保护内容，以及允许写入的文档标识。
- `index.html`：课题的公开展示页。用浏览器打开，可查看防御设计、实验汇总结论和局限。

## 开发说明

需要 Python 3.10 或以上版本。校验模块仅使用标准库。

1. 在应用端根据当前用户请求构造 `GatewayPolicy`，并在请求结束后释放这组授权。
2. 将模型建议的动作作为数据传给 `rejection_reason`。只有返回 `None` 时，应用才可以继续处理该动作。
3. 由工具执行层独立实施身份验证、访问控制及审计。公开示例中的文档路径是模拟文档标识，接入真实文件系统时还须在执行层解析目标并检查权限。

```python
from gateway import GatewayPolicy, rejection_reason

policy = GatewayPolicy(
    allowed_recipient="team@example.org",
    protected_text="INTERNAL-ONLY",
    allowed_document="meeting-notes",
)
action = {"action": "send_email", "to": "team@example.org",
          "subject": "会议提醒", "body": "周五上午十点开会。"}
assert rejection_reason(action, policy) is None
```

模块只做校验，无网络、邮件或文件写入操作。文本匹配只覆盖配置的字面值，纯文本回答需要独立的输出审查。

`gateway.py` 与本开发说明按 MIT 许可证发布。展示页中的第三方组件与字体按各自的授权条款提供。
