from services.mandates.base import MandateGenerator


class MandateFactory:
    _registry: dict[str, type[MandateGenerator]] = {}

    @classmethod
    def register(cls, generator_cls: type[MandateGenerator]):
        instance = generator_cls()
        cls._registry[instance.name] = generator_cls

    @classmethod
    def get_generator(cls, name: str) -> MandateGenerator:
        if name not in cls._registry:
            available = list(cls._registry.keys())
            raise ValueError(f'Unknown mandate: {name}. Available: {available}')
        return cls._registry[name]()

    @classmethod
    def list_available(cls) -> list[str]:
        return list(cls._registry.keys())
