// 复制文本到剪贴板
function copy(text) {
    const el = document.createElement('textarea');
    el.value = text;
    document.body.appendChild(el);
    el.select();
    document.execCommand('copy');
    document.body.removeChild(el);
    alert("Success: 指令已存入剪贴板。");
}

// 改变背景颜色的函数
function changeBg(color) {
    document.body.style.backgroundColor = color;
    // 保存选择，下次打开网页还是这个颜色
    localStorage.setItem('preferred-bg', color);
}

// 页面加载时：自动加载上次选的颜色
document.addEventListener('DOMContentLoaded', () => {
    const savedColor = localStorage.getItem('preferred-bg');
    if (savedColor) {
        document.body.style.backgroundColor = savedColor;
    }
});

/* --- 步骤页 (steps.html) 专用逻辑 --- */

// 自动执行：从 URL 获取参数 (type)
// 这样在任何页面引入此脚本，只要 URL 有参数都能获取到
const urlParams = new URLSearchParams(window.location.search);
const engineType = urlParams.get('type');

// 通用的后台请求函数
async function doAction(route) {
    // 如果没有获取到 type，给一个默认值防止报错
    const type = engineType || 'mgg_mflac'; 
    
    try {
        const res = await fetch(`http://127.0.0.1:5000/${route}?type=${type}`);
        const data = await res.json();
        alert(data.msg);
    } catch (err) {
        alert("请先运行 bridge.py 助手！");
    }
}