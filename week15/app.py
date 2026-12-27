import streamlit as st
import os
import requests
from dotenv import load_dotenv

# 手动定位根目录
root_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
env_file = os.path.join(root_path, ".env")
load_dotenv(env_file)

DEEPSEEK_KEY = os.getenv("DEEPSEEK_API_KEY")

def call_deepseek(prompt: str):
    if not DEEPSEEK_KEY:
        return "错误：没有读到 DEEPSEEK_API_KEY，请检查根目录 .env 文件"
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }
    resp = requests.post("https://api.deepseek.com/v1/chat/completions", json=payload, headers=headers, timeout=60)
    if resp.status_code != 200:
        return f"API 调用失败：{resp.text}"
    return resp.json()["choices"][0]["message"]["content"]

# 简易 RAG 知识库
RAG_KNOWLEDGE = {
    "愚公移山": "《愚公移山》对外汉语教学参考：生词：愚公、移、山、年、苦；语法点：转折、因果；课堂活动：分组讨论故事道理。"
}

st.set_page_config(page_title="华文小助手 Capstone v2.0")
st.title("华文小助手 · 国际中文备课 Agent")

engine_mode = st.radio("选择引擎", ["云端优先", "本地优先"])
use_rag = st.checkbox("启用知识库 RAG", value=True)
text_input = st.text_input("输入课文名称", value="愚公移山")

if st.button("生成备课方案"):
    if engine_mode == "本地优先":
        st.warning("本地优先模式需要 Ollama，本版本暂未实现本地模型，请切换云端优先")
    else:
        context = ""
        if use_rag and text_input in RAG_KNOWLEDGE:
            context = f"【知识库参考资料】{RAG_KNOWLEDGE[text_input]}\n"
        prompt = context + f"你是对外汉语教师助手，请为课文《{text_input}》生成备课方案：教学目标、生词、语法点、课堂活动、课后练习。"
        with st.spinner("正在生成备课方案……"):
            result = call_deepseek(prompt)
        st.markdown("### 备课方案输出")
        st.write(result)
