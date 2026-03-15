---
name: feishu-msg
description: 飞书消息发送工具。发送图片、语音、文件到飞书。触发词：发送图片、发送语音、发送文件、feishu图片、feishu语音
---

# 飞书消息 Skill

发送图片、语音、文件到飞书。

## 首次配置

**首次使用前必须配置**，详细步骤请参考 [CONFIG_GUIDE.md](./CONFIG_GUIDE.md)

### 快速配置

1. 复制 `config.json.example` 为 `config.json`
2. 编辑 `config.json`，填写你的飞书应用凭证
3. 详细说明请查看 `CONFIG_GUIDE.md`

## 触发关键词
- 发送图片
- 发送语音  
- 发送文件
- feishu图片
- feishu语音

## 使用方法

### 发送图片
```
python feishu_msg.py send_image <图片路径> [接收者ID]
```

### 发送语音
```
python feishu_msg.py send_voice <语音文件路径> [接收者ID]
```

### 发送文件
```
python feishu_msg.py send_file <文件路径> [接收者ID]
```

## 注意事项

1. 支持 PNG、JPG 格式图片
2. 语音会自动转换为 OPUS 格式发送（需要安装 ffmpeg）
3. 首次运行时会检查配置文件是否存在，如不存在会提示配置
