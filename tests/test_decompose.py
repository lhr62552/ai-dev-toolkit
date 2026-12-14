from core.decompose import decompose
from core.orchestrate import build_batches
from core.exporter import to_markdown, to_json, generate_test_stub


def test_decompose_returns_tasks():
    plan = decompose("做一个登录功能，支持手机号+验证码")
    assert len(plan.tasks) >= 1


def test_batches_are_ordered():
    plan = build_batches(decompose("做一个登录功能"))
    ids = [tid for b in plan.batches for tid in b]
    assert set(ids) == {t.id for t in plan.tasks}
    pos = {tid: i for i, b in enumerate(plan.batches) for tid in b}
    for t in plan.tasks:
        for dep in t.depends_on:
            assert pos[dep] < pos[t.id]


def test_exporters_not_empty():
    plan = build_batches(decompose("做一个登录功能"))
    assert "任务清单" in to_markdown(plan)
    assert "tasks" in to_json(plan)
    assert "def test_" in generate_test_stub(plan)
