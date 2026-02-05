import os
import asyncio
import json
from telethon import TelegramClient
from telethon.sessions import StringSession

# 任务配置：(目标 ID, 消息内容)
CHAT_MESSAGES = [
    (7571267394, "/checkin"),
]

async def run_account(json_str, index):
    """严格解析 JSON 并执行任务"""
    try:
        data = json.loads(json_str)
        session = data["session"]
        api_id = data["api_id"]
        api_hash = data["api_hash"]
    except Exception as e:
        print(f"❌ [账号 {index}] JSON 格式错误或缺少字段: {e}")
        return

    # 针对 1G 内存服务器，采用轻量化连接方式
    client = TelegramClient(StringSession(session), api_id, api_hash)
    
    try:
        await client.connect()
        if not await client.is_user_authorized():
            print(f"❌ [账号 {index}] 授权已失效，请重新获取 Cookie")
            return

        print(f"👤 [账号 {index}] 登录成功，正在发送消息...")
        for chat_id, msg in CHAT_MESSAGES:
            await client.send_message(chat_id, msg)
            print(f"✅ 成功向 {chat_id} 发送: {msg}")
            
    except Exception as e:
        print(f"❌ [账号 {index}] 运行异常: {str(e)}")
    finally:
        await client.disconnect()

async def main():
    index = 0
    tasks_found = False
    
    while True:
        # 按序号读取环境变量 Ml_TG_Cookies__0, __1...
        env_key = f"Ml_TG_Cookies__{index}"
        env_val = os.getenv(env_key)
        
        if not env_val:
            break
        
        tasks_found = True
        await run_account(env_val, index)
        
        # 顺序执行，每账号间隔 5 秒，保护服务器 CPU 和内存
        await asyncio.sleep(5)
        index += 1

    if not tasks_found:
        print("📢 未发现符合格式的环境变量 Ml_TG_Cookies__x")

if __name__ == "__main__":
    asyncio.run(main())
