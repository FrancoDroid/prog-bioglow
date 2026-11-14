from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=500,straight_acceleration=800)
        await s.move.straight(-380,Stop.BRAKE)
        #await s.motor_F.run_angle(-400,180,Stop.BRAKE)
        #await s.motor_E.run_angle(-400,160,Stop.BRAKE)
        await s.movesec(-600,300)
        await s.motor_D.run_angle(150,150)
        s.move.settings(straight_speed=200,straight_acceleration=500)
        await s.move.straight(100,Stop.BRAKE)
        s.move.settings(straight_speed=800,straight_acceleration=500)
        await s.move.straight(350,Stop.BRAKE)
    except GeneratorExit:
        pass
    finally:
        s.move.stop() 
        s.motor_E.stop()
        s.motor_F.stop()
        s.motor_C.stop()
        s.motor_D.stop()