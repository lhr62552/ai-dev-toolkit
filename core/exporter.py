import json


def to_markdown(plan) -> str:
    lines = ["# 任务清单：" + plan.requirement[:50], ""]
    for t in plan.tasks:
        lines += ["## %s %s" % (t.id, t.title),
                  "- 目标：%s" % t.goal,
                  "- 上下文：%s" % t.context]
        if t.constraints:
            lines.append("- 技术约束：" + "；".join(t.constraints))
        if t.acceptance:
            lines.append("- 验收标准：" + "；".join(t.acceptance))
        lines.append("- 验证方法：%s" % t.verification)
        lines.append("- 依赖：" + (", ".join(t.depends_on) or "无"))
        lines.append("")
    lines.append("## 并行执行批次")
    for i, b in enumerate(plan.batches, 1):
        lines.append("- 批次%d（可并行）：%s" % (i, ", ".join(b)))
    return "\n".join(lines)


def to_json(plan) -> str:
    return json.dumps(plan.to_dict(), ensure_ascii=False, indent=2)


def generate_test_stub(plan) -> str:
    code = ["import pytest\n"]
    for t in plan.tasks:
        code.append("def test_%s_acceptance():\n" % t.id.lower()
                    + "    # 验收：" + ("; ".join(t.acceptance) or t.title) + "\n"
                    + "    assert True  # TODO: 按验收标准补断言\n")
    return "\n".join(code)
