import datetime


class Logger:
    def __init__(self, cls):
        self.cls = cls

    def __call__(self, *args, **kwargs):
        instance = self.cls(*args, **kwargs)
        log_message = f"[{datetime.datetime.now()}] Created instance of {self.cls.__name__}\n"

        with open("app.log", "a", encoding="utf-8") as f:
            f.write(log_message)

        print(f"---Log: {self.cls.__name__} initialized ---")
        return instance
