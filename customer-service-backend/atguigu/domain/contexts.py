"""
定义两个数据模型
业务流程
系统流程
取业务流程的核心交集字段
"""
from dataclasses import field, dataclass, asdict
from typing import Any

#业务上下文
@dataclass
class TaskContext:
    """
    业务流程的上下文，运行期间某一个业务流程的信息
    """
    flow_id: str #业务流程ID
    step_id: str #某个业务流程的步骤ID
    slots: dict[str, Any] = field(default_factory=dict) #流程的槽位信息,需要用户提供的信息？
    #默认值？

    #转换成字典
    def to_dict(self) -> dict[str, Any]:
        return {
            "flow_id": self.flow_id,
            "step_id": self.step_id,
            "slots": dict(self.slots),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "TaskContext":
        return cls(
            flow_id=data["flow_id"],
            step_id=data["step_id"],
            slots=data.get("slots"),
        )

#系统上下文
#基类
@dataclass(slots=True)
class SystemContext:
    """
    系统流程的运行上下文模版
    """
    system_flow_id: str #系统流程id，不同阶段
    system_step_id: str #系统流程步骤id，对应流程不同步骤

    #基类提供方法，供子类实现（子类转字典，字典对象转子类对象）
    def to_dict(self) -> dict[str, Any]:
        return asdict(self) #转字典的api，其他todict也能简化

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SystemContext":
        #？？提供流程id，获取对应的子类？
        clz = SYSTEM_CONTEXT_TO_CLASS[data["system_flow_id"]]
        #解包
        return clz(**data)

#几个流程子类
@dataclass(slots=True)
class StartSystemContext(SystemContext):
    """
    开启业务流程时先触发
    """
    started_flow_id: str #具体开启的业务流程ID
    started_flow_name: str  # 具体开启的业务流程名称

@dataclass(slots=True)
class InterruptSystemContext(SystemContext):
    """
    流程中断时触发
    中断一个业务流程，开始另一个流程的开场白
    """
    interrupted_flow_id: str    #被中断的业务流程ID
    interrupted_flow_name: str  # 被中断的业务流程名称
    started_flow_id: str        #开启新的的业务流程ID
    started_flow_name: str      # 开启新的的业务流程名称

@dataclass(slots=True)
class ResumedSystemContext(SystemContext):
    """
    恢复流程时触发
    之前中断过，开了别的流程，回头找旧流程继续
    """
    resumed_flow_id: str #中断的业务流程ID
    resumed_flow_name: str  # 中断的业务流程名称

@dataclass(slots=True)
class CanceledSystemContext(SystemContext):
    """
    取消流程时触发
    取消已经开启的业务流程
    """
    canceled_flow_id: str #取消的业务流程ID
    canceled_flow_name: str  # 取消的业务流程名称

#收集流程时触发
@dataclass(slots=True)
class CollectedSystemContext(SystemContext):
    """
    收集流程时触发
    业务流程补充槽位信息时触发
    收集用户填写的槽位的名字
    """

    response: dict[str, Any] #{"text":"请告诉我你的订单号。"}
    slot_name: str           #槽位名称

#？？？
SYSTEM_CONTEXT_TO_CLASS: dict[str, Any] = {
    "system_task_started": StartSystemContext,
    "interrupt": InterruptSystemContext,
    "system_task_resume": ResumedSystemContext,
    "cancel": CanceledSystemContext,
    "system_collect_infomation": CollectedSystemContext,
}
