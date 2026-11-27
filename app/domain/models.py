from dataclasses import dataclass


# Season keys used throughout the bot
SEASON_WINTER = "winter"       # З (Зима) +5..0°C
SEASON_M5 = "m5"               # М-5     0..-5°C
SEASON_M10_M15 = "m10_m15"     # М-10/М-15  -5..-15°C

SEASON_LABELS = {
    SEASON_WINTER: "❄️ Зима (З)",
    SEASON_M5: "🥶 М-5",
    SEASON_M10_M15: "🧊 М-10/М-15",
}


@dataclass
class ConcretePrice:
    full_label: str
    short_label: str
    price_winter: int
    price_m5: int
    price_m10_m15: int

    def get_price(self, season: str) -> int:
        """Return price for the given season key."""
        if season == SEASON_M5:
            return self.price_m5
        if season == SEASON_M10_M15:
            return self.price_m10_m15
        return self.price_winter


@dataclass
class DeliveryPrice:
    distance_km: int
    price_per_cube: int
