from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, hub_menu, run_task, multitask


hub = PrimeHub()
#define todos os motores
motor_C = Motor(Port.C, Direction.CLOCKWISE, None, True, 5)
motor_D = Motor(Port.D, Direction.CLOCKWISE, None, True, 5)
motor_F = Motor(Port.F, Direction.CLOCKWISE, None, True, 5)
motor_E = Motor(Port.E, Direction.COUNTERCLOCKWISE, None, True, 5)
#define os sensores de cor
leftcolorsensor = ColorSensor(Port.A)
rightcolorsensor = ColorSensor(Port.B)


move = DriveBase(motor_E,motor_F,62.4,134)
move.use_gyro(True)
move.settings(straight_speed=315)

#defina a função de mover por segundos
async def movesec(speed, time):
    move.drive(speed, 0)
    await wait(time)
    move.stop()

#define a função de mover até ver luz refletida
async def moveuntilline(speed, reference):
    move.drive(speed, 0)  # começa andar
    # repete até detectar a linha
    while True:
        result = await rightcolorsensor.reflection()
        if  result <= reference:
            move.stop()  # parou quando detectou
            break



# 100% = 1050 deg/s
# 10% = 105 deg/s
# 30% = 315 deg/s
# 100% = 10000 deg²/s