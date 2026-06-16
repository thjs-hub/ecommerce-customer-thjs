"""
整个对话的完整信息（聚合根）
DDD领域数据模型
存储用户对话的完整信息

1.流程相关
2.卡片相关
3.会话相关，session会话 开启一次会话创建一个session对象，

pending_turn机制
数据不完整的对话turn不保存到数据库——缓冲区pending_turn,完整就提交，落盘，残缺就回滚
"""
from dataclasses import dataclass, field
from typing import Any

from atguigu.domain.contexts import TaskContext, SystemContext
from atguigu.domain.messages import UserMessage, BotMessage, FocusedObject


@dataclass(slots=True)
class Turn:
    """
    对话的轮次
    """
    turn_id:str #对话轮次标识
    user_message:UserMessage
    bot_message:list[BotMessage]

    def to_dict(self) -> dict[str, Any]:
        return {
            "turn_id": self.turn_id,
            "user_message": self.user_message.to_dict(),
            "bot_message": [bot_message.to_dict() for bot_message in self.bot_message],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Turn":
        return cls(
            turn_id=data["turn_id"],
            user_message=UserMessage.from_dict(data["user_message"]),
            bot_message=[BotMessage.from_dict(bot_message) for bot_message in data["bot_message"]],
        )

@dataclass(slots=True)
class Session:
    """
    会话
    会话超时重新创建session，可扩展：手动关闭
    """
    session_id:str          #会话标识
    started_at:float        #session开始时间
    last_activity_at:float  #session最后一次激活时间，用于超时判定
    closed_at:float | None = None   #session结束时间 有值代表已关闭，无值代表未关闭
    turns:list[Turn] = field(default_factory=list)#默认值工厂函数

    def to_dict(self) -> dict[str, Any]:
        return {
            "session_id": self.session_id,
            "started_at": self.started_at,
            "last_activity_at": self.last_activity_at,
            "closed_at": self.closed_at,
            "turns": [turn.to_dict() for turn in self.turns],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Session":
        return cls(
            session_id=data["session_id"],
            started_at=data["started_at"],
            last_activity_at=data["last_activity_at"],
            closed_at=data.get("closed_at"),
            turns=[Turn.from_dict(turn) for turn in data["turns"]],
        )

# 一个session中可以有多个turn

@dataclass(slots=True)
class DialogueState:
    """
    对话聚合根对象（每个用户都是独立的对话状态）

    1.流程相关字段(当前业务流程、当前系统流程、中断的业务流程）
    2.卡片相关字段
    3.会话相关字段
    """
    sender_id: str
    active_task: TaskContext | None = None  #当前业务流程,context中定义的类型
    interrupted_active_task: list[TaskContext] | None = field(default_factory=list)  #当前被中断的业务流程
    active_system_task: SystemContext | None = None #当前系统流程
    focused_object: FocusedObject | None = None #当前卡片对象
    sessions: list[Session] = field(default_factory=list)   #会话
    current_session_id: str | None = None   #当前会话id
    pending_turn: Turn | None = None    #缓存的对话轮次

    def to_dict(self) -> dict:
        """
        将DialogueState转换成字典
        """
        return {
            "sender_id": self.sender_id,
            "active_task": self.active_task.to_dict() if self.active_task else None,
            "interrupted_active_task": [task.to_dict() for task in self.interrupted_active_task],
            "active_system_task": self.active_system_task.to_dict() if self.active_system_task else None,
            "focused_object": self.focused_object.to_dict() if self.focused_object else None,
            "sessions": [session.to_dict() for session in self.sessions],
            "current_session_id": self.current_session_id,
            "pending_turn": self.pending_turn.to_dict() if self.pending_turn else None
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "DialogueState":
        """
        将字典转换成DialogueState
        """
        return cls(
            sender_id=data["sender_id"],
            active_task=TaskContext.from_dict(data["active_task"]) if data.get("active_task") else None,
            interrupted_active_task=[TaskContext.from_dict(task) for task in data["interrupted_active_task"]] if data.get("interrupted_active_task") else [],
            active_system_task=SystemContext.from_dict(data["active_system_task"]) if data.get("active_system_task") else None,
            focused_object=FocusedObject.from_dict(data["focused_object"]) if data.get("focused_object") else None,
            sessions=[Session.from_dict(session) for session in data["sessions"]],
            current_session_id=data["current_session_id"],
            pending_turn=Turn.from_dict(data["pending_turn"]) if data.get("pending_turn") else None
        )








































