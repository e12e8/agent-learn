# 写一个函数get_weather（） 返回sunny 打印在控制台
def get_weather():
    try: 
        return "sunny" 
    except Exception as e:
        print("接口调用失败：{e}")
        return "未知错误"
    finally:
        print("天气接口请求尝试结束")

if __name__ == "__main__":
    # 只有当你直接运行 api.py 时，下面这段才会执行
    # 当你在 main.py 里 import 它时，下面这段会被忽略
    print("正在测试 api.py 模块...")
    print(get_weather())