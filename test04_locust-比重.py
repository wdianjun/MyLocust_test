from locust import HttpUser, task, between

# 1.定义任务集和任务
class Task(HttpUser):
    # 设置 用户间 最小延迟时间 单位s
    wait_time = between(1, 2)

    # 访问首页 - 任务（会被自动调用）
    @task(3)
    def index(self):
        result = self.client.get("/?index")  # 此行代码相当于 requests.Session().get()
        print(result.text)  # 打印响应内容

    @task(2)
    def login(self):
        result = self.client.get("/?login")  # 此行代码相当于 requests.Session().get()
        print(result.text)  # 打印响应内容

    @task(1)
    def search(self):
        result = self.client.get("/?search")  # 此行代码相当于 requests.Session().get()
        print(result.text)  # 打印响应内容

    # 指定主机地址
    host = "http://www.baidu.com"
