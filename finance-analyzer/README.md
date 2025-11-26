# 家庭财务智能分析系统

基于 Vue.js 3 + ECharts + Parallax 的家庭财务智能分析系统，提供财务数据分析和AI建议。

## ✨ 核心功能

- 📊 财务数据可视化
- 🤖 AI 驱动的财务分析
- 💡 智能建议和洞察
- 📈 支出分类统计
- 🔒 数据完全本地化

## 🚀 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- Parallax 已安装并运行 DeepSeek R1 模型

### 安装步骤

1. 克隆仓库
```bash
git clone https://github.com/yourusername/finance-analyzer.git
cd finance-analyzer
```

2. 安装后端依赖
```bash
cd backend
pip install -r requirements.txt
```

3. 安装前端依赖
```bash
cd ../frontend
npm install
```

4. 启动后端
```bash
cd backend
python main.py
```

5. 启动前端（新终端）
```bash
cd frontend
npm run dev
```

访问 http://localhost:5173

## 📖 使用指南

1. **添加交易**
   - 输入日期、描述、金额
   - 选择收入或支出
   - 点击"添加"

2. **AI 分析**
   - 添加多条交易后
   - 点击"AI 分析财务"
   - 查看统计、图表和AI建议

3. **查看结果**
   - 总收入/支出/结余统计
   - 支出分类饼图
   - AI 生成的洞察和建议

## 🛠 技术栈

- **AI 引擎**: Parallax + DeepSeek R1
- **后端**: Python FastAPI
- **前端**: Vue.js 3
- **图表**: ECharts

## 📁 项目结构

```
finance-analyzer/
├── backend/
│   ├── main.py
│   └── services/
│       ├── parallax_client.py
│       └── finance_analyzer.py
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   └── main.js
│   └── package.json
└── README.md
```

## 🎯 隐私保护

- ✅ 所有财务数据存储在本地
- ✅ AI 推理完全离线
- ✅ 不上传任何数据到云端

## 📝 License

MIT License

