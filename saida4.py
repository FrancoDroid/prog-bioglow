from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask
import setup as s

async def main():
    try:
        
        await s.move.straight(650,Stop.BRAKE)
        await s.motor_F.run_angle(500,140,Stop.HOLD)
        await s.move.straight(250,Stop.BRAKE)
        await s.move.turn(-52,Stop.BRAKE)
        await s.movesec(1000,1000)
        await s.motor_C.run_angle(-1000,600,Stop.HOLD)
        await wait(250)
        await s.motor_C.run_angle(1000,500,Stop.HOLD)
        await wait(250)
        await s.move.straight(-40,Stop.BRAKE)
        await s.move.turn(-95,Stop.BRAKE)
        await multitask(abaixa(),anda())
        await s.motor_D.run_angle(-1000,600,Stop.HOLD)
        await s.motor_E.run_angle(500,100,Stop.HOLD)

        


        

        

        
 
    except GeneratorExit:
        pass
    finally:

        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()

async def abaixa():
    await s.motor_C.run_angle(1000,600,Stop.HOLD)
async def anda():
    await s.move.straight(-350,Stop.BRAKE)

