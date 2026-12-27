# AI中文备课助手
项目简介：面向国际中文教师的轻量化备课工具，基于Streamlit + DeepSeek API，支持上传课文文档做RAG知识库，一键生成对外汉语备课方案，包含教学目标、生词、语法、课堂活动、课后练习。

## 环境依赖
python == 3.10+
streamlit
python-dotenv

安装命令
```bash
pip install streamlit python-dotenv

## 启动步骤
1. 在项目根目录新建 `.env` 文件
写入：
DEEPSEEK_API_KEY = 你的密钥
2. 运行程序
streamlit run app.py

## 功能说明
1. 选择模型：云端 DeepSeek
2. 知识库 RAG：可上传 txt 文本作为课文素材
3. 输入课文主题，一键生成完整备课教案
4. 输出内容：教学目标、重难点、生词释义、语法讲解、课堂互动、作业设计

## 注意事项
- .env 文件不要上传到 Git 仓库！里面包含密钥
- 仅用于课程 Capstone 作业，不商用
- 支持文本知识库，暂不支持语音功能