from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s


async def main():
    try:
        s.move.settings(straight_speed=200,straight_acceleration=400)
        
        #s.andar(575,v_max=950, v_min=300, acel=500, desacel=500, kp=2.5, kd=4)
        await multitask(andar(),levantabaixa())
        await s.motor_C.run_angle(-1000,1300,Stop.HOLD)
        #await s.move.straight(45,Stop.BRAKE)
        await s.motor_D.run_angle(400,100,Stop.HOLD)
        await s.andar(-135,v_max=200, v_min=100, acel=100, desacel=200, kp=3, kd=5)
        #s.motor_D.run_angle(-200,200,Stop.BRAKE)
        #await wait(88)
        await s.motor_E.run_angle(400,-150,Stop.BRAKE)
        await s.move.straight(-94,Stop.BRAKE)
        await s.motor_D.run_angle(-200,200,Stop.BRAKE)

        await wait(20)

        
        await s.motor_F.run_angle(950,-120,Stop.BRAKE)
        s.move.settings(straight_speed=950,straight_acceleration=1000)
        #await s.motor_E.run_angle(950,-210,Stop.BRAKE)
        await s.move.straight(-250,Stop.BRAKE)
    
    except GeneratorExit:
        pass
    finally:
        s.move.stop() 
        s.motor_E.stop()
        s.motor_F.stop()
        s.motor_C.stop()
        s.motor_D.stop() 


async def levantabaixa():
    await s.motor_D.run_angle(200,94,Stop.BRAKE)

async def andar():
    await s.andar(575,v_max=950, v_min=300, acel=500, desacel=500, kp=2.5, kd=4)