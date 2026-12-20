from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

def automatizar(link, evento_login, evento_parar):

    
    navegador = None
    try:
        navegador = webdriver.Chrome()
        navegador.get(link)
        while not evento_login.is_set() and not evento_parar.is_set():
            sleep(0.5)

        while not evento_parar.is_set():
            

            quadro = navegador.find_element(By.ID, "quadro")
            navegador.switch_to.frame(quadro)
            play = navegador.find_element(By.ID, "play")
            video = navegador.find_element(By.ID, "meu_video")
            pausado = video.get_property("paused")

            if pausado == True:
                play.click()

            duracao = video.get_property("duration")
            print(duracao)

            tempo_atual = video.get_property("currentTime")
            print(tempo_atual)

            terminou = video.get_property("ended")

            while terminou == False and not evento_parar.is_set():
                tempo_atual = video.get_property("currentTime")
                terminou = video.get_property("ended")
                print(tempo_atual)
                sleep(5)

            if evento_parar.is_set():
                print("Automação interrompida")
                break

            print("O video terminou")

        
            navegador.switch_to.default_content()
            botao = navegador.find_elements(By.ID, "proximo")

            if len(botao) != 0:
                print("Botão encontrado")
                if botao[0].is_displayed() and botao[0].is_enabled():
                    botao[0].click()
                    sleep(5)
                else:
                    print("Botao indisponivel")
                    break
            else:
                print("Botão não encontrado")
                break


    except Exception as erro:
        print(f"Ocorreu um erro: {erro}")

    finally:
        if navegador is not None:
            navegador.quit()