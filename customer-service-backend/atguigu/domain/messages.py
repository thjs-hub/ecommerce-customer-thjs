"""
用户消息、机器消息数据模型

"""
from dataclasses import dataclass , field
from enum import Enum
from typing import Any


class MessageType(Enum):#继承枚举类
    TEXT = "text"
    OBJECT = "object"




"""
对于存放数据、做数据模型的类，
使用 @dataclass 装饰修饰类后，在类体中直接罗列成员变量、标注类型、设置默认值，
装饰器会自动生成 __init__ 构造方法；省去手动编写冗长的 __init__ 代码，实例创建调用更简洁。
省略：
def __init__(self, id: str, type: str, title: str | None = None):
        self.id = id
        self.type = type
        self.title = title
        
装饰器不能乱加，对于包含方法的普通类、工具类不适用。

attributes: dict = {}：所有实例共用同一个字典，修改一个实例会污染其他实例（可变默认值陷阱）
field(default_factory=dict)：每次创建新对象，自动生成一个全新空字典，互不干扰，是 dataclass 字典 / 列表默认值标准写法
"""


@dataclass(slots = True)
#类方法装饰器；slots=True：加快访问速度，减少内存开销
class FocusedObject:
    """
    卡片
    """
    id: str #订单类型卡片代表订单编号A20260410001 商品类型卡片代表商品ID SKU10002
    type: str #order\product
    title: str | None = None
    attributes: dict = field(default_factory=dict)#存放其他属性

    #实例对象转字典
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "type": self.type,
            "title": self.title,
            "attributes": dict(self.attributes)#浅拷贝，数据隔离

        }

    @classmethod #类方法装饰器
    def from_dict(cls, data: dict[str,Any]) -> "FocusedObject":#前向引用（还没定义先引用，加引号，避免循环引用，另外两种方式）
        return cls(
            id=data["id"],
            type=data["type"],
            title=data.get("title"), #用get，取不到时候返回None
            attributes=dict(data.get("attributes"))
        )





@dataclass(slots= True)
class UserMessage:
    """
    用户消息
    """
    sender_id: str #发送者id,用户ID，必填参数
    message_id: str #消息ID，必填参数,自己生成传入uuid
    type: MessageType #消息类型，文本、对象类型(卡片）
    text: str | None = None #可选
    object: FocusedObject | None = None #可选

    #实例对象转字典
    def to_dict(self) -> dict[str, Any]:
        return {
            "sender_id": self.sender_id,
            "message_id": self.message_id,
            "type": self.type.value,
            "text": self.text,
            "object": self.object.to_dict() if self.object else None
        }

    @classmethod #类方法装饰器
    def from_dict(cls, data: dict[str, Any]) -> "UserMessage":
        return cls(
            sender_id=data["sender_id"],
            message_id=data["message_id"],
            type=MessageType(data["type"]),
            text=data.get("text"),
            object=FocusedObject.from_dict(data["object"]) if data.get("object") else None
        )


@dataclass(slots= True)
class BotMessage:
    """
    机器回复的消息
    """
    text: str | None = None #机器回复的文本，一定有值
    object: FocusedObject | None = None #留作扩展

    #实例对象转字典
    def to_dict(self) -> dict[str, Any]:
        return {
            "text": self.text,
            "object": self.object.to_dict() if self.object else None
        }

    @classmethod #类方法装饰器
    def from_dict(cls, data: dict[str, Any]) -> "BotMessage":
        return cls(
            text=data.get("text"),#取不到时候返回None，保险起见
            object=FocusedObject.from_dict(data["object"]) if data.get("object") else None
        )