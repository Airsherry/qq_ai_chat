> ⚠️ **重要免责声明**
>
> 本项目仅供学习和研究自动化技术原理使用。
>
> **请务必注意：**
> *   本项目使用非官方技术实现，**可能违反《QQ软件许可及服务协议》**。
> *   使用本项目可能导致你的QQ账号**被永久限制或封禁**，相关风险需自行承担。
> *   严禁将此项目用于任何商业盈利或破坏平台安全的行为。
> *   本人（项目作者）不对任何因使用本项目而导致的账号问题、法律责任或经济损失负责。
>
> ⚠️ **Important Disclaimer**
>
> This project is for **educational and research purposes only** – to study the principles of automation technology.
>
> **Please be aware:**
> *   This project uses unofficial techniques and **seriously violates the “QQ Software License and Service Agreement”**.
> *   Using this project may result in your QQ account being **permanently restricted or banned**. You assume all associated risks.
> *   Commercial use or any activity that compromises platform security is strictly prohibited.
> *   The author assumes **no responsibility** for any account issues, legal consequences, or financial losses arising from the use of this project.

# 项目名称与简介

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

程序是vibecoding的，感觉挺有意思，主要是自动识别qq群里面的消息并自动回复，换言之就是自动水群。**只适用于windows系统，因为使用了cmd命令**

The program is developed by vibecoding. It seems quite interesting. Its main function is to automatically identify the messages in the QQ group and automatically reply to them. In other words, it is an automatic spamming tool for the group.**only avaliable for windows as we use cmd**

# 主要功能介绍

自动识别qq群里面的消息并自动回复,需要api，或者我还提供了一个只需要py的g4f库的版本，请自己选择。

Automatically identify the messages in the QQ group and automatically reply. An API is required. Or I also provide a version using only Python (the g4f library). Please choose the one that suits you.

# 安装与使用方法

1.  克隆仓库
```bash
git clone https://github.com/Airsherry/qq_ai_chat.git
```

2. 进入项目目录

```bash
cd qq_ai_chat
```

3. 安装依赖

```bash
pip install -r requirements.txt
```

# 一个简单的使用示例

打开py文件，直接run就完了，确保你的qq是登录状态。

Open the py file and just run it directly. Make sure your QQ is logged in.

如果你使用的是需要api的那个版本那么你需要的是改这一行,改为你自己的api，然后再run

```python
# 请在下面填入你的 DeepSeek API Key
DEEPSEEK_API_KEY = "sk-yourkeyhere"
```

If you use the version that need api-key,you should and must change the code in the front.


# 贡献指南

暂时只有我自己，如果你愿意帮我改改的话，我会把你加进来的喵，谢谢喵！

For now, it's just me. If you're willing to help me make some changes, I'll add you in, please. Thank you!

# 开源许可证信息
本项目采用 MIT 许可证
详情见 LICENSE 文件

This project is licensed under the MIT license.
For details, please refer to the LICENSE file.

# 如何贡献
欢迎提交 Issue 或 Pull Request。在提交代码前，请确保：

- 代码符合 PEP 8 风格

- 已添加必要的测试

- 更新了相关文档

Welcome to submit Issues or Pull Requests. Before submitting the code, please ensure: 
- The code conforms to the PEP 8 style. 
- The necessary tests have been added. 
- Updated the relevant documents