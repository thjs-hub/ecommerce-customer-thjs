"""
引擎对象
session对象，操作数据库
sqlalchemy,python和数据库连接的包
"""

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy import text

from atguigu.config.settings import settings#注意导包别导错
# 数据库引擎对象
engine:AsyncEngine | None = None
# 数据库会话工厂对象
session_factory:async_sessionmaker[AsyncSession] | None = None

# 初始化数据库引擎
async def init_db_engine():
    global engine, session_factory
    # 创建数据库链接引擎,地址，异步链接mysql数据库
    # engine = create_async_engine("mysql+aiomysql://root:hzk686868@62.234.174.222:3306/customer_service?charset=utf8mb4",
    #                              echo=True)
    engine = create_async_engine(settings.database_url, echo=True)#开启控制台sql日志打印

    #创建异步会话工厂实例，传入引擎，参数：避免“当前会话内所有查询出来的实体对象会被过期失效”关闭自动刷新，总之异步环境下设为false
    session_factory = async_sessionmaker(engine,expire_on_commit=False)


#销毁数据库引擎
async def dispose_engine():
    await engine.dispose()

async def main():
    await init_db_engine() #初始化数据库引擎
    async with session_factory() as session:#创建数据库会话对象

        result= await session.execute(text("select 1"))#text防止sql注入
        print(result.fetchone())#获取结果第一行数据
    # await dispose_engine()

import asyncio

if __name__ == "__main__":
    asyncio.run(main())

#目前跑不通，服务器的数据库没有建







