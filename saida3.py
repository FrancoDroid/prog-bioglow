from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s 

async def main():
    try:
        s.motor_C.run_angle(-1000,1000)
        
        await s.andar(120,v_max=500, v_min=100, acel=200, desacel=500, kp=2, kd=3.5)
        await wait(50)
        await s.girar_pivo(s.motor_E,23,v_max=500, acel=300, desacel=500, kp=4, kd=2.5)
        await wait(50)
        await s.andar(535,v_max=900, v_min=200, acel=300, desacel=500, kp=2, kd=5)
        await wait(50)
       
        s.motor_C.run_angle(2000,1100,Stop.HOLD,False)
        await s.girar_pivo(s.motor_F,25,v_max=300, acel=300, desacel=300, kp=4, kd=2.5)
        await s.andar(200,v_max=500, v_min=200, acel=500, desacel=200, kp=2, kd=5)
        s.move.drive(1200,-150)
        await wait(1000)
        
        await multitask(arvorizinha(),arvorizao())
        s.move.stop()
        
        await wait(50)
        await s.andar(-230,v_max=900, v_min=300, acel=100, desacel=500, kp=2, kd=6)
        await wait(50)
        await s.motor_F.run_angle(700,-110)
        #await s.girar_pivo(s.motor_F,-30,v_max=900, acel=500, desacel=500, kp=5, kd=2.5)
        await wait(50)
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
    await s.motor_D.run_angle(200,700,Stop.HOLD)
    await s.motor_D.run_angle(-1000,700,Stop.HOLD)
    await s.motor_D.run_angle(1000,700,Stop.HOLD)

async def arvorizao():
    await s.motor_C.run_angle(-700,4500,Stop.HOLD)
    await wait(100)
    await s.motor_C.run_angle(1000,2400,Stop.HOLD)
