from abc import ABC, abstractmethod

# Estratégia base (abstrata)
class RouteStrategy(ABC):
    @abstractmethod
    def estimate(self, distance_km: float) -> dict:
        pass


# Estratégias concretas
class CarStrategy(RouteStrategy):
    def estimate(self, distance_km: float) -> dict:
        speed = 60
        return {
            "mode": "Carro",
            "speed": f"{speed} km/h",
            "time_min": round(distance_km / speed * 60, 1)
        }


class PublicTransportStrategy(RouteStrategy):
    def estimate(self, distance_km: float) -> dict:
        speed = 30
        return {
            "mode": "Transporte Público",
            "speed": f"{speed} km/h",
            "time_min": round(distance_km / speed * 60 + 10, 1)
        }


class BikeStrategy(RouteStrategy):
    def estimate(self, distance_km: float) -> dict:
        speed = 15
        return {
            "mode": "Bicicleta",
            "speed": f"{speed} km/h",
            "time_min": round(distance_km / speed * 60, 1)
        }


class WalkStrategy(RouteStrategy):
    def estimate(self, distance_km: float) -> dict:
        speed = 5
        return {
            "mode": "A pé",
            "speed": f"{speed} km/h",
            "time_min": round(distance_km / speed * 60, 1)
        }


class GPSContext:
    def __init__(self):
        self._strategy: RouteStrategy | None = None

    def set_strategy(self, strategy: RouteStrategy):
        self._strategy = strategy

    def estimate_time(self, distance_km: float) -> dict:
        if not self._strategy:
            raise ValueError("Estratégia não definida")
        return self._strategy.estimate(distance_km)
