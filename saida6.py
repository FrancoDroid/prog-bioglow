from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
import setup as s

async def main():
    try:
        await wait(300)
        await s.move.straight(-210, Stop.HOLD)
        await s.motor_B.run_angle(-210,260)
        await s.move.straight(-170, Stop.HOLD)#entrega os artefatos no forum 
        await s.move.straight(150, Stop.HOLD)
        await s.motor_C.run_angle(315,120)
        s.move.settings(straight_speed=420)
        await s.move.straight(-740, Stop.HOLD)
        await s.move.turn(-30)
        await s.motor_A.run_angle(700,600)#desce o "braço"
        await s.move.straight(190, Stop.HOLD)
        await s.motor_A.run_angle(-1050,600)#levanta a estatua 
        
    except GeneratorExit:
        pass
    finally:
        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()
