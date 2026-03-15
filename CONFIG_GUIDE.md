# feishu-msg 技能使用引导

## 首次配置

首次使用前，需要配置飞书应用的凭证信息。

### 方法一：手动创建配置文件

在 `feishu-msg` 文件夹下创建 `config.json` 文件，内容如下：

```json
{
  "app_id": "你的App ID",
  "app_secret": "你的App Secret",
  "default_receive_id": "默认接收者ID（用户Open ID）"
}
```

### 方法二：通过飞书开放平台获取配置

1. 登录 [飞书开放平台](https://open.feishu.cn/)
2. 创建企业自建应用
3. 获取 `App ID` 和 `App Secret`
4. 在应用权限中开启：
   - `im:message:send_as_bot` - 发送消息
   - `im:image:upload` - 上传图片
   - `im:file:upload` - 上传文件
   - `im:voice:upload` - 上传语音
5. 发布应用并将机器人添加到群聊或获取用户 Open ID

### 方法三：复制已配置的 OpenClaw 飞书配置

如果你的 OpenClaw 已配置飞书技能，可以复制配置文件：

找到已配置的飞书配置文件路径（通常在 OpenClaw 配置目录），复制到本技能文件夹。

---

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
3. 如果未指定接收者ID，将使用配置文件中的默认值
4. 首次运行时会检查配置文件是否存在，如不存在会提示配置
