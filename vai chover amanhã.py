import requests

base = "https://api.open-meteo.com/v1"
campo = "precipitation_probability_max"
params = {
    "latitude": -8.05,
    "longitude": -34.88,
    "daily": campo,
    "timezone": "America/Recife",
    "forecast_days": 2,
}
resposta = requests.get(
    base + "/forecast",
    params=params,
)
dados = resposta.json()

diario = dados["daily"]
chances = diario[campo]
amanha = chances[1]

if amanha >= 50:
    print("Leve o guarda-chuva")
else:
    print("Pode ir sem guarda-chuva")
