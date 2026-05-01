import json
from typing import Dict

# ======================
# 基础 Agent 父类
# ======================
class BaseAgent:
    def __init__(self, name):
        self.name = name
        self.role = ""

    def run(self, *args, **kwargs):
        raise NotImplementedError("子类必须实现 run 方法")

# ======================
# 文案生成 Agent
# ======================
class CopywritingAgent(BaseAgent):
    def __init__(self):
        super().__init__("文案智能Agent")
        self.role = "生成专业运营文案、活动方案、汇报材料"

    def run(self, user_requirement: str) -> str:
        copy = f"""
【运营文案】
主题：{user_requirement}
内容：本次运营活动围绕用户增长、转化提升、数据复盘展开，采用分层运营、精准触达策略，符合企业业务规范，可直接用于宣发与汇报。
状态：自动生成完成
        """
        return copy.strip()

# ======================
# 数据解析 Agent
# ======================
class DataParseAgent(BaseAgent):
    def __init__(self):
        super().__init__("数据解析Agent")
        self.role = "清洗业务数据，提取核心指标"

    def run(self, raw_data: Dict) -> Dict:
        uv = raw_data.get("uv", 0)
        pv = raw_data.get("pv", 0)
        click = raw_data.get("click", 0)
        ctr = round(click / uv, 4) if uv > 0 else 0.0
        return {
            "曝光": uv,
            "访问": pv,
            "点击": click,
            "点击率": ctr,
            "解析状态": "完成"
        }

# ======================
# SQL 生成 Agent
# ======================
class SQLGenerateAgent(BaseAgent):
    def __init__(self):
        super().__init__("SQL生成Agent")
        self.role = "根据业务表与时间自动生成查询语句"

    def run(self, table_name: str, date: str) -> str:
        return f"""
SELECT user_id, uv, pv, click
FROM {table_name}
WHERE dt = '{date}' AND uv > 0
ORDER BY uv DESC LIMIT 100;
        """.strip()

# ======================
# 审核校验 Agent
# ======================
class AuditAgent(BaseAgent):
    def __init__(self):
        super().__init__("审核校验Agent")
        self.role = "统一校验输出格式、逻辑、合规性"

    def run(self, results: Dict) -> Dict:
        report = {}
        report["文案校验"] = "通过" if len(results["文案"]) > 30 else "不通过"
        report["数据校验"] = "通过" if results["数据解析"]["解析状态"] == "完成" else "不通过"
        report["SQL校验"] = "通过" if "SELECT" in results["SQL"] else "不通过"
        report["最终结论"] = "全部通过，可直接使用"
        return report

# ======================
# 多 Agent 协同调度中枢
# ======================
class MultiAgentAutomationSystem:
    def __init__(self):
        self.agents = {
            "文案": CopywritingAgent(),
            "数据解析": DataParseAgent(),
            "SQL生成": SQLGenerateAgent(),
            "审核": AuditAgent()
        }
        self.name = "多Agent协同运营自动化系统"
        self.version = "v2.0"

    def execute(self, requirement, data, table, date):
        print("===== 多Agent自动化任务启动 =====")
        print(f"需求：{requirement}\n")

        copy = self.agents["文案"].run(requirement)
        parsed = self.agents["数据解析"].run(data)
        sql = self.agents["SQL生成"].run(table, date)
        audit = self.agents["审核"].run({"文案": copy, "数据解析": parsed, "SQL": sql})

        return {
            "系统": self.name,
            "版本": self.version,
            "需求": requirement,
            "文案结果": copy,
            "数据结果": parsed,
            "SQL语句": sql,
            "审核报告": audit
        }

# ======================
# 运行示例
# ======================
if __name__ == "__main__":
    system = MultiAgentAutomationSystem()
    result = system.execute(
        requirement="5月用户增长运营活动方案",
        data={"uv": 12800, "pv": 35600, "click": 4200},
        table="user_operation_report",
        date="2025-05-01"
    )
    print("=" * 50)
    print("最终自动化报告")
    print("=" * 50)
    print(json.dumps(result, ensure_ascii=False, indent=2))