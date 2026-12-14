from .models import Task, Plan
from .llm import call_llm

PROMPT = ("把下面的产品需求拆解为工程任务，输出JSON："
          '{"tasks":[{"title":"","goal":"","context":"",'
          '"constraints":[],"acceptance":[],"verification":"",'
          '"depends_on":[],"files":[]}]}'
          "\n需求：%s")


def _mock_tasks(requirement: str):
    return [
        Task(id="T1", title="搭建数据模型与接口契约",
             goal="定义核心数据结构与模块接口，作为后续开发基础",
             context="需求：" + requirement[:40] + "；需先约定数据结构，避免并行开发冲突",
             constraints=["与现有架构兼容", "字段命名统一 snake_case"],
             acceptance=["数据结构定义完整", "接口契约文档化"],
             verification="运行单元测试，模型序列化/反序列化通过",
             depends_on=[], files=["core/models.py"]),
        Task(id="T2", title="实现核心业务逻辑",
             goal="基于 T1 的数据结构实现需求对应的核心功能",
             context="依赖 T1 的数据模型与接口",
             constraints=["不引入未审批的第三方依赖", "关键路径加日志"],
             acceptance=["主流程功能可用", "异常分支有兜底"],
             verification="pytest 覆盖主流程与边界用例",
             depends_on=["T1"], files=["core/decompose.py"]),
        Task(id="T3", title="补充测试与交付",
             goal="补齐单元测试并准备 PR 交付",
             context="依赖 T2 完成的功能",
             constraints=["核心模块覆盖率不低于 80%", "遵循 PR 模板"],
             acceptance=["CI 全绿", "PR 描述完整"],
             verification="CI 流水线自动跑 pytest 通过",
             depends_on=["T2"], files=["tests/"]),
    ]


def decompose(requirement: str) -> Plan:
    data = call_llm(PROMPT % requirement)
    if data and data.get("tasks"):
        tasks = []
        for i, t in enumerate(data["tasks"], 1):
            tasks.append(Task(
                id=t.get("id", "T%d" % i), title=t.get("title", "任务%d" % i),
                goal=t.get("goal", ""), context=t.get("context", ""),
                constraints=t.get("constraints", []),
                acceptance=t.get("acceptance", []),
                verification=t.get("verification", ""),
                depends_on=t.get("depends_on", []),
                files=t.get("files", [])))
    else:
        tasks = _mock_tasks(requirement)
    return Plan(requirement=requirement, tasks=tasks)
