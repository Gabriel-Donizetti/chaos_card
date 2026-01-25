class CardRegistry:
    _registry = {}

    @classmethod
    def register(cls, name, card_cls):
        cls._registry[name] = card_cls

    @classmethod
    def create(cls, name, **kwargs):
        if name not in cls._registry:
            raise ValueError("Unknown card")
        return cls._registry[name](**kwargs)

    @property
    def registry(self):
        return self._registry
