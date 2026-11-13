from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=800,straight_acceleration=400,turn_acceleration=300)
        
        await s.move.straight(210,Stop.BRAKE)
        await s.move.turn(-45,Stop.BRAKE)
        await s.move.straight(800,Stop.BRAKE)
        await s.move.arc(radius=-600,angle=40,then=Stop.BRAKE)



    except GeneratorExit:
        pass
    finally:
        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()

