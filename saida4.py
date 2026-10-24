from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask
import setup as s

async def main():
    try:
    
        s.move.settings(straight_speed=800,straight_acceleration=400)
        await s.move.straight(290,Stop.BRAKE)
        await s.move.turn(45,Stop.BRAKE)
        await s.move.straight(490,Stop.BRAKE)
        await s.motor_F.run_angle(800,375,Stop.BRAKE)
        await s.movesec(600,1000)
        s.motor_D.run_angle(600,600,Stop.HOLD,False)
        await s.motor_C.run_time(-800,1200,Stop.HOLD)
        await wait(250)
        await s.motor_C.run_time(800,1000,Stop.HOLD)
        await wait(250)
        await s.move.straight(-95,Stop.BRAKE)
        await s.move.turn(-90,Stop.BRAKE)
        await s.move.straight(-260,Stop.BRAKE)
        await s.motor_D.run_angle(-800,450,Stop.HOLD)
        s.motor_F.run_angle(-800,1200,Stop.BRAKE)
        await s.motor_E.run_angle(-600,900,Stop.BRAKE)

        
        

        

        

        
 
    except GeneratorExit:
        pass
    finally:

        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()


