from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=500,straight_acceleration=700)
        s.move.straight(840,Stop.BRAKE)
        await wait(800)
        await s.motor_C.run_time(950,1100,Stop.HOLD)
        await s.motor_C.run_time(950,1500)
        await wait(100)
        s.move.settings(straight_speed=950)
        await s.move.straight(-735,Stop.BRAKE)
        s.motor_C.run_time(950,500)
        await s.motor_E.run_angle(-800,170)
       




    except GeneratorExit:
        pass
    finally:
        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()
