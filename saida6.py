from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s


async def main():
    try:
        s.move.settings(straight_speed=200,straight_acceleration=400)
        s.motor_D.run_angle(200,106,Stop.BRAKE)
        await s.andar(570,v_max=800, v_min=300, acel=100, desacel=60, kp=2.5, kd=4)
        #s.andar(200,v_max=900, v_min=300, acel=300, desacel=100, kp=2.7, kd=4)

        #await wait(20)
        #s.girar_pivo(s.motor_E,41,v_max=500, acel=400, desacel=500, kp=2.7, kd=3.3)
       # await wait(20)
       # s.girar_pivo(s.motor_F,41,v_max=500, acel=400, desacel=500, kp=2.7, kd=3.3)
        #await wait(20)

        #s.andar(283,v_max=900, v_min=300, acel=300, desacel=100, kp=3.2, kd=4)
        await s.motor_C.run_angle(-1000,1300,Stop.HOLD)
        await s.move.straight(47,Stop.BRAKE)
        await s.motor_D.run_angle(400,100,Stop.HOLD)
        await s.andar(-140,v_max=200, v_min=100, acel=300, desacel=200, kp=3, kd=5)
        #s.motor_D.run_angle(-200,200,Stop.BRAKE)
        #await wait(88)
        await s.motor_E.run_angle(400,-125,Stop.BRAKE)
        await s.move.straight(-70,Stop.BRAKE)
        await s.motor_D.run_angle(-200,200,Stop.BRAKE)
        
        #s.move.straight(-36,Stop.BRAKE)
        #await s.motor_D.run_angle(-550,160,Stop.COAST)

        s.move.settings(straight_speed=900,straight_acceleration=400)
        await s.move.straight(-300,Stop.BRAKE)
    
    except GeneratorExit:
        pass
    finally:
        s.move.stop() 
        s.motor_E.stop()
        s.motor_F.stop()
        s.motor_C.stop()
        s.motor_D.stop() 

