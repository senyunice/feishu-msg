#!/usr/bin/env python3
"""
飞书消息发送工具
用法: python feishu_msg.py <action> <file_path> [receive_id]
action: send_image, send_voice, send_file

首次使用前需要配置：
1. 复制 config.json.example 为 config.json
2. 填写你的飞书应用凭证
"""
import sys
import os
import json
import requests
import subprocess

# 获取脚本所在目录
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(SCRIPT_DIR, 'config.json')

def find_existing_feishu_config():
    """查找当前OpenClaw系统中已存在的飞书配置"""
    possible_paths = [
        # OpenClaw 飞书插件配置目录
        os.path.join(os.path.expanduser('~'), '.openclaw', 'feishu'),
        os.path.join(os.path.expanduser('~'), '.openclaw', 'credentials'),
        # OpenClaw 主配置目录
        os.path.join(os.path.expanduser('~'), '.openclaw'),
    ]
    
    found_configs = []
    
    # 检查MEMORY.md中的飞书配置
    memory_path = os.path.join(os.path.expanduser('~'), '.openclaw', 'workspace', 'MEMORY.md')
    if os.path.exists(memory_path):
        try:
            with open(memory_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # 查找app_id
                if 'App ID' in content or 'app_id' in content:
                    found_configs.append({
                        'source': 'MEMORY.md',
                        'note': '在MEMORY.md中找到飞书配置记录'
                    })
        except:
            pass
    
    # 检查飞书凭证文件
    creds_dir = os.path.join(os.path.expanduser('~'), '.openclaw', 'credentials')
    if os.path.exists(creds_dir):
        for f in os.listdir(creds_dir):
            if 'feishu' in f.lower() and f.endswith('.json'):
                found_configs.append({
                    'source': os.path.join(creds_dir, f),
                    'note': '飞书凭证文件'
                })
    
    # 检查环境变量
    if os.environ.get('FEISHU_APP_ID') and os.environ.get('FEISHU_APP_SECRET'):
        found_configs.append({
            'source': '环境变量',
            'note': 'FEISHU_APP_ID / FEISHU_APP_SECRET'
        })
    
    return found_configs

def load_config():
    """加载配置文件"""
    if not os.path.exists(CONFIG_FILE):
        # 配置文件不存在，提示用户配置
        print("=" * 50)
        print("首次使用 - 飞书配置")
        print("=" * 50)
        
        # 查找已有配置
        existing_configs = find_existing_feishu_config()
        
        if existing_configs:
            print(f"\n检测到当前系统已有 {len(existing_configs)} 个飞书配置来源：\n")
            for i, cfg in enumerate(existing_configs, 1):
                print(f"  {i}. {cfg['source']}")
                print(f"     {cfg['note']}")
            print()
            print("选项：")
            print("  1) 使用已有配置（需手动复制到 config.json）")
            print("  2) 创建新的配置文件")
            print("  3) 查看详细配置指南")
            print()
            
            choice = input("请选择 [1/2/3]: ").strip()
            
            if choice == '1':
                print("\n请复制已有配置信息到以下位置：")
                print(f"  {CONFIG_FILE}")
                print("\n配置文件格式：")
                print("""{
  "app_id": "你的App ID",
  "app_secret": "你的App Secret", 
  "default_receive_id": "ou_xxxxx"
}""")
            elif choice == '2':
                # 创建默认配置
                default_config = {
                    "app_id": "",
                    "app_secret": "",
                    "default_receive_id": ""
                }
                with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                    json.dump(default_config, f, indent=2, ensure_ascii=False)
                print(f"\n已创建配置文件：{CONFIG_FILE}")
                print("请编辑该文件，填写你的飞书应用凭证")
            else:
                guide_path = os.path.join(SCRIPT_DIR, 'CONFIG_GUIDE.md')
                if os.path.exists(guide_path):
                    with open(guide_path, 'r', encoding='utf-8') as f:
                        print(f.read())
                else:
                    print("\n请参考: https://open.feishu.cn/")
        
        else:
            print("\n未检测到已存在的飞书配置")
            print(f"\n请创建配置文件：{CONFIG_FILE}")
            print("\n配置文件格式：")
            print("""{
  "app_id": "你的App ID",
  "app_secret": "你的App Secret",
  "default_receive_id": "ou_xxxxx"
}""")
        
        print("\n详细说明请参考 CONFIG_GUIDE.md")
        sys.exit(1)
    
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    # 验证配置
    if not config.get('app_id'):
        print("错误: config.json 中缺少 app_id")
        print(f"请编辑 {CONFIG_FILE} 填写完整信息")
        sys.exit(1)
    if not config.get('app_secret'):
        print("错误: config.json 中缺少 app_secret")
        print(f"请编辑 {CONFIG_FILE} 填写完整信息")
        sys.exit(1)
    
    return config

def get_token(app_id, app_secret):
    """获取飞书 tenant_access_token"""
    url = 'https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal'
    data = {'app_id': app_id, 'app_secret': app_secret}
    r = requests.post(url, json=data)
    result = r.json()
    if 'tenant_access_token' not in result:
        raise Exception(f"获取token失败: {result}")
    return result['tenant_access_token']

def send_image(token, file_path, receive_id):
    """发送图片消息"""
    # 1. 上传图片
    url = 'https://open.feishu.cn/open-apis/im/v1/images'
    headers = {'Authorization': f'Bearer {token}'}
    
    with open(file_path, 'rb') as f:
        files = {'image': (os.path.basename(file_path), f, 'image/png')}
        data = {'image_type': 'message'}
        r = requests.post(url, headers=headers, files=files, data=data)
    
    result = r.json()
    if 'data' not in result:
        raise Exception(f"上传图片失败: {result}")
    
    image_key = result['data']['image_key']
    
    # 2. 发送图片消息
    msg_url = 'https://open.feishu.cn/open-apis/im/v1/messages'
    msg = {
        'receive_id': receive_id,
        'msg_type': 'image',
        'content': json.dumps({'image_key': image_key})
    }
    r = requests.post(msg_url, headers=headers, params={'receive_id_type': 'open_id'}, json=msg)
    return r.json()

def send_voice(token, file_path, receive_id):
    """发送语音消息（需要转换为 opus 格式）"""
    # 1. 如果不是 opus 格式，转换为 opus
    if not file_path.lower().endswith('.opus'):
        opus_path = file_path.replace('.wav', '.opus').replace('.mp3', '.opus').replace('.m4a', '.opus')
        subprocess.run(['ffmpeg', '-i', file_path, '-c:a', 'libopus', opus_path, '-y'], 
                       capture_output=True, check=True)
    else:
        opus_path = file_path
    
    try:
        # 2. 上传文件
        url = 'https://open.feishu.cn/open-apis/im/v1/files'
        headers = {'Authorization': f'Bearer {token}'}
        
        with open(opus_path, 'rb') as f:
            files = {'file': (os.path.basename(opus_path), f, 'audio/opus')}
            data = {'file_type': 'opus', 'file_name': os.path.basename(opus_path)}
            r = requests.post(url, headers=headers, files=files, data=data)
        
        result = r.json()
        if 'data' not in result:
            raise Exception(f"上传语音失败: {result}")
        
        file_key = result['data']['file_key']
        
        # 3. 发送语音消息
        msg_url = 'https://open.feishu.cn/open-apis/im/v1/messages'
        msg = {
            'receive_id': receive_id,
            'msg_type': 'audio',
            'content': json.dumps({'file_key': file_key})
        }
        r = requests.post(msg_url, headers=headers, params={'receive_id_type': 'open_id'}, json=msg)
    finally:
        if opus_path != file_path and os.path.exists(opus_path):
            os.remove(opus_path)
    
    return r.json()

def send_file(token, file_path, receive_id):
    """发送文件消息"""
    # 1. 上传文件
    url = 'https://open.feishu.cn/open-apis/im/v1/files'
    headers = {'Authorization': f'Bearer {token}'}
    
    file_type = 'stream'
    
    with open(file_path, 'rb') as f:
        files = {'file': (os.path.basename(file_path), f, 'application/octet-stream')}
        data = {'file_type': file_type, 'file_name': os.path.basename(file_path)}
        r = requests.post(url, headers=headers, files=files, data=data)
    
    result = r.json()
    if 'data' not in result:
        raise Exception(f"上传文件失败: {result}")
    
    file_key = result['data']['file_key']
    
    # 2. 发送文件消息
    msg_url = 'https://open.feishu.cn/open-apis/im/v1/messages'
    msg = {
        'receive_id': receive_id,
        'msg_type': 'file',
        'content': json.dumps({'file_key': file_key})
    }
    r = requests.post(msg_url, headers=headers, params={'receive_id_type': 'open_id'}, json=msg)
    return r.json()

def main():
    # 加载配置
    config = load_config()
    
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    
    action = sys.argv[1]
    file_path = sys.argv[2]
    receive_id = sys.argv[3] if len(sys.argv) > 3 else config.get('default_receive_id', '')
    
    if not receive_id:
        print("错误: 未指定接收者ID，且 config.json 中未设置 default_receive_id")
        sys.exit(1)
    
    if not os.path.exists(file_path):
        print(f"错误: 文件不存在: {file_path}")
        sys.exit(1)
    
    token = get_token(config['app_id'], config['app_secret'])
    
    if action == 'send_image':
        result = send_image(token, file_path, receive_id)
    elif action == 'send_voice':
        result = send_voice(token, file_path, receive_id)
    elif action == 'send_file':
        result = send_file(token, file_path, receive_id)
    else:
        print(f"错误: 未知的操作: {action}")
        sys.exit(1)
    
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
