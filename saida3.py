from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s 

async def main():
    try:
        s.motor_C.run_angle(-1000,1000)
        
        await s.andar(120,v_max=500, v_min=200, acel=200, desacel=500, kp=2.7, kd=3)
        await wait(100)
        await s.girar_pivo(s.motor_E,23,v_max=500, acel=300, desacel=500, kp=4, kd=2.5)
        await wait(100)
        await s.andar(520,v_max=900, v_min=200, acel=300, desacel=500, kp=2.7, kd=3)
        await wait(100)
       
        s.motor_C.run_angle(1000,1000,Stop.HOLD,False)
        await s.girar_pivo(s.motor_F,23,v_max=500, acel=500, desacel=500, kp=4, kd=2.5)
        await s.andar(100,v_max=500, v_min=200, acel=500, desacel=1000, kp=2.7, kd=3)
        
        s.move.drive(1000,0)
        await multitask(arvorizinha(),arvorizao())
        s.move.stop()
        
        """
        for i in range(5):
            await s.andar(-15,v_max=500, v_min=200, acel=500, desacel=500, kp=3, kd=3)
            await wait(10)
            await s.andar(15,v_max=900, v_min=500, acel=500, desacel=500, kp=3, kd=3)
        """

        await wait(100)
        await s.andar(-230,v_max=900, v_min=300, acel=100, desacel=500, kp=3, kd=6)
        await wait(100)
        await s.girar_pivo(s.motor_F,-30,v_max=900, acel=500, desacel=500, kp=5, kd=2.5)
        await wait(100)
        await s.andar(-570,v_max=900, v_min=600, acel=1000, desacel=700, kp=3, kd=6)
    
    except GeneratorExit:
        pass
    finally:
        s.move.stop() 
        s.motor_E.stop()
        s.motor_F.stop()
        s.motor_C.stop()
        s.motor_D.stop()

async def arvorizinha():
    await s.motor_D.run_angle(1000,700,Stop.HOLD)
    await s.motor_D.run_angle(-1000,700,Stop.HOLD)

async def arvorizao():
    await s.motor_C.run_angle(-1000,4100,Stop.HOLD)
    await wait(100)
    await s.motor_C.run_angle(1000,1500,Stop.HOLD)
