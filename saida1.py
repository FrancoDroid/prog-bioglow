from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=500,straight_acceleration=700)
        await s.move.straight(818,Stop.BRAKE)
        await s.motor_C.run_time(950,2500)
        s.move.settings(straight_speed=950)
        await s.move.straight(-755,Stop.BRAKE)
        await s.motor_E.run_angle(-800,130)
       




    except GeneratorExit:
        pass
    finally:
        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()
