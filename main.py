# 用from 调用 
from weather_logic import get_weather
 
# # 必须用 print 打印出来，你才能在终端看到结果
# result = get_weather()
# print("天气情况是：", result)

try:
    print("正在启动程序")
    data = get_weather()
    print("天气情况是：", data)
except KeyboardInterrupt:
    print("程序被手动终止")

def load_config():
    try:
        # 故意读取一个不存在的文件
        with open("config.txt", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        # 这里就是工程化的体现：给用户友好的提示，而不是报错崩溃
        print("【警告】：未发现 config.txt，将使用默认配置运行。")
        return "Default Config"
    except Exception as e:
        print(f"【严重错误】：读取配置时发生未知错误：{e}")
        return None

config = load_config()
print("配置信息：", config)