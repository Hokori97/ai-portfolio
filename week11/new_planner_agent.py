# planner_agent.py 【课后作业2版本：增加计划审阅环节】
import argparse
from weekpath import add_week_path
add_week_path()

from llm import llm
from rag_qa import retrieve

PLAN_PROMPT = "把《%s》的备课拆成 4 个有序步骤：定教学要点 / 写教学目标 / 出教案框架 / 配 3 道练习。只输出步骤列表。"

def main(lesson:str, auto_confirm:bool=False, prefer:str="local"):
    # 1.生成计划
    plan = llm.ask(PLAN_PROMPT % lesson, prefer=prefer)
    steps = [s.strip(" 0123456789.、") for s in plan.splitlines() if s.strip()]

    print("=====【计划审阅环节】生成备课计划=====")
    for idx, s in enumerate(steps,1):
        print(f"{idx}. {s}")

    # --------新增：计划人工审阅确认--------
    if not auto_confirm:
        input("\n>>>请审阅上面的全部计划，确认无误后按回车继续执行；若计划错误可以终止程序修改。")

    # 2.获取知识库上下文
    ctx = retrieve(lesson)
    outputs = []

    #3.逐步骤执行
    for step in steps:
        prompt = f"资料：\n{ctx}\n\n按步骤执行：{step}"
        out = llm.ask(prompt, prefer=prefer)
        outputs.append(f"【{step}】\n{out}")
        if not auto_confirm:
            print(f"\n[待人工确认] {step}\n{out}\n---")

    # --------输出整理后的备课单--------
    print("\n====================《%s》备课单====================" % lesson)
    for item in outputs:
        print(item)
    print("====================================================")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cloud", action="store_true", help="使用云端模型")
    parser.add_argument("--auto", action="store_true", help="跳过计划审阅+每步确认，全自动执行")
    parser.add_argument("lesson", nargs='?', default="愚公移山", help="备课课文名称")
    args = parser.parse_args()
    prefer_mode = "cloud" if args.cloud else "local"
    main(lesson=args.lesson, auto_confirm=args.auto, prefer=prefer_mode)