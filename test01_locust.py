from locust import TaskSet,HttpLocust, task

# 1.定义任务集和任务
class Task(TaskSet):
  # 访问首页 - 任务（会被自动调用）
  @task
  def index(self):
    result = self.client.get("/") #此行代码相当于 requests.Session().get()
    print(result.text) #打印响应内容

# 2.定义用户行为
class User(HttpLocust):
  # 绑定任务
  task_set = Task # 注意：Task后没有括号

  # 设置 用户间 最小延迟时间 单位ms
  min_wait = 1000
  # 设置 用户间 最大延迟时间 单位ms
  max_wait = 2000
  # 指定主机地址
  host = "https://tlias-stu.boxuegu.com"
