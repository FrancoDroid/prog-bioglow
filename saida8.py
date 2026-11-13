from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch , multitask
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=900,straight_acceleration=600)
        await s.move.straight(350,Stop.BRAKE) 
        await s.move.straight(-350,Stop.COAST) 
    except GeneratorExit:
        pass
    finally:
        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()



