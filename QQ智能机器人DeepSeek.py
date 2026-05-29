import uiautomation as auto
import sys
import time
import pyperclip
import subprocess
from openai import OpenAI
sys.stdout.reconfigure(encoding='utf-8')
# 请在下面填入你的 DeepSeek API Key
DEEPSEEK_API_KEY = "sk-yourkeyhere"


def get_qq_handle():
    cmd = 'powershell -Command "(Get-Process -Name QQ -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -ne \'\' } | Select-Object -First 1).MainWindowHandle"'
    try:
        output = subprocess.check_output(cmd, shell=True).decode('utf-8').strip()
        if output:
            return int(output)
    except Exception as e:
        pass
    return 0

def get_qq_messages(handle):
    qq_win = auto.ControlFromHandle(handle)
    if not qq_win:
        return []

    msg_list = qq_win.WindowControl(Name="消息列表")
    if not msg_list.Exists(0, 0):
        print("未找到消息列表区域，请确保目前正处于某个聊天窗口中。")
        return []
    messages = []
    for control, depth in auto.WalkControl(msg_list, maxDepth=10):
        if control.ControlType == auto.ControlType.TextControl:
            name = control.Name
            if name and name.strip():
                if name.strip() not in ["LV", "100", "管理员", "群主"] and ":" not in name:
                    messages.append(name.strip())
    return messages[-15:]

def ask_ai(chat_history):
    if DEEPSEEK_API_KEY == "在这里填入你的DeepSeek API Key":
        print("[错误] 您还没有配置 API Key！")
        print("请右键点击这个脚本文件，选择用记事本打开，将 DEEPSEEK_API_KEY 替换为您真实的 Key。")
        return None

    print("[DeepSeek] 正在思考如何回复...")
    prompt = "你现在是一个QQ群友，你的昵称是我家圈喵会啦啦操，你正在水群。以下是群里最新的聊天记录：\n"
    prompt += "\n".join(chat_history)
    prompt += "\n\n记录中可能有LV、管理员、鸭鸭、聪明の小猫娘、破学政治的等头衔，还有一些单独的数字，请自动去掉这些头衔和数字，只读“昵称: 内容”。学习所有对话后，你作为其中一员回复一句简短、自然的话。不要输出任何头衔和昵称以及冒号（很重要），只输出你的回复。"

    try:
        client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url="https://api.deepseek.com")
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一个群聊里的真人。"},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"[报错] DeepSeek API 请求失败: {e}")
        return None

def send_to_qq(handle, text):
    qq_win = auto.ControlFromHandle(handle)
    if not qq_win:
        return
    pyperclip.copy(text)
    qq_win.SetActive()
    qq_win.SetTopmost(True)
    time.sleep(0.5)
    rect = qq_win.BoundingRectangle
    if rect:
        click_x = int(rect.left + (rect.right - rect.left) / 2)
        click_y = int(rect.bottom - 80)
        auto.Click(click_x, click_y)
        time.sleep(0.2)
    auto.SendKeys('{Ctrl}v')
    time.sleep(0.2)
    auto.SendKeys('{Enter}')
    qq_win.SetTopmost(False)
    print(f"[发送成功] -> {text}")

if __name__ == '__main__':
    print("=== QQ 智能机器人 (DeepSeek 官方 API 版) 已启动 ===")
    handle = get_qq_handle()
    if not handle:
        print("未找到QQ进程，请确保QQ已经打开且不在系统托盘最小化。")
        sys.exit()
    # 强制激活并显示QQ主窗口，防止最小化或被遮挡
    qq_win = auto.ControlFromHandle(handle)
    if qq_win:
        qq_win.SetActive()
        qq_win.SetTopmost(True)
        time.sleep(0.5)
        qq_win.SetTopmost(False)
    print(f"成功定位到QQ窗口 (句柄: {handle})，正在读取聊天记录...")
    history = get_qq_messages(handle)
    print(history)
    if not history:
        print("未能抓取到历史消息。")
        sys.exit()
    print(f"成功抓取到 {len(history)} 条上下文片段。")
    reply = ask_ai(history)
    if reply:
        reply = reply.strip('"').strip('“').strip('”')
        print(f"DeepSeek 决定回复: {reply}")
        send_to_qq(handle, reply)
    else:
        print("未生成回复。")
