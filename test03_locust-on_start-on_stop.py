from locust import HttpUser, task, between

# 1.定义任务集和任务
class Task(HttpUser):
    def on_start(self):
        print("开始执行任务集")
    def on_stop(self):
        print("结束执行任务集")
    # 设置 用户间 最小延迟时间 单位s
    wait_time = between(1, 2)

    # 访问首页 - 任务（会被自动调用）
    @task
    def index(self):
        result = self.client.get("/")  # 此行代码相当于 requests.Session().get()
        # print(result.text)  # 打印响应内容

    # 指定主机地址
    host = "http://www.baidu.com"
