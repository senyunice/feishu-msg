#!/usr/bin/env python3
"""
发送飞书图片（使用主配置文件）
用法: python send_image.py <图片路径> [接收者ID]
"""
import sys
import os
import json
import requests

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(SCRIPT_DIR, 'config.json')

def load_config():
    if not os.path.exists(CONFIG_FILE):
        print("错误: 配置文件不存在，请先配置 config.json")
        print("参考: CONFIG_GUIDE.md")
        sys.exit(1)
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        config = json.load(f)
    if not config.get('app_id') or not config.get('app_secret'):
        print("错误: config.json 配置不完整")
        sys.exit(1)
    return config

def main():
    config = load_config()
    
    if len(sys.argv) < 2:
        print("Usage: python send_image.py <image_path> [receive_id]")
        sys.exit(1)
    
    image_path = sys.argv[1]
    receive_id = sys.argv[2] if len(sys.argv) > 2 else config.get('default_receive_id', '')
    
    if not receive_id:
        print("错误: 未指定接收者ID")
        sys.exit(1)
    
    # 获取token
    r = requests.post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal', 
                     json={'app_id': config['app_id'], 'app_secret': config['app_secret']})
    token = r.json().get('tenant_access_token')
    if not token:
        print('获取token失败:', r.text)
        sys.exit(1)
    headers = {'Authorization': 'Bearer ' + token}
    
    # 上传图片
    with open(image_path, 'rb') as f:
        files = {'image': (os.path.basename(image_path), f, 'image/png')}
        data = {'image_type': 'message'}
        r = requests.post('https://open.feishu.cn/open-apis/im/v1/images', headers=headers, files=files, data=data)
    result = r.json()
    image_key = result.get('data', {}).get('image_key')
    if not image_key:
        print('上传失败:', result)
        sys.exit(1)
    
    # 发送图片消息
    msg = {'receive_id': receive_id, 'msg_type': 'image', 'content': json.dumps({'image_key': image_key})}
    r = requests.post('https://open.feishu.cn/open-apis/im/v1/messages', 
                      headers=headers, params={'receive_id_type': 'open_id'}, json=msg)
    print('发送结果:', r.status_code, r.text[:200])

if __name__ == '__main__':
    main()
