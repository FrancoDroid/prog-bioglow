from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s

async def main():
    try:
        s.move.settings(straight_speed=900,straight_acceleration=500)
        await s.move.straight(730,Stop.BRAKE)
        await s.motor_F.run_angle(600,170)
        await s.movesec(500, 1000)
        
        await s.motor_C.run_angle(-700, 240)
        await s.motor_C.run_angle(-70, 160)
        await wait(1800)
        await s.motor_C.run_angle(100, 160)
        await s.motor_C.run_angle(950, 240)
        
        s.move.settings(straight_speed=150,straight_acceleration=400)
        await s.move.straight(-30,Stop.BRAKE)
        await s.motor_F.run_angle(-400,555)
        await s.move.straight(-120,Stop.BRAKE)
        await s.motor_D.run_angle(-600, 500)

        s.move.settings(straight_speed=800,straight_acceleration=400)
        await s.move.straight(310,Stop.BRAKE)
        await s.motor_F.run_angle(-450,170)
        await s.movesec(-200, 700)

        await wait(500)

        
        await s.motor_E.run_angle(600,200)
        s.move.settings(straight_speed=-950,straight_acceleration=950)
        await s.move.straight(400,Stop.BRAKE)
        await s.motor_E.run_angle(600,200)
        await s.move.straight(400,Stop.BRAKE)
        
        
        
        #await s.motor_F.run_angle(100, 400)


    except GeneratorExit:
        pass
    finally:
        s.move.stop() 
        s.motor_E.stop()
        s.motor_F.stop()
        s.motor_C.stop()
        s.motor_D.stop()