import streamlit as st
from core.decompose import decompose
from core.orchestrate import build_batches
from core.exporter import to_markdown, to_json, generate_test_stub

st.set_page_config(page_title="需求拆解 Agent", layout="wide")
st.title("需求拆解 Agent")
st.caption("把产品需求拆成适合编程 Agent 执行的工程任务，按依赖编排并行批次，并生成测试桩。")

requirement = st.text_area("粘贴产品需求", height=160,
                           placeholder="例如：做一个登录功能，支持手机号+验证码")

if st.button("拆解需求", type="primary"):
    if not requirement.strip():
        st.warning("请先输入需求")
    else:
        st.session_state["plan"] = build_batches(decompose(requirement))

plan = st.session_state.get("plan")
if plan:
    st.subheader("工程任务清单")
    for t in plan.tasks:
        with st.expander("%s · %s" % (t.id, t.title), expanded=True):
            st.markdown("**目标**：" + t.goal)
            st.markdown("**上下文**：" + t.context)
            if t.constraints:
                st.markdown("**技术约束**：" + "；".join(t.constraints))
            if t.acceptance:
                st.markdown("**验收标准**：" + "；".join(t.acceptance))
            st.markdown("**验证方法**：" + t.verification)
            st.markdown("**依赖**：" + (", ".join(t.depends_on) or "无"))

    st.subheader("并行执行批次")
    for i, b in enumerate(plan.batches, 1):
        st.write("批次 %d（可并行）：%s" % (i, ", ".join(b)))

    st.subheader("导出")
    c1, c2, c3 = st.columns(3)
    c1.download_button("下载 Markdown", to_markdown(plan), file_name="tasks.md")
    c2.download_button("下载 JSON", to_json(plan), file_name="tasks.json")
    c3.download_button("下载测试桩", generate_test_stub(plan), file_name="test_generated.py")
