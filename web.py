"""
Web界面
提供Web界面使用论文排版Agent（生成Word格式）
"""

from flask import Flask, request, jsonify, send_file, render_template_string
from flask_cors import CORS
import tempfile
import os
from pathlib import Path

from paper_formatter.agent import PaperFormatterAgent
from paper_formatter.format_config import JOURNAL_FORMATS

app = Flask(__name__)
CORS(app)


HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>中文论文 一键排版</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;500;600;700&display=swap');
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: "Noto Serif SC", "Source Han Serif SC", "Source Han Serif CN", serif;
            background: #F2EFE9;
            min-height: 100vh;
            padding: 40px 20px;
            color: #1A2A3A;
            line-height: 1.8;
            position: relative;
        }
        
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: 
                radial-gradient(circle at 50% 50%, transparent 0%, rgba(0,0,0,0.03) 100%),
                url("data:image/svg+xml,%3Csvg viewBox='0 0 400 400' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)' opacity='0.04'/%3E%3C/svg%3E");
            pointer-events: none;
            z-index: 0;
        }
        
        .container {
            max-width: 900px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.5);
            backdrop-filter: blur(24px) saturate(140%);
            -webkit-backdrop-filter: blur(24px) saturate(140%);
            border: 1px solid rgba(169, 178, 185, 0.35);
            border-radius: 12px;
            padding: 60px;
            position: relative;
            z-index: 1;
            box-shadow: 
                0 25px 80px rgba(0, 0, 0, 0.1),
                0 15px 30px rgba(0, 0, 0, 0.06),
                0 0 0 1px rgba(255, 255, 255, 0.15);
            animation: breathe 4s ease-in-out infinite;
        }
        
        .container::before {
            content: '';
            position: absolute;
            top: 0;
            right: 0;
            width: 200px;
            height: 200px;
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.15) 0%, transparent 60%);
            border-radius: 0 0 8px 0;
            pointer-events: none;
        }
        
        @keyframes breathe {
            0%, 100% { 
                box-shadow: 
                    0 25px 80px rgba(0, 0, 0, 0.1),
                    0 15px 30px rgba(0, 0, 0, 0.06),
                    0 0 0 1px rgba(255, 255, 255, 0.15),
                    0 0 30px rgba(169, 178, 185, 0.08);
            }
            50% { 
                box-shadow: 
                    0 30px 90px rgba(0, 0, 0, 0.12),
                    0 18px 35px rgba(0, 0, 0, 0.07),
                    0 0 0 1px rgba(255, 255, 255, 0.15),
                    0 0 45px rgba(169, 178, 185, 0.12);
            }
        }
        
        .header {
            text-align: center;
            margin-bottom: 50px;
            border-bottom: 2px solid rgba(169, 178, 185, 0.4);
            padding-bottom: 30px;
        }
        
        h1 {
            font-size: 42px;
            font-weight: 700;
            color: #1A2A3A;
            margin-bottom: 15px;
            letter-spacing: 12px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.08);
        }
        
        .subtitle {
            color: #5A6A7A;
            font-size: 14px;
            font-weight: 400;
            letter-spacing: 3px;
            text-transform: uppercase;
        }
        
        .form-group {
            margin-bottom: 35px;
        }
        
        label {
            display: block;
            margin-bottom: 12px;
            color: #1A2A3A;
            font-weight: 600;
            font-size: 13px;
            letter-spacing: 2px;
            text-transform: uppercase;
        }
        
        textarea {
            width: 100%;
            min-height: 400px;
            padding: 25px;
            background: rgba(255, 255, 255, 0.65);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(169, 178, 185, 0.25);
            border-radius: 6px;
            font-size: 15px;
            font-family: "Noto Serif SC", "Source Han Serif SC", serif;
            color: #1A2A3A;
            resize: vertical;
            transition: all 0.3s ease;
            line-height: 1.8;
            box-shadow: 
                0 4px 15px rgba(0, 0, 0, 0.05),
                inset 0 1px 3px rgba(255, 255, 255, 0.5);
        }
        
        textarea::placeholder {
            color: #9AA0A6;
        }
        
        textarea:focus {
            outline: none;
            border-color: rgba(227, 242, 253, 0.5);
            background: rgba(255, 255, 255, 0.6);
            box-shadow: 
                0 8px 25px rgba(0, 0, 0, 0.08),
                0 0 0 3px rgba(227, 242, 253, 0.1),
                inset 0 1px 3px rgba(255, 255, 255, 0.5);
        }
        
        select {
            width: 100%;
            padding: 16px 20px;
            background: rgba(255, 255, 255, 0.65);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(169, 178, 185, 0.25);
            border-radius: 6px;
            font-size: 15px;
            font-family: "Noto Serif SC", "Source Han Serif SC", serif;
            color: #1A2A3A;
            cursor: pointer;
            transition: all 0.3s ease;
            appearance: none;
            background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 12 12'%3E%3Cpath fill='%231A2A3A' d='M6 8L1 3h10z'/%3E%3C/svg%3E");
            background-repeat: no-repeat;
            background-position: right 20px center;
            box-shadow: 
                0 4px 15px rgba(0, 0, 0, 0.05),
                inset 0 1px 3px rgba(255, 255, 255, 0.5);
        }
        
        select:focus {
            outline: none;
            border-color: rgba(227, 242, 253, 0.5);
            background: rgba(255, 255, 255, 0.6);
            box-shadow: 
                0 8px 25px rgba(0, 0, 0, 0.08),
                0 0 0 3px rgba(227, 242, 253, 0.1);
        }
        
        select option {
            background: #F2EFE9;
            color: #1A2A3A;
        }
        
        .btn {
            width: 100%;
            padding: 18px;
            background: linear-gradient(135deg, #1A2A3A 0%, #2A3A4A 100%);
            color: #FFFFFF;
            border: 1px solid rgba(26, 42, 58, 0.5);
            border-radius: 6px;
            font-size: 15px;
            font-weight: 600;
            font-family: "Noto Serif SC", "Source Han Serif SC", serif;
            cursor: pointer;
            transition: all 0.3s ease;
            letter-spacing: 3px;
            text-transform: uppercase;
            box-shadow: 
                0 6px 20px rgba(26, 42, 58, 0.3),
                inset 0 1px 3px rgba(255, 255, 255, 0.1);
        }
        
        .btn:hover {
            background: linear-gradient(135deg, #243242 0%, #344454 100%);
            box-shadow: 
                0 10px 30px rgba(26, 42, 58, 0.4),
                0 0 0 4px rgba(169, 178, 185, 0.15),
                inset 0 1px 3px rgba(255, 255, 255, 0.15);
            transform: translateY(-2px);
        }
        
        .btn:active {
            transform: translateY(0);
            box-shadow: 
                0 2px 10px rgba(0, 0, 0, 0.1),
                inset 0 1px 3px rgba(255, 255, 255, 0.3);
        }
        
        .btn:disabled {
            background: rgba(138, 140, 141, 0.5);
            cursor: not-allowed;
            transform: none;
            box-shadow: none;
        }
        
        .loading {
            display: none;
            text-align: center;
            margin-top: 25px;
            color: #5A6A7A;
            font-weight: 500;
            font-size: 14px;
            letter-spacing: 2px;
        }
        
        .loading.active {
            display: block;
        }
        
        .info {
            background: rgba(255, 255, 255, 0.4);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(169, 178, 185, 0.2);
            padding: 30px;
            margin-top: 50px;
            border-radius: 6px;
            box-shadow: 
                0 4px 15px rgba(0, 0, 0, 0.05),
                inset 0 1px 3px rgba(255, 255, 255, 0.5);
        }
        
        .info h4 {
            color: #1A2A3A;
            margin-bottom: 20px;
            font-size: 14px;
            font-weight: 700;
            letter-spacing: 2px;
            text-transform: uppercase;
            border-bottom: 1px solid rgba(169, 178, 185, 0.3);
            padding-bottom: 10px;
        }
        
        .info p {
            color: #4A5A6A;
            font-size: 14px;
            line-height: 1.8;
            margin-bottom: 12px;
        }
        
        .info p:last-child {
            margin-bottom: 0;
        }
        
        .info strong {
            color: #1A2A3A;
            font-weight: 600;
        }
        
        .example {
            background: rgba(255, 255, 255, 0.4);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border: 1px solid rgba(169, 178, 185, 0.2);
            padding: 30px;
            margin-top: 40px;
            border-radius: 6px;
            box-shadow: 
                0 4px 15px rgba(0, 0, 0, 0.05),
                inset 0 1px 3px rgba(255, 255, 255, 0.5);
        }
        
        .example h3 {
            color: #1A2A3A;
            margin-bottom: 20px;
            font-size: 14px;
            font-weight: 700;
            letter-spacing: 2px;
            text-transform: uppercase;
            border-bottom: 1px solid rgba(169, 178, 185, 0.3);
            padding-bottom: 10px;
        }
        
        .example pre {
            background: rgba(255, 255, 255, 0.6);
            padding: 20px;
            border: 1px solid rgba(169, 178, 185, 0.15);
            border-radius: 4px;
            overflow-x: auto;
            font-size: 13px;
            line-height: 1.8;
            color: #1A2A3A;
            font-family: "Noto Serif SC", "Source Han Serif SC", serif;
        }
        
        .divider {
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(169, 178, 185, 0.3), transparent);
            margin: 50px 0;
        }
        
        @media (max-width: 768px) {
            body {
                padding: 20px 10px;
            }
            
            .container {
                padding: 30px;
            }
            
            h1 {
                font-size: 28px;
                letter-spacing: 4px;
            }
            
            textarea {
                min-height: 300px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>中文论文 一键排版</h1>
            <p class="subtitle">智能化学术文档生成 · 一键转换为规范格式</p>
        </div>
        
        <div class="form-group">
            <label for="journal">选择期刊格式</label>
            <select id="journal">
                <option value="default">默认格式</option>
                <option value="计算机学报">计算机学报</option>
                <option value="软件学报">软件学报</option>
            </select>
        </div>
        
        <div class="form-group">
            <label for="paper">输入论文内容</label>
            <textarea id="paper" placeholder="请输入论文内容，格式示例：

论文标题
作者：张三，李四
单位：某某大学
摘要：本文介绍了...
关键词：人工智能；机器学习；深度学习

一、引言
引言内容...

二、相关工作
相关工作内容...

[1] 参考文献1
[2] 参考文献2"></textarea>
        </div>
        
        <button class="btn" onclick="downloadWord()">生成并下载Word文档</button>
        
        <div class="loading" id="loading">
            正在生成Word文档，请稍候...
        </div>
        
        <div class="divider"></div>
        
        <div class="info">
            <h4>格式规范</h4>
            <p>• <strong>页面设置</strong>：上边距3.5cm，下边距2.5cm，左右边距2.5cm</p>
            <p>• <strong>行间距</strong>：1.5倍行距</p>
            <p>• <strong>一级标题</strong>：四号黑体，加粗，左对齐</p>
            <p>• <strong>二级标题</strong>：小四号黑体，加粗，左对齐</p>
            <p>• <strong>三级标题</strong>：小四号宋体，加粗，左对齐</p>
            <p>• <strong>正文</strong>：小四号宋体，首行缩进2字符</p>
            <p>• <strong>参考文献</strong>：GB/T 7714-2015顺序编码制</p>
        </div>
        
        <div class="example">
            <h3>输入格式说明</h3>
            <pre>论文标题
作者：作者1，作者2
单位：作者单位
摘要：论文摘要内容
关键词：关键词1；关键词2；关键词3

一、引言
引言内容段落1
引言内容段落2

二、相关工作
相关工作内容

[1] 参考文献1
[2] 参考文献2</pre>
        </div>
    </div>
    
    <script>
        async function downloadWord() {
            const paper = document.getElementById('paper').value;
            const journal = document.getElementById('journal').value;
            const btn = document.querySelector('.btn');
            const loading = document.getElementById('loading');
            
            if (!paper.trim()) {
                alert('请输入论文内容');
                return;
            }
            
            btn.disabled = true;
            loading.classList.add('active');
            
            try {
                const response = await fetch('/api/format', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        text: paper,
                        journal: journal
                    })
                });
                
                if (!response.ok) {
                    throw new Error('生成失败');
                }
                
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = 'formatted_paper.docx';
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);
                
                alert('Word文档已生成并下载！');
            } catch (error) {
                alert('生成失败：' + error.message);
            } finally {
                btn.disabled = false;
                loading.classList.remove('active');
            }
        }
    </script>
</body>
</html>
'''


@app.route('/')
def index():
    """主页"""
    return render_template_string(HTML_TEMPLATE)


@app.route('/api/format', methods=['POST'])
def format_paper():
    """格式化论文API"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        journal = data.get('journal', 'default')
        
        if not text:
            return jsonify({'error': '请提供论文内容'}), 400
        
        agent = PaperFormatterAgent(journal_name=journal)
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.docx') as tmp:
            tmp_path = tmp.name
        
        agent.format_text(text, tmp_path)
        
        return send_file(
            tmp_path,
            as_attachment=True,
            download_name='formatted_paper.docx',
            mimetype='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/journals', methods=['GET'])
def get_journals():
    """获取支持的期刊列表"""
    return jsonify({'journals': list(JOURNAL_FORMATS.keys())})


if __name__ == '__main__':
    print("论文排版Agent Web界面启动中...")
    print("请在浏览器中访问: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
