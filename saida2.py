from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task
import setup as s

async def main():
    try:
        await wait(300)
        s.move.settings(straight_speed=445)
        await s.move.straight(250, Stop.HOLD)
        await s.move.turn(125,Stop.HOLD)
        #await s.motor_C.run_angle(315, 215)
        await s.move.straight(-400, Stop.HOLD)
        await s.move.turn(125,Stop.HOLD)
        #await s.motor_C.run_angle(315, 190)
        await s.movesec(210,1300) #faz missão 6 com funil
        await s.multitask(silo(),argola()) #faz as missões 5, 7 e 8
        await s.move.straight(-135, Stop.HOLD)
        await s.motor_C.run_angle(-315, 300)
        s.move.settings(straight_speed=1050)
        await s.move.straight(-550, Stop.HOLD)#volta para base

    except GeneratorExit:
        pass
    finally:
        s.move.stop()
        s.motor_C.stop()
        s.motor_D.stop()
        s.motor_E.stop()
        s.motor_F.stop()

async def silo():
    await s.motor_D.run_angle(-945,110)
    await s.motor_D.run_angle(840,100)
    await s.motor_D.run_angle(-945,100)
    await s.motor_D.run_angle(840,100)
    await s.motor_D.run_angle(-945,100)
    await s.motor_D.run_angle(840,100)
    await s.motor_D.run_angle(-945,100)
    await s.motor_D.run_angle(840,110)

async def argola():
    await s.motor_A.run_angle(840, 1750)
    await s.motor_A.run_angle(-840, 1750)
    