# feishu-calendar-tools

一组经过清洗的飞书日历与文件发送脚本模板，用于保存这次排障后沉淀下来的可复用能力。

## 包含内容
- `examples/create_recurring_event.py`，创建重复日程模板
- `examples/update_event_reminder.py`，更新提醒模板
- `examples/find_event_instance.py`，查询重复事件实例模板
- `examples/send_file_message.js`，发送文件消息模板
- `.env.example`，环境变量示例

## 设计原则
- 不保留真实 `client_secret`、`access_token`、`refresh_token`
- 不保留真实 `calendar_id`、`event_id`、接收者、文件路径
- 所有敏感信息通过环境变量传入
- 所有业务字段改成可替换参数

## 适用场景
- 飞书日历创建、修复、提醒调整
- 重复日程实例定位
- 飞书文件发送能力验证

## 使用方式
1. 复制 `.env.example` 为本地私有环境文件
2. 填入自己的飞书应用与目标参数
3. 按需执行 `examples/` 中的脚本

## 注意
这些脚本是可复用模板，不是绑定某次具体业务的生产脚本。
