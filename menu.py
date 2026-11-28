from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, hub_menu, run_task, multitask
import saida1, saida2, saida3, saida4, saida5, saida6, saida7, saida8, saida9, saida10, setup, bateria

hub = PrimeHub()

async def esperar_botao_central():
    """ 
    Espera o botão central ser solto (após o clique inicial) 
    e depois espera por um NOVO clique para parar.
    """
    while any(hub.buttons.pressed()):
        await wait(10)
    
    while Button.CENTER not in hub.buttons.pressed():
        await wait(10)
    
    while any(hub.buttons.pressed()):
        await wait(10)

async def menu_principal():
    programselect = 1
    hub.display.char(str(programselect // 1))

    hub.system.set_stop_button(Button.BLUETOOTH)

    main = True
    while main:
        pressed = []
        # Espera um botão ser pressionado
        while not any(pressed):
            pressed = hub.buttons.pressed()
            await wait(10)

        # Espera todos os botões serem liberados
        while any(hub.buttons.pressed()):
            await wait(10)
        
        #Se pressionou o da direita, vai pra próxima saída
        if Button.RIGHT in pressed:
            programselect = programselect + 1
            if programselect == 10:
                programselect = 1
            hub.display.char(str(programselect // 1))

        #Se pressionou o da esquerda, volta para a saída anterior
        if Button.LEFT in pressed:
            programselect = programselect - 1
            if programselect == 0:
                programselect = 9




                
            hub.display.char(str(programselect // 1))

        # Se pressionou o botão do meio, identifica qual saída foi selecionada
        if Button.CENTER in pressed:
            saida_para_executar = None
            if programselect == 1:
                saida_para_executar = saida1.main()
            elif programselect == 2:
                saida_para_executar = saida2.main()
            elif programselect == 3:
                saida_para_executar = saida3.main()
            elif programselect == 4:
                saida_para_executar = saida4.main()
            elif programselect == 5:
                saida_para_executar = saida5.main()
            elif programselect == 6:
                saida_para_executar = saida6.main()
            elif programselect == 7:
                saida_para_executar = saida7.main()
            elif programselect == 8:
                saida_para_executar = saida8.main()
            elif programselect == 9:
                saida_para_executar = saida10.main()
            if saida_para_executar:
                # Executa as duas tarefas e a primeira que acabar cancela também a outra
                # Assim, se o botão central for apertado, a saída em execução para
                await multitask(saida_para_executar, esperar_botao_central(), race=True)

            # Avança o seletor para o próximo programa
            programselect = programselect + 1
            if programselect == 10:
                programselect = 1
            hub.display.char(str(programselect // 1))

run_task(menu_principal())
