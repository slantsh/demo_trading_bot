from bot.client import ClientLayer


class OrderManager:
    def __init__(self):
        self.client_instance: ClientLayer = ClientLayer()

    def place_order(self, **kwargs):
        if kwargs["type"] in ("LIMIT", "STOP"):
            kwargs["timeInForce"] = "GTC"
        return self.client_instance.create_order(**kwargs)
