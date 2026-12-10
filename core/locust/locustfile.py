from locust import HttpUser, task

class HelloWorldUser(HttpUser):

    @task
    def product_list(self):
        self.client.get("/shop/product/صثب/detail/")
