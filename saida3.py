from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s 

async def main():
    try:
        await s.andar(-140,v_max=500, v_min=300, acel=500, desacel=500, kp=2.9, kd=6)
        await wait(20)
        await s.girar_pivo(s.motor_F,-20,v_max=900, acel=400, desacel=500, kp=5, kd=2.5)
        await wait(20)
        await s.andar(-585,v_max=900, v_min=300, acel=800, desacel=700, kp=2.7, kd=6)
        await wait(20)
    
        await s.girar_pivo(s.motor_E,-20,v_max=900, acel=400, desacel=500, kp=5, kd=2.5)
        await wait(50)
        await s.andar(-70,v_max=700, v_min=300, acel=500, desacel=1000, kp=2.7, kd=6)
        await s.movesec(-150,2000)
        await multitask(arvorizinha(),arvorizao())
        await wait(50)

        await s.andar(260,v_max=900, v_min=300, acel=500, desacel=500, kp=3, kd=6)
        await s.girar_pivo(s.motor_E,25,v_max=900, acel=1000, desacel=700, kp=5, kd=3)
        await s.andar(535,v_max=900, v_min=600, acel=1000, desacel=700, kp=3, kd=6)
    
    except GeneratorExit:
        pass
    finally:
        s.move.stop() 
        s.motor_E.stop()
        s.motor_F.stop()
        s.motor_C.stop()
        s.motor_D.stop()

async def arvorizinha():
    await s.motor_C.run_angle(1000,700,Stop.HOLD)
    await s.motor_C.run_angle(-1000,700,Stop.HOLD)

async def arvorizao():
    await s.motor_D.run_angle(-1000,4500,Stop.HOLD)