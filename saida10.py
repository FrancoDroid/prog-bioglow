from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=800,straight_acceleration=400)
        await s.move.straight(720,Stop.BRAKE)
        await s.motor_F.run_angle(600,165)
        await s.movesec(500, 1000)
        await s.motor_C.run_angle(-400, 400)
        await s.motor_C.run_angle(-100, 100)
        #await s.motor_F.run_angle(100, 400)

    except GeneratorExit:
        pass
    finally:
        s.move.stop() 
        s.motor_E.stop()
        s.motor_F.stop()
        s.motor_C.stop()
        s.motor_D.stop()