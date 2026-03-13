
import pandas as pd
import pyautogui
import time
link="https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.PAUSE=0.7
pyautogui.press("win")
pyautogui.write("brave")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(3)
pyautogui.click(x=630, y=374)
pyautogui.write("cruzeiro6x1@gmail.com")
pyautogui.press("tab")
pyautogui.write("senha123456")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(3)

produtos=pd.read_csv("D:\Meu Drive\estudos\curso python hashtag\aula 1\produtos.csv")

for linha in produtos.index:
    pyautogui.click(x=552, y=259)
    pyautogui.write(str(produtos.loc[linha , "codigo"]))
    pyautogui.press("tab")

    pyautogui.write(str(produtos.loc[linha , "marca"]))
    pyautogui.press("tab")

    pyautogui.write(str(produtos.loc[linha , "tipo"]))
    pyautogui.press("tab")

    pyautogui.write(str(produtos.loc[linha , "categoria"]))
    pyautogui.press("tab")

    pyautogui.write(str(produtos.loc[linha , "preco_unitario"]))
    pyautogui.press("tab")

    pyautogui.write(str(produtos.loc[linha , "custo"]))
    pyautogui.press("tab")    

    obs = produtos.loc[linha , "obs"]

    if not pd.isna(obs):
        pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(5000)