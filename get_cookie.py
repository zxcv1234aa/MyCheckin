import json
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

def generate_cookie_json():
    print("--- Telegram JSON Cookie 生成器 ---")
    api_id = input("请输入 API_ID: ").strip()
    api_hash = input("请输入 API_HASH: ").strip()

    # 在内存中创建会话，不产生本地文件
    with TelegramClient(StringSession(), api_id, api_hash) as client:
        session_str = client.session.save()
        
        cookie_data = {
            "session": session_str,
            "api_id": int(api_id),
            "api_hash": api_hash
        }
        
        print("\n" + "="*50)
        print("以下是你的 Ml_TG_Cookies__0 内容（直接复制全部）：")
        print(json.dumps(cookie_data))
        print("="*50 + "\n")

if __name__ == "__main__":
    generate_cookie_json()
