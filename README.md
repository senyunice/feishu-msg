# feishu-msg

飞书消息发送工具 - 发送图片、语音、文件到飞书。

## 功能

- 📷 发送图片到飞书
- 🎤 发送语音到飞书  
- 📎 发送文件到飞书

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/你的用户名/feishu-msg.git
cd feishu-msg
```

### 2. 配置

复制配置文件：

```bash
cp config.json.example config.json
```

编辑 `config.json`，填写你的飞书应用凭证：

```json
{
  "app_id": "你的App ID",
  "app_secret": "你的App Secret",
  "default_receive_id": "默认接收者ID"
}
```

### 3. 安装依赖

```bash
pip install requests
# 如需语音转换还需安装 ffmpeg
```

### 4. 使用

```bash
# 发送图片
python feishu_msg.py send_image <图片路径> [接收者ID]

# 发送语音
python feishu_msg.py send_voice <语音文件路径> [接收者ID]

# 发送文件
python feishu_msg.py send_file <文件路径> [接收者ID]
```

## 飞书应用配置

1. 登录 [飞书开放平台](https://open.feishu.cn/)
2. 创建企业自建应用
3. 获取 `App ID` 和 `App Secret`
4. 开启权限：
   - `im:message:send_as_bot`
   - `im:image:upload`
   - `im:file:upload`
   - `im:voice:upload`
5. 发布应用

## License

MIT
