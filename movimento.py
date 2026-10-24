
"""
movimento.py - Biblioteca de movimentos para o robo da FLL
==========================================================

Quatro movimentos com aceleracao/desaceleracao e controle por encoders:

    andar(distancia_mm)                 -> anda reto (positivo = frente)
    girar_eixo(angulo_graus)            -> gira no proprio eixo (positivo = direita)
    girar_arco(raio_mm, angulo_graus)   -> gira em arco (positivo = direita)
    girar_pivo(motor_girando, angulo_graus) -> gira segurando a OUTRA roda

Todos os quatro usam o MESMO motor de controle interno (_mover), que:
  1. Calcula quantos graus cada roda precisa girar.
  2. Gera um perfil de velocidade trapezoidal (acelera -> cruzeiro -> desacelera).
  3. Roda um PD de SINCRONISMO quando ambas as rodas se movem.
     No pivo, a roda parada fica em hold() e a outra segue o perfil.

O PD garante que as duas rodas cumpram a
proporcao correta de movimento. E isso que faz o robo andar reto de verdade
e parar no angulo certo, em vez de "torto por causa de atrito/bateria".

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

# --- Ganhos do PD de sincronismo entre as rodas ---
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
    Perfil trapezoidal de velocidade.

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


def _mover(alvo_esq, alvo_dir,
           v_max=None, v_min=None, acel=None, desacel=None,
           kp=None, kd=None, parar=True, segurar=False, timeout=15000):
    """
    Motor de movimento generico. Recebe quantos GRAUS cada roda deve girar
    e executa com perfil de velocidade + PD de sincronismo.

    alvo_esq / alvo_dir : graus de rotacao de cada roda (com sinal)
        iguais e positivos  -> anda reto pra frente
        opostos             -> gira no proprio eixo
        proporcionais       -> arco

    parar   : freia no final (True) ou emenda com o proximo movimento (False)
    segurar : usa hold() em vez de brake() - trava a posicao com forca
    """
    # Valores padrao (definidos aqui e nao na assinatura para poderem ser
    # alterados globalmente no topo do arquivo sem reimportar o modulo)
    v_max   = V_MAX   if v_max   is None else v_max
    v_min   = V_MIN   if v_min   is None else v_min
    acel    = ACEL    if acel    is None else acel
    desacel = DESACEL if desacel is None else desacel
    kp      = KP      if kp      is None else kp
    kd      = KD      if kd      is None else kd

    if alvo_esq == 0 and alvo_dir == 0:
        return

    motor_E.reset_angle(0)
    motor_F.reset_angle(0)

    # 'ref' = a roda que percorre MAIS. O perfil de velocidade e calculado
    # em cima dela; a outra roda acompanha proporcionalmente.
    ref = max(abs(alvo_esq), abs(alvo_dir))

    # Fracao de velocidade de cada roda (-1.0 a 1.0)
    frac_esq = alvo_esq / ref
    frac_dir = alvo_dir / ref

    s_esq = _sinal(alvo_esq)
    s_dir = _sinal(alvo_dir)

    # Roda com alvo zero (pivo): mantem a posicao durante o movimento.
    if alvo_esq == 0:
        motor_E.hold()
    if alvo_dir == 0:
        motor_F.hold()

    erro_ant = 0.0
    relogio = StopWatch()

    while True:
        ang_esq = motor_E.angle()
        ang_dir = motor_F.angle()

        # --- Progresso: fracao do movimento ja cumprida (0.0 a 1.0) ---
        p_esq = ang_esq / alvo_esq if alvo_esq != 0 else 0.0
        p_dir = ang_dir / alvo_dir if alvo_dir != 0 else 0.0

        # Se uma roda tem alvo zero (pivo), ela nao entra no erro de sincronismo
        if alvo_esq == 0:
            p_esq = p_dir
        if alvo_dir == 0:
            p_dir = p_esq

        progresso = (p_esq + p_dir) / 2.0

        if progresso >= 1.0:
            break
        if relogio.time() > timeout:
            # Trava de seguranca: se o robo empacou, nao fica preso pra sempre
            break

        # --- Velocidade alvo pelo perfil trapezoidal ---
        v = _perfil_velocidade(progresso * ref, ref, v_max, v_min, acel, desacel)

        # --- PD de sincronismo ---
        # erro > 0  =>  roda esquerda esta ADIANTADA em relacao a direita
        erro = ref * (p_esq - p_dir)
        derivada = erro - erro_ant
        erro_ant = erro

        correcao = kp * erro + kd * derivada

        # A correcao e aplicada no SENTIDO DE MARCHA de cada roda, por isso
        # a multiplicacao pelo sinal do alvo. Isso faz a mesma formula
        # funcionar para reto, giro no eixo e arco.
        v_esq = v * frac_esq - correcao * s_esq
        v_dir = v * frac_dir + correcao * s_dir

        # Preserva o hold() da roda parada no pivo.
        if alvo_esq != 0:
            motor_E.run(_limitar(v_esq, -V_LIMITE, V_LIMITE))
        if alvo_dir != 0:
            motor_F.run(_limitar(v_dir, -V_LIMITE, V_LIMITE))

        wait(DT)

    if parar:
        if segurar:
            motor_E.hold()
            motor_F.hold()
        else:
            motor_E.brake()
            motor_F.brake()


# =============================================================================
# 5. FUNCOES DE MOVIMENTO  (o que voces vao usar no programa da missao)
# =============================================================================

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
        girar_arco(92.5, 90)         -> pivo em cima da roda direita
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

    No pivo, o erro de sincronismo e zero; kp e kd nao alteram a correcao.
    A roda movel percorre um arco de raio igual ao ENTRE_EIXOS inteiro.

        girar_pivo(motor_E, 90)   # esquerda avanca, direita fica parada
        girar_pivo(motor_F, 90)   # direita recua, esquerda fica parada
        girar_pivo(motor_E, -90)  # esquerda recua: giro para a esquerda
    """
    arco_mm = ENTRE_EIXOS * math.radians(angulo_graus)

    if motor_girando is motor_F:
        alvo_esq, alvo_dir = 0, _mm_para_graus(-arco_mm)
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


# =============================================================================
# 6. TESTE / CALIBRACAO
# =============================================================================
# Rode este arquivo direto no SPIKE Prime para testar os movimentos e calibrar as
# constantes. Ordem de calibracao recomendada:
#
#   TESTE 1 -> ajusta DIAMETRO_RODA   (distancia percorrida)
#   TESTE 2 -> ajusta ENTRE_EIXOS     (angulo do giro)
#   TESTE 3 -> ajusta KP e KD         (o robo sair reto/estavel)
#   TESTE 4 -> ajusta ACEL/DESACEL    (velocidade sem derrapar)
#
# Comente/descomente os testes conforme for calibrando.

if __name__ == "__main__":

  
    wait(500)

    # ---- TESTE 1: distancia -------------------------------------------------
    # Marque o chao, rode, meca com regua.
    # Andou MENOS que 500mm  -> DIMINUA  DIAMETRO_RODA
    # Andou MAIS  que 500mm  -> AUMENTE  DIAMETRO_RODA
    #m.girar_eixo(-90, v_max=700, desacel=1200, kp=2.5, kd=7)
    #andar(70, v_max=800, v_min=200, acel=1100, desacel=1800,
    #                kp=2.5, kd=3.5)
    
    girar_pivo(motor_E, 90,  v_max=900, acel=500, desacel=600, kp=2.4, kd=3)
    
    
    #girar_eixo(90, v_max=700, desacel=600, kp=3, kd=2.5)
    #andar(300, v_max=800, v_min=200, acel=400, desacel=400,kp=2.9, kd=3.5)
    #wait(1000)
    #andar(-500)
    #wait(300)

    # ---- TESTE 2: giro no eixo ---------------------------------------------
    # 4 giros de 90 = uma volta completa. O robo tem que voltar
    # apontando exatamente para onde comecou.
    # Girou de MENOS -> AUMENTE  ENTRE_EIXOS
    # Girou de MAIS  -> DIMINUA  ENTRE_EIXOS
    # for _ in range(4):
    #     girar_eixo(90)
    #     wait(500)

    # ---- TESTE 3: arco ------------------------------------------------------
    # girar_arco(300, 90)     # curva ampla pra direita
    # wait(1000)
    # girar_arco(300, -90)    # volta pra esquerda
    # wait(1000)
    # girar_arco(92.5, 90)    # pivo sobre a roda direita
    # wait(1000)

    # ---- TESTE 4: sequencia encadeada --------------------------------------
    # Use parar=False para emendar movimentos sem freada entre eles.
    # Fica mais rapido, mas perde um pouco de precisao no ponto de transicao.
    # andar(400, parar=False)
    # girar_arco(200, 90, parar=False)
    # andar(300)

