import asyncio
import time

async def fetch_user_data(user_id: int) -> dict:
    """模拟异步数据获取（如API调用）"""
    print(f"[{time.strftime('%X')}] 开始获取用户 {user_id} 数据...")
    await asyncio.sleep(1.5)  # 模拟网络延迟
    print(f"[{time.strftime('%X')}] 完成用户 {user_id} 数据获取")
    return {"id": user_id, "name": f"用户{user_id}", "status": "active"}

async def main():
    """主协程：并发获取多个用户数据"""
    print(f"[{time.strftime('%X')}] 主程序启动")
    
    # 创建并发任务（非阻塞式）
    tasks = [
        fetch_user_data(1001),
        fetch_user_data(1002),
        fetch_user_data(1003)
    ]
    
    # 等待所有任务完成
    results = await asyncio.gather(*tasks)
    
    # 处理结果
    print(f"\n[{time.strftime('%X')}] 所有数据获取完成:")
    for res in results:
        print(f" - {res['name']} 状态: {res['status']}")

if __name__ == "__main__":
    # 启动事件循环（Python 3.7+ 标准方式）
    print("="*50)
    print("Agent开发学习计划 - 第一步：异步编程基础")
    print("="*50)
    asyncio.run(main())
    print("\n✅ 异步基础示例执行完毕！下一步建议：")
    print("1. 尝试修改sleep时间观察执行顺序")
    print("2. 添加错误处理（try/except in async）")
    print("3. 阅读asyncio官方文档第1-3章")