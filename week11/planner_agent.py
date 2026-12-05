# planner_agent.py  第十一次课 Plan‑then‑Execute 先规划后执行智能体
import argparse
from weekpath import add_week_path
add_week_path()

from llm import llm
from rag_qa import retrieve

PLAN_PROMPT = "把《%s》的备课拆成 4 个有序步骤：定教学要点 / 写教学目标 / 出教案框架 / 配 3 道练习。只输出步骤列表。"

def main(lesson:str, auto_confirm:bool=False, prefer:str="local"):
    # 1.生成计划
    plan = llm.ask(PLAN_PROMPT % lesson, prefer=prefer)
    # 解析计划，去除序号、顿号，过滤空行
    steps = [s.strip(" 0123456789.、") for s in plan.splitlines() if s.strip()]

    print("=====生成备课计划=====")
    for idx, s in enumerate(steps,1):
        print(f"{idx}. {s}")

    # 2.获取知识库上下文
    ctx = retrieve(lesson)

    outputs = []
    # 3.逐步骤执行，带人工确认点
    for step in steps:
        prompt = f"资料：\n{ctx}\n\n按步骤执行：{step}"
        out = llm.ask(prompt, prefer=prefer)
        outputs.append(f"【{step}】\n{out}")

        if not auto_confirm:
            print(f"\n[待人工确认] {step}\n{out}\n---")

    # 全部结果汇总输出
    print("\n========全部备课输出汇总========")
    for item in outputs:
        print(item)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cloud", action="store_true", help="使用云端模型")
    parser.add_argument("--auto", action="store_true", help="关闭人工确认，自动执行全部步骤")
    parser.add_argument("lesson", nargs='?', default="愚公移山", help="备课课文名称")
    args = parser.parse_args()
    prefer_mode = "cloud" if args.cloud else "local"
    main(lesson=args.lesson, auto_confirm=args.auto, prefer=prefer_mode)
