import requests
from bs4 import BeautifulSoup

url = "https://pt.wikipedia.org/"

proxies = {
    "http": "http://rsbarbara.sene:Barbara24%40@10.15.54.158:8080",
    "https": "http://rsbarbara.sene:Barbara24%40@10.15.54.158:8080",
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

try:
    resposta = requests.get(url, proxies=proxies, headers=headers, timeout=20)
    resposta.raise_for_status()

    soup = BeautifulSoup(resposta.text, "html.parser")

    titulo = soup.find("h1")
    if titulo:
        print("Título da página:", titulo.get_text(strip=True))

    # Exemplo: pegando os títulos das notícias em destaque
    for noticia in soup.select("h3"):
        texto = noticia.get_text(strip=True)
        if texto:
            print("-", texto)

except requests.exceptions.RequestException as erro:
    print("Erro ao acessar o site:", erro)
