from pybricks.hubs import PrimeHub
from pybricks.parameters import Stop
from pybricks.tools import wait, run_task
import setup as s

async def main():
    try:
        # Pega a voltagem em milivolts (ex: 7400)
        voltage_mv = s.hub.battery.voltage()
        
        # Converte para volts (ex: 7.4)
        voltage_v = voltage_mv / 1000
        
        # Cria a string para exibir (ex: "7.4V")
        # :.1f formata para 1 casa decimal
        texto_bateria = "{:.1f}V".format(voltage_v)
        
        print("Bateria: " + texto_bateria)
        
        # Mostra no display. O loop permite que fique visível 
        # até você apertar o botão central para sair.
        while True:
            await s.hub.display.text(texto_bateria, on=500, off=100)
            # O 'await' no display.text já espera a animação, 
            # mas um pequeno wait extra é bom para estabilidade.
            await wait(100)

    except GeneratorExit:
        # Isso acontece quando você aperta o botão central no menu
        pass
    
    finally:
        # Limpa o display e para tudo ao sair
        s.hub.display.off()
        s.move.stop()
        s.motor_A.stop()
        s.motor_C.stop()
        s.motor_D.stop()