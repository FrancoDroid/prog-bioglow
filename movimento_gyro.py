"""
movimento_gyro.py - SPIKE Prime / Pybricks 3.6.1, sem DriveBase.
Hub com botoes para cima e USB para a frente.

andar: distancia pelos encoders, direcao pelo gyro.
girar_eixo / girar_pivo / girar_arco: angulo final pelo gyro.
No arco, o raio define a proporcao das velocidades das rodas; derrapagem
pode alterar o raio real, mesmo quando o angulo final esta correto.

Angulos relativos ao inicio de CADA chamada; positivo = direita.
No arco com re=True, preserva-se a geometria original: o sentido do giro
tambem se inverte. Nao se normaliza o angulo para permitir giros > 180 graus.

Velocidade em graus/s da roda; aceleracao em graus/s² da roda.
KP/KD preservam os numeros antigos apenas como ponto de partida, NAO ajuste
validado. Agora atuam sobre erro de direcao/angulo. A derivada conserva a
escala por ciclo DT, compensando o tempo real entre amostras.

Deixe o robo parado sobre a mesa ao iniciar. A primeira chamada espera
imu.ready(), no maximo 5 segundos. Timeout de movimento freia e gera erro,
inclusive com parar=False. Excecoes tambem freiam os motores.
segurar=True mantem os motores em hold apos o movimento, enquanto o
programa continua rodando. Nao representa trava mecanica nem hold do gyro.
"""
# acel:
#   Menor = arrancada mais suave; demora mais para ganhar velocidade.
#   Maior = arrancada mais rapida; pode balancar a garra ou derrapar.
#
# desacel:
#   Menor = comeca a frear mais longe do destino, de forma suave.
#   Maior = freia mais perto do destino, com maior intensidade.
#
# v_max:
#   Menor = menor velocidade de cruzeiro.
#   Maior = maior velocidade de cruzeiro, se houver distancia e forca suficientes.
#
# acel e desacel: graus/s² da roda. v_max: graus/s da roda.


import umath as math
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction, Stop
from pybricks.tools import wait, StopWatch


# =============================================================================
# 1. HARDWARE
# =============================================================================

ev3 = PrimeHub()


motor_C = Motor(Port.C, Direction.CLOCKWISE, None, True)
motor_D = Motor(Port.D, Direction.CLOCKWISE, None, True)
motor_F = Motor(Port.F, Direction.CLOCKWISE, None, True)
motor_E = Motor(Port.E, Direction.COUNTERCLOCKWISE, None, True)



# =============================================================================
# 2. PARAMETROS FISICOS  (medidos no robo)
# =============================================================================

DIAMETRO_RODA = 62.4      # mm
ENTRE_EIXOS   = 131.0     # mm - distancia entre o centro das duas rodas

# mm que o robo anda para cada 1 grau de rotacao da roda
MM_POR_GRAU = math.pi * DIAMETRO_RODA / 360.0


# =============================================================================
# 3. PARAMETROS DE CONTROLE  (e aqui que voces ajustam o comportamento)
# =============================================================================

# --- Velocidades, em graus/segundo da roda ---
V_MAX = 700.0     # velocidade de cruzeiro em graus/segundo
V_MIN = 60.0      # velocidade minima. Se for 0, o robo "morre" antes de chegar.
                  # Se for alta demais, ele derrapa ao parar.

# --- Aceleracao, em graus/s^2 ---
# Valor ALTO  = arranque/parada brusca (rapido, mas derrapa e perde precisao)
# Valor BAIXO = suave (preciso, mas gasta mais tempo)
ACEL    = 900.0   # subida de velocidade
DESACEL = 1200.0  # descida. Costuma ser MAIOR que ACEL: freia mais rapido do
                  # que arranca, porque a precisao do ponto de parada importa mais.

# --- Ganhos do PD com gyro: precisam de ajuste no robo ---
KP = 2.5   # corrige o erro atual. Aumente se o robo sai torto.
KD = 8.0   # amortece. Aumente se o robo fica oscilando / "tremendo".

V_LIMITE = 900.0   # teto absoluto de velocidade enviada aos motores
DT = 5             # ms por ciclo do loop de controle


# =============================================================================
# 4. NUCLEO DE CONTROLE
# =============================================================================

def _sinal(x):
    if x > 0:
        return 1.0
    if x < 0:
        return -1.0
    return 0.0


def _limitar(valor, minimo, maximo):
    return max(minimo, min(maximo, valor))


def _perfil_velocidade(percorrido, total, v_max, v_min, acel, desacel):
    """
    Perfil de velocidade em funcao do progresso.

    Retorna a velocidade ideal para a posicao atual do movimento, usando
    a formula de cinematica  v = sqrt(2 * a * s).

    - No inicio, 'v_sobe' e pequena  -> limita a velocidade (esta acelerando)
    - No meio,   ambas sao grandes   -> vale v_max (cruzeiro)
    - No fim,    'v_desce' e pequena -> limita a velocidade (esta freando)
    """
    restante = max(total - percorrido, 0.0)
    v_sobe  = math.sqrt(2.0 * acel * max(percorrido, 0.0)) + v_min
    v_desce = math.sqrt(2.0 * desacel * restante) + v_min
    return max(v_min, min(v_max, v_sobe, v_desce))


# Tolerancia em graus do ROBO, nao da roda. Nao e precisao garantida.
ANGULO_TOL = 0.5
TEMPO_ESTAVEL = 100  # ms dentro da tolerancia antes de encerrar um giro
_gyro_preparado = False


def _preparar_gyro():
    global _gyro_preparado
    if _gyro_preparado:
        return
    motor_E.brake()
    motor_F.brake()
    relogio = StopWatch()
    while not ev3.imu.ready():
        if relogio.time() >= 5000:
            raise RuntimeError("Gyro nao calibrado: deixe o robo parado na mesa.")
        wait(20)
    _gyro_preparado = True


def _mover(alvo_esq, alvo_dir,
           v_max=None, v_min=None, acel=None, desacel=None,
           kp=None, kd=None, parar=True, segurar=False, timeout=10000):
    """Alvos em graus das rodas. Interfaces e unidades externas preservadas.

    Na reta, PD corrige a direcao e encoders encerram a distancia.
    Nos giros, PD aproxima o angulo final com velocidade limitada pela
    rampa; pode corrigir um pequeno excesso voltando no sentido contrario.
    O piso v_min pertence a rampa: o PD pode comandar menos perto do alvo.
    parar=False dispensa a estabilizacao final, para encadear movimentos.
    """
    v_max = V_MAX if v_max is None else v_max
    v_min = V_MIN if v_min is None else v_min
    acel = ACEL if acel is None else acel
    desacel = DESACEL if desacel is None else desacel
    kp = KP if kp is None else kp
    kd = KD if kd is None else kd
    if alvo_esq == 0 and alvo_dir == 0:
        return
    if not (0 <= v_min <= v_max and v_max > 0 and acel > 0
            and desacel > 0 and kp > 0 and kd >= 0 and timeout > 0):
        raise ValueError("Parametros invalidos de velocidade, rampa, PD ou timeout.")

    _preparar_gyro()
    motor_E.reset_angle(0)
    motor_F.reset_angle(0)
    heading_inicial = ev3.imu.heading()
    ref = max(abs(alvo_esq), abs(alvo_dir))
    frac_esq, frac_dir = alvo_esq / ref, alvo_dir / ref
    # Geometria diferencial: converte os alvos em angulo do robo.
    angulo_alvo = (alvo_esq - alvo_dir) * MM_POR_GRAU * 180 / (math.pi * ENTRE_EIXOS)
    reto = abs(angulo_alvo) < 1e-9
    tolerancia = min(ANGULO_TOL, abs(angulo_alvo) / 2) if not reto else 0
    if alvo_esq == 0:
        motor_E.hold()
    if alvo_dir == 0:
        motor_F.hold()
    erro_ant = 0 if reto else angulo_alvo
    relogio = StopWatch()
    tempo_ant = 0
    estavel_desde = None
    try:
        while True:
            agora = relogio.time()
            if agora >= timeout:
                raise RuntimeError("Timeout no movimento com gyro.")
            dt_ms = max(agora - tempo_ant, 1) if agora else DT
            tempo_ant = agora
            angulo = ev3.imu.heading() - heading_inicial
            if reto:
                progresso = (motor_E.angle() + motor_F.angle()) / (2 * alvo_esq)
                if progresso >= 1:
                    break
                v = _perfil_velocidade(progresso * ref, ref,
                                       v_max, v_min, acel, desacel)
                erro = -angulo
                derivada = (erro - erro_ant) * DT / dt_ms
                # Converte erro do robo em graus equivalentes de cada roda.
                fator = ENTRE_EIXOS / DIAMETRO_RODA
                correcao = (kp * erro + kd * derivada) * fator
                v_esq = v * frac_esq + correcao
                v_dir = v * frac_dir - correcao
            else:
                erro = angulo_alvo - angulo
                if abs(erro) <= tolerancia:
                    if not parar:
                        break
                    if estavel_desde is None:
                        estavel_desde = agora
                    if agora - estavel_desde >= TEMPO_ESTAVEL:
                        break
                else:
                    estavel_desde = None
                # Distancias equivalentes para a rampa, medidas pelo gyro.
                percorrido = max(angulo / angulo_alvo, 0) * ref
                restante = abs(erro / angulo_alvo) * ref
                limite = _perfil_velocidade(percorrido, percorrido + restante,
                                            v_max, v_min, acel, desacel)
                derivada = (erro - erro_ant) * DT / dt_ms
                # Comando escalar: preserva a proporcao do arco e a roda fixa.
                v = (kp * erro + kd * derivada) * ref / angulo_alvo
                v = _limitar(v, -limite, limite)
                v_esq, v_dir = v * frac_esq, v * frac_dir

            erro_ant = erro
            # Escala conjunta preserva a proporcao quando atingir V_LIMITE.
            escala = max(1, abs(v_esq) / V_LIMITE, abs(v_dir) / V_LIMITE)
            if alvo_esq != 0:
                motor_E.run(v_esq / escala)
            if alvo_dir != 0:
                motor_F.run(v_dir / escala)
            wait(DT)
    except BaseException:
        motor_E.brake()
        motor_F.brake()
        raise

    if parar:
        if segurar:
            motor_E.hold()
            motor_F.hold()
        else:
            motor_E.brake()
            motor_F.brake()


def _mm_para_graus(mm):
    return mm / MM_POR_GRAU


def andar(distancia_mm, **kw):
    """
    Anda em linha reta.

    distancia_mm > 0  -> frente
    distancia_mm < 0  -> re

    Exemplo:  andar(500)          # meio metro pra frente
              andar(-200)         # 20 cm de re
              andar(300, v_max=300)   # devagar, pra manobra fina
    """
    graus = _mm_para_graus(distancia_mm)
    _mover(graus, graus, **kw)


def girar_eixo(angulo_graus, **kw):
    """
    Gira no proprio eixo (as rodas giram em sentidos opostos).
    O centro do robo fica parado.

    angulo_graus > 0  -> gira para a DIREITA
    angulo_graus < 0  -> gira para a ESQUERDA

    Exemplo:  girar_eixo(90)     # quarto de volta pra direita
              girar_eixo(-180)   # meia volta pra esquerda
    """
    # Cada roda percorre o arco de um circulo de raio = metade do entre-eixos
    arco_mm = (ENTRE_EIXOS / 2.0) * math.radians(angulo_graus)
    graus = _mm_para_graus(arco_mm)
    _mover(graus, -graus, **kw)


def girar_arco(raio_mm, angulo_graus, re=False, **kw):
    """
    Gira descrevendo um arco de circulo. O raio e medido do centro do
    circulo ate o CENTRO DO ROBO (o meio do eixo das rodas).

    raio_mm       : raio do arco, sempre positivo
    angulo_graus  : > 0 curva para a DIREITA, < 0 para a ESQUERDA
    re            : True faz o mesmo arco andando de re

    Casos uteis:
        girar_arco(0, 90)            == girar_eixo(90)
        girar_arco(ENTRE_EIXOS / 2, 90)         -> pivo em cima da roda direita
                                        (raio = ENTRE_EIXOS/2, roda interna parada)
        girar_arco(300, 90)          -> curva ampla e suave
        girar_arco(50, 90)           -> curva fechada; a roda interna anda
                                        PARA TRAS (o codigo lida com isso sozinho)
    """
    sentido = 1.0 if angulo_graus >= 0 else -1.0
    ang_rad = math.radians(abs(angulo_graus))

    arco_externo = (raio_mm + ENTRE_EIXOS / 2.0) * ang_rad
    arco_interno = (raio_mm - ENTRE_EIXOS / 2.0) * ang_rad

    if sentido > 0:      # direita: roda esquerda e a externa
        mm_esq, mm_dir = arco_externo, arco_interno
    else:                # esquerda: roda direita e a externa
        mm_esq, mm_dir = arco_interno, arco_externo

    if re:
        mm_esq, mm_dir = -mm_esq, -mm_dir

    _mover(_mm_para_graus(mm_esq), _mm_para_graus(mm_dir), **kw)


def girar_pivo(motor_girando, angulo_graus, **kw):
    """
    Gira pivotando sobre uma roda, mantendo a outra em hold().

    motor_girando : motor_E (esquerda) ou motor_F (direita).
                    O motor informado e o que se move.
    angulo_graus  : positivo = direita; negativo = esquerda.
    **kw         : mesmos parametros de _mover(), como v_max, acel,
                   desacel, parar, segurar e timeout.

    No pivo, kp e kd controlam a aproximacao ao angulo medido pelo gyro.
    A roda movel percorre um arco de raio igual ao ENTRE_EIXOS inteiro.

        girar_pivo(motor_E, 90)   # esquerda avanca, direita fica parada
        girar_pivo(motor_F, 90)   # direita recua, esquerda fica parada
        girar_pivo(motor_E, -90)  # esquerda recua: giro para a esquerda
    """
    arco_mm = ENTRE_EIXOS * math.radians(angulo_graus)

    if motor_girando is motor_F:
        alvo_esq, alvo_dir = 0, _mm_para_graus(arco_mm)
    elif motor_girando is motor_E:
        alvo_esq, alvo_dir = _mm_para_graus(arco_mm), 0
    else:
        raise ValueError(
            "motor_girando deve ser motor_E (esquerda) ou motor_F (direita)")

    _mover(alvo_esq, alvo_dir, **kw)


def parar(segurar=False):
    """Para os dois motores de tracao imediatamente."""
    if segurar:
        motor_E.hold()
        motor_F.hold()
    else:
        motor_E.brake()
        motor_F.brake()


# Exemplos: descomente apenas a chamada que quiser testar.
if __name__ == "__main__":
    _preparar_gyro()
    ev3.speaker.beep()
    #andar(-300, v_max=400, acel=400, desacel=600,kp=5, kd=3)
    #girar_eixo(90, v_max=300, acel=400, desacel=600,kp=5, kd=3)
    girar_pivo(motor_E, 90, v_max=600, acel=400, desacel=500,kp=5, kd=3)
    girar_pivo(motor_F, 90, v_max=600, acel=400, desacel=500,kp=5, kd=3)
    girar_pivo(motor_F, -90, v_max=600, acel=400, desacel=500,kp=5, kd=3)
    girar_pivo(motor_E, -90, v_max=600, acel=400, desacel=500,kp=5, kd=3)
    # girar_arco(300, 90, v_max=300, acel=400, desacel=600)
    # wait(1000)  # mantem o programa ativo para observar o hold, se utilizado
