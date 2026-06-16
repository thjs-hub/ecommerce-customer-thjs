"""
http客户端
异步
"""
import asyncio

from httpx import AsyncClient
http_client : AsyncClient | None =  None #?

def init_http_client():
    global http_client
    http_client = AsyncClient(timeout=120)

#销毁客户端
async def dispose_http_client():
    await http_client.aclose()


# ... existing code ...

async def main():
    init_http_client()

    # 先获取 API 文档中定义的可用端点
    print("=== 测试 API 根路径 ===")
    response = await http_client.get(url="http://62.234.174.222:18081/")
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.text[:500]}")

    print("\n=== 测试 orders 列表 ===")
    response = await http_client.get(url="http://62.234.174.222:18081/orders")
    print(f"状态码: {response.status_code}")
    if response.status_code == 200:
        try:
            data = response.json()
            print(f"数据: {data}")
        except Exception as e:
            print(f"JSON 解析失败: {e}")
    else:
        print(f"响应: {response.text[:500]}")

    print("\n=== 测试特定订单 ===")
    response = await http_client.get(url="http://62.234.174.222:18081/orders/A20260410001")
    print(f"状态码: {response.status_code}")
    if response.status_code == 200:
        try:
            data = response.json()
            print(f"数据类型: {type(data)}")
            print(f"数据内容: {data}")
        except Exception as e:
            print(f"JSON 解析失败: {e}")
    else:
        print(f"响应: {response.text[:500]}")

    await dispose_http_client()


# ... existing code ...
# async def main():
#     init_http_client()
    # #使用get方法发起请求
    # response = await http_client.get(url="http://62.234.174.222:18081/A20260410001/orders")
    # print(response.status_code)
    # print(response.text)
    # print(type( response.json()))

if __name__ == "__main__":
    asyncio.run(main())















