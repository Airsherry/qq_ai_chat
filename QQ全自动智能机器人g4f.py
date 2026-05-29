import uiautomation as auto
import sys
import time
import pyperclip
import g4f
import subprocess

# 设置控制台输出编码
sys.stdout.reconfigure(encoding='utf-8')

def get_qq_handle():
    cmd = 'powershell -Command "(Get-Process -Name QQ -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -ne \'\' } | Select-Object -First 1).MainWindowHandle"'
    try:
        output = subprocess.check_output(cmd, shell=True).decode('utf-8').strip()
        if output:
            return int(output)
    except Exception:
        pass
    return 0

def get_qq_messages(handle):
    qq_win = auto.ControlFromHandle(handle)
    if not qq_win:
        return []

    msg_list = qq_win.WindowControl(Name="消息列表")
    if not msg_list.Exists(0, 0):
        print("未找到“消息列表”区域，请确保目前正处于某个聊天窗口中。")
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
    print("\n[AI] 正在思考如何回复...")
    prompt = "你现在是一个QQ群友，正在水群。以下是群里最新的聊天记录：\n"
    prompt += "\n".join(chat_history)
    prompt += "\n\n请根据上下文，以简短、幽默、符合日常闲聊氛围的口吻给出一句回复。千万不要带上引号、不要像客服，直接输出你要发到群里的话："

    try:
        response = g4f.ChatCompletion.create(
            model=g4f.models.default,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.strip()
    except Exception as e:
        print(f"[报错] AI 请求失败: {e}")
        return None

def send_to_qq(handle, text):
    qq_win = auto.ControlFromHandle(handle)
    if not qq_win:
        return
        
    # 1. 复制文字
    pyperclip.copy(text)
    
    # 2. 强行激活窗口并短暂置顶，防止被挡住
    qq_win.SetActive()
    qq_win.SetTopmost(True)
    time.sleep(0.5)
    
    # 3. 最关键的一步：模拟鼠标点击输入框获取焦点！
    # 因为新版QQ失去焦点后，直接发送快捷键会失效。输入框通常在窗口底部的中间位置。
    rect = qq_win.BoundingRectangle
    if rect:
        click_x = int(rect.left + (rect.right - rect.left) / 2)
        click_y = int(rect.bottom - 80) # 底部往上80像素，通常正好是输入框正中央
        auto.Click(click_x, click_y)
        time.sleep(0.2)
        
    # 4. 发送粘贴和回车
    auto.SendKeys('{Ctrl}v')
    time.sleep(0.2)
    auto.SendKeys('{Enter}')
    
    # 5. 恢复正常层级
    qq_win.SetTopmost(False)
    
    print(f"\n[发送成功] -> {text}")

if __name__ == '__main__':
    print("=== QQ 自动回复机器人已启动 ===")
    
    handle = get_qq_handle()
    if not handle:
        print("未找到QQ进程，请确保QQ已经打开且不在系统托盘最小化。")
        sys.exit()
        
    print(f"成功定位到QQ窗口 (句柄: {handle})，正在读取聊天记录...")
    history = get_qq_messages(handle)
    
    if not history:
        print("未能抓取到历史消息。")
        sys.exit()
        
    print(f"成功抓取到 {len(history)} 条上下文片段。")
    
    reply = ask_ai(history)
    
    if reply:
        reply = reply.strip('"').strip('“').strip('”')
        print(f"AI 决定回复: {reply}")
        send_to_qq(handle, reply)
    else:
        print("AI未能生成回复。")
