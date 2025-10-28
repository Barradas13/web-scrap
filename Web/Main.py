from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import re

def iniciarDriver():
    options = webdriver.ChromeOptions()
    return webdriver.Chrome(options=options)

def criarURLBusca(perfil, rede):
    query = f"%40{perfil}+{rede}+profile"
    return f"https://duckduckgo.com/?q={query}&t=h_&ia=web"

def webScrapePerfil(perfil, rede):
    url = criarURLBusca(perfil, rede)
    
    print(url)

    driver = iniciarDriver()
    driver.get(url)

    time.sleep(3)

    elements = driver.find_elements(By.TAG_NAME, "li")

    followers_count = None

    for el in elements:
        print(el.text)
        text = el.text
        # Procura o bloco de texto que contém o nome do perfil exato
        if f"@{perfil}" in text and "Followers" in text:

            print(f"Encontrado texto relevante: {text}")

            # Extrai a quantidade de seguidores usando regex
            match = re.search(r"([\d.,KkMm]+)\s*Followers", text)
            if match:
                followers_count = match.group(1)
                break 

    driver.quit()

    return followers_count

if __name__ == "__main__":
    perfil = "anabarrads"
    rede = "tiktok"
    seguidores = webScrapePerfil(perfil, rede)
    if seguidores:
        print(f"O perfil @{perfil} no {rede} tem {seguidores} seguidores.")
    else:
        print(f"Não foi possível encontrar o número de seguidores para o perfil @{perfil} no {rede}.")
