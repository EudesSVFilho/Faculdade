"""
fvm_solver.py

Solver explícito pelo Método dos Volumes Finitos (MVF) para a equação de
advecção-difusão 1D:

    dc/dt + u dc/dx = alpha d2c/dx2 ,   0 <= x <= Lx,   t > 0

Condições:
    c(x,0) = c0                              (inicial, uniforme)
    c(0,t) = ce, com ce > c0                 (Dirichlet em x = 0)
    dc/dx (Lx,t) = 0                         (Neumann homogênea em x = Lx)

Discretização: fluxo advectivo upwind (u > 0) + fluxo difusivo por diferença
centrada, com atualização explícita no tempo (Eq. 8 do enunciado):

    Q_i^{n+1} = Q_i^n - C (Q_i^n - Q_{i-1}^n) + Fo (Q_{i+1}^n - 2 Q_i^n + Q_{i-1}^n)

    C  = u dt / dx      (número de Courant)
    Fo = alpha dt / dx^2 (número de Fourier)

Condição de estabilidade (positividade dos coeficientes): C + 2 Fo <= 1
    <=>  dt <= dt_max = dx^2 / (u dx + 2 alpha)

Tratamento de contorno: células fantasmas.
  - Dirichlet em x=0:  Q_ghost_esq = 2*ce - Q[0]   (interpolação linear até a face)
  - Neumann homog. em x=Lx: Q_ghost_dir = Q[-1]    (reflexão, derivada nula na face)

Isso permite aplicar a mesma fórmula (Eq. 8) a todos os volumes, inclusive os
de fronteira, usando o vetor estendido [Q_ghost_esq, Q_1, ..., Q_nx, Q_ghost_dir].
"""

import time
import numpy as np


def passo_max_estavel(dx, u, alpha):
    """Retorna dt_max = dx^2 / (u*dx + 2*alpha). Se u=alpha=0, não há restrição
    (o campo não evolui), retorna np.inf."""
    denom = u * dx + 2.0 * alpha
    if denom <= 0.0:
        return np.inf
    return dx**2 / denom


def resolver_advdifusao(nx, Lx, u, alpha, c0, ce, t_max,
                         fator_seguranca=0.9, dt_forcado=None,
                         tempos_salvar=None):
    """
    Resolve a equação de advecção-difusão 1D pelo MVF explícito.

    Parâmetros
    ----------
    nx : int                  número de volumes de controle
    Lx : float                comprimento do domínio
    u : float                 velocidade de advecção (u >= 0)
    alpha : float              coeficiente de difusão (alpha >= 0)
    c0 : float                 condição inicial uniforme
    ce : float                 valor de Dirichlet em x = 0 (ce > c0)
    t_max : float              tempo total de simulação
    fator_seguranca : float    fração de dt_max usada como dt (ignorado se dt_forcado
                                for informado). Usar > 1 viola propositalmente a
                                condição de estabilidade.
    dt_forcado : float or None se informado, usa esse dt diretamente (também serve
                                para violar a condição de estabilidade)
    tempos_salvar : list[float] or None
                                instantes (além do inicial e final) em que o perfil
                                c(x,t) deve ser armazenado

    Retorna
    -------
    dict com, entre outros:
        'x'          : posições dos centros dos volumes
        'dx', 'dt'   : espaçamentos usados
        'dt_max'     : passo de tempo máximo estável
        'C', 'Fo'    : números de Courant e Fourier
        'estavel'    : bool, se C + 2 Fo <= 1
        'nsteps'     : número de passos de tempo executados
        't_final'    : instante final efetivamente alcançado
        'Q_final'    : perfil de concentração final
        'perfis'     : dict {tempo: array Q} com os perfis salvos
        'tempo_exec' : tempo de CPU gasto no laço de integração (segundos)
        'divergiu'   : bool, True se a solução estourou (NaN/Inf ou |Q| muito grande)
    """
    dx = Lx / nx
    x = (np.arange(nx) + 0.5) * dx  # centros dos volumes

    dt_max = passo_max_estavel(dx, u, alpha)

    if dt_forcado is not None:
        dt = dt_forcado
    else:
        dt = fator_seguranca * dt_max if np.isfinite(dt_max) else t_max

    C = u * dt / dx
    Fo = alpha * dt / dx**2
    estavel = (C + 2.0 * Fo) <= 1.0 + 1e-12

    nsteps = max(1, int(np.ceil(t_max / dt)))

    Q = np.full(nx, float(c0))
    perfis = {0.0: Q.copy()}

    tempos_restantes = sorted(tempos_salvar) if tempos_salvar else []

    t = 0.0
    divergiu = False
    t0 = time.perf_counter()

    for _ in range(nsteps):
        # células fantasmas (impõem as condições de contorno)
        Q_fantasma_esq = 2.0 * ce - Q[0]   # Dirichlet em x = 0
        Q_fantasma_dir = Q[-1]              # Neumann homogênea em x = Lx

        Q_ext = np.empty(nx + 2)
        Q_ext[0] = Q_fantasma_esq
        Q_ext[1:-1] = Q
        Q_ext[-1] = Q_fantasma_dir

        Q = (Q_ext[1:-1]
             - C * (Q_ext[1:-1] - Q_ext[:-2])
             + Fo * (Q_ext[2:] - 2.0 * Q_ext[1:-1] + Q_ext[:-2]))

        t += dt

        if not np.all(np.isfinite(Q)) or np.max(np.abs(Q)) > 1e8:
            divergiu = True
            break

        while tempos_restantes and t >= tempos_restantes[0] - 1e-9:
            perfis[tempos_restantes.pop(0)] = Q.copy()

    tempo_exec = time.perf_counter() - t0
    perfis[t] = Q.copy()

    return {
        'x': x, 'dx': dx, 'dt': dt, 'dt_max': dt_max,
        'C': C, 'Fo': Fo, 'estavel': estavel,
        'nsteps': nsteps, 't_final': t,
        'Q_final': Q, 'perfis': perfis,
        'tempo_exec': tempo_exec, 'divergiu': divergiu,
        'params': dict(nx=nx, Lx=Lx, u=u, alpha=alpha, c0=c0, ce=ce, t_max=t_max),
    }
