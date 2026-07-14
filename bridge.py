# bridge.py (联想电脑专项兼容版)
import os
import subprocess
import webbrowser
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# 获取当前 bridge.py 所在的绝对路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route('/create_folders')
def create_folders():
    try:
        in_p = os.path.join(BASE_DIR, "input")
        out_p = os.path.join(BASE_DIR, "output")
        os.makedirs(in_p, exist_ok=True)
        os.makedirs(out_p, exist_ok=True)
        return jsonify({"status": "success", "msg": "文件夹初始化成功！"})
    except Exception as e:
        return jsonify({"status": "error", "msg": str(e)})

@app.route('/start_convert')
def start_convert():
    try:
        # 1. 强制使用全绝对路径，防止“迷路”
        engine_dir = os.path.join(BASE_DIR, "mgg_mflac")
        python_exe = os.path.join(BASE_DIR, "python_core", "python.exe")
        input_path = os.path.join(BASE_DIR, "input")
        output_path = os.path.join(BASE_DIR, "output")

        # 2. 构造指令 (完全模拟你手动成功的逻辑)
        # 注意：这里我们给所有带空格可能的路径都加上双引号
        cmd = f'"{python_exe}" main.py -i "{input_path}" -o "{output_path}"'

        # 3. 打印调试信息 (请看运行 bridge.py 的那个黑窗口)
        print("\n" + "="*30)
        print(f"收到网页转换指令！")
        print(f"正在进入文件夹: {engine_dir}")
        print(f"准备执行命令: {cmd}")
        print("="*30)

        # 4. 生成临时脚本
        batch_content = f'@echo off\ncd /d "{engine_dir}"\n{cmd}\npause'
        batch_path = os.path.join(BASE_DIR, "run_tmp.bat")
        
        with open(batch_path, "w", encoding="gbk") as f:
            f.write(batch_content)

        # 5. 【核心大招】：在 Windows 上最稳的弹出新窗口方式
        # 用 start 命令强行拉起，/d 指定起始目录
        subprocess.Popen(f'start "Music_Converter" "{batch_path}"', shell=True, cwd=BASE_DIR)
        
        return jsonify({"status": "success", "msg": "转换窗口已弹出！"})

    except Exception as e:
        print(f"崩溃了: {e}")
        return jsonify({"status": "error", "msg": str(e)})

if __name__ == '__main__':
    print(f"音乐转换助手已启动！")
    print(f"请保持此窗口不要关闭")
    app.run(port=5000)