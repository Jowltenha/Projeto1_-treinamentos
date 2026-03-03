import pyautogui 
import pandas as pd
import time

pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.press("win")
pyautogui.write("edge")
pyautogui.press("enter")

## Passo 1: Entrar no sistema da empresa
pyautogui.click(x=167, y=56)
pyautogui.hotkey("ctrl" + "A")
pyautogui.press("backspace")
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(3)

## Passo 2: Fazer login
pyautogui.click(x=673, y=367)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("1234556")
pyautogui.click(x=955, y=533)
time.sleep(4)

# Passo 3: Abrir a base de dados
tabela = pd.read_csv("produtos.csv")
print(tabela)

# Passo 4: Cadastrar 1 prouduto
for linha in tabela.index:
    pyautogui.click(x=666, y=253)
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)

    pyautogui.press("tab")
# MARCA
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
# TIPO
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
# CATEGORIA
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
# PRECO
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
# CUSTO
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
# OBS
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(5000)

# Passo 5: Repetir o processo de cadastro até o fim