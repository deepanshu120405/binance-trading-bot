from binance.client import Client

API_KEY = "mS71tLDyCd9R0E77ViGLKcLdJboqSrdQnF1bvQ1LYmBL00KxJqYoXNDbzcCNSD5C"
SECRET_KEY = "yWsLI3iFXifQO2d8l8XcrzvL3QEktqiZg8w3YcQy113ib9uzqvxcZow2MdHeRskt"

client = Client(
    API_KEY,
    SECRET_KEY,
    testnet=True
)

try:

    info = client.futures_account_balance()

    print("Connected Successfully!")

except Exception as e:

    print("Error:", e)