"""
run_testes.py

Testes computacionais para a Lista Computacional 1 (MVF - advecção-difusão 1D):

  A) Refinamento de malha (nx crescente, dt ajustado pela condição de estabilidade)
  B) Sensibilidade paramétrica (u, alpha, c0, ce), incluindo os casos-limite
     u = 0 (puramente difusivo) e alpha = 0 (puramente advectivo)
  C) Variação do tempo máximo de escoamento (t_max)
  D) Tempo de execução em função do refinamento da malha
  E) [Extra] Violação proposital da condição de estabilidade em dt

Gera figuras (.png) e tabelas (.csv) na pasta ./resultados.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

from fvm_solver import resolver_advdifusao, passo_max_estavel

# ---------------------------------------------------------------------------
# Parâmetros físicos/numéricos de referência (ajuste livremente aqui)
# ---------------------------------------------------------------------------
LX = 1.0        # comprimento do domínio [m]
U = 1.0         # velocidade de advecção [m/s]
ALPHA = 0.01    # coeficiente de difusão [m^2/s]
C0 = 0.0        # condição inicial
CE = 1.0        # valor de Dirichlet em x = 0
T_MAX = 1.0     # tempo total de simulação [s]
FATOR_SEGURANCA = 0.9  # fração de dt_max usada como dt nos testes "normais"

OUT_DIR = "resultados"
os.makedirs(OUT_DIR, exist_ok=True)


def salvar_fig(fig, nome):
    caminho = os.path.join(OUT_DIR, nome)
    fig.savefig(caminho, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  figura salva: {caminho}")


# ---------------------------------------------------------------------------
# A) Teste de refinamento de malha
# ---------------------------------------------------------------------------
def teste_refinamento_malha(nx_list=(20, 40, 80, 160, 320, 640)):
    print("\n=== A) Teste de refinamento de malha ===")
    resultados = []
    for nx in nx_list:
        r = resolver_advdifusao(nx, LX, U, ALPHA, C0, CE, T_MAX,
                                 fator_seguranca=FATOR_SEGURANCA)
        resultados.append(r)
        print(f"  nx={nx:5d}  dx={r['dx']:.5f}  dt={r['dt']:.6f}  "
              f"nsteps={r['nsteps']:6d}  C={r['C']:.3f}  Fo={r['Fo']:.3f}  "
              f"tempo_exec={r['tempo_exec']:.4f}s")

    # perfis finais sobrepostos
    fig, ax = plt.subplots(figsize=(7, 5))
    for r in resultados:
        ax.plot(r['x'], r['Q_final'], label=f"nx={r['params']['nx']}")
    ax.set_xlabel("x [m]")
    ax.set_ylabel(f"c(x, t={T_MAX})")
    ax.set_title("Refinamento de malha: perfil final para nx crescente")
    ax.legend()
    ax.grid(alpha=0.3)
    salvar_fig(fig, "A_refinamento_malha_perfis.png")

    # convergência: erro (norma L2) de cada malha em relação à mais fina,
    # via interpolação no grid mais fino
    r_fino = resultados[-1]
    x_fino = r_fino['x']
    Q_fino = r_fino['Q_final']
    erros = []
    for r in resultados[:-1]:
        Q_interp = np.interp(x_fino, r['x'], r['Q_final'])
        erro_l2 = np.sqrt(np.mean((Q_interp - Q_fino) ** 2))
        erros.append(erro_l2)
        print(f"  nx={r['params']['nx']:5d}  erro L2 vs malha mais fina = {erro_l2:.5e}")

    fig, ax = plt.subplots(figsize=(6, 5))
    nx_vals = [r['params']['nx'] for r in resultados[:-1]]
    ax.loglog(nx_vals, erros, 'o-')
    ax.set_xlabel("nx (número de volumes)")
    ax.set_ylabel(f"erro L2 (vs. malha mais fina, nx={r_fino['params']['nx']})")
    ax.set_title("Convergência da solução com o refinamento da malha")
    ax.grid(alpha=0.3, which="both")
    salvar_fig(fig, "A_refinamento_malha_convergencia.png")

    return resultados


# ---------------------------------------------------------------------------
# B) Teste de sensibilidade paramétrica
# ---------------------------------------------------------------------------
def teste_sensibilidade(nx=200):
    print("\n=== B) Teste de sensibilidade paramétrica ===")

    # --- variação de u (incluindo o caso-limite u = 0: puramente difusivo) ---
    valores_u = [0.0, 0.25, 1.0, 2.0, 4.0]
    fig, ax = plt.subplots(figsize=(7, 5))
    for u_i in valores_u:
        r = resolver_advdifusao(nx, LX, u_i, ALPHA, C0, CE, T_MAX,
                                 fator_seguranca=FATOR_SEGURANCA)
        rotulo = f"u={u_i}" + ("  (puramente difusivo)" if u_i == 0.0 else "")
        ax.plot(r['x'], r['Q_final'], label=rotulo)
    ax.set_xlabel("x [m]"); ax.set_ylabel(f"c(x, t={T_MAX})")
    ax.set_title("Sensibilidade a u (velocidade de advecção)")
    ax.legend(); ax.grid(alpha=0.3)
    salvar_fig(fig, "B_sensibilidade_u.png")

    # --- variação de alpha (incluindo o caso-limite alpha = 0: puramente advectivo) ---
    valores_alpha = [0.0, 0.005, 0.01, 0.05, 0.1]
    fig, ax = plt.subplots(figsize=(7, 5))
    for a_i in valores_alpha:
        r = resolver_advdifusao(nx, LX, U, a_i, C0, CE, T_MAX,
                                 fator_seguranca=FATOR_SEGURANCA)
        rotulo = f"alpha={a_i}" + ("  (puramente advectivo)" if a_i == 0.0 else "")
        ax.plot(r['x'], r['Q_final'], label=rotulo)
    ax.set_xlabel("x [m]"); ax.set_ylabel(f"c(x, t={T_MAX})")
    ax.set_title("Sensibilidade a alpha (coeficiente de difusão)")
    ax.legend(); ax.grid(alpha=0.3)
    salvar_fig(fig, "B_sensibilidade_alpha.png")

    # --- variação de c0 ---
    valores_c0 = [0.0, 0.2, 0.4]
    fig, ax = plt.subplots(figsize=(7, 5))
    for c0_i in valores_c0:
        r = resolver_advdifusao(nx, LX, U, ALPHA, c0_i, CE, T_MAX,
                                 fator_seguranca=FATOR_SEGURANCA)
        ax.plot(r['x'], r['Q_final'], label=f"c0={c0_i}")
    ax.set_xlabel("x [m]"); ax.set_ylabel(f"c(x, t={T_MAX})")
    ax.set_title("Sensibilidade a c0 (condição inicial)")
    ax.legend(); ax.grid(alpha=0.3)
    salvar_fig(fig, "B_sensibilidade_c0.png")

    # --- variação de ce ---
    valores_ce = [0.6, 1.0, 1.5, 2.0]
    fig, ax = plt.subplots(figsize=(7, 5))
    for ce_i in valores_ce:
        r = resolver_advdifusao(nx, LX, U, ALPHA, C0, ce_i, T_MAX,
                                 fator_seguranca=FATOR_SEGURANCA)
        ax.plot(r['x'], r['Q_final'], label=f"ce={ce_i}")
    ax.set_xlabel("x [m]"); ax.set_ylabel(f"c(x, t={T_MAX})")
    ax.set_title("Sensibilidade a ce (condição de contorno em x=0)")
    ax.legend(); ax.grid(alpha=0.3)
    salvar_fig(fig, "B_sensibilidade_ce.png")

    print("  figuras de sensibilidade geradas para u, alpha, c0 e ce.")


# ---------------------------------------------------------------------------
# C) Teste de variação do tempo máximo de escoamento
# ---------------------------------------------------------------------------
def teste_tempo_max(nx=200, tempos=(0.1, 0.25, 0.5, 1.0, 2.0)):
    print("\n=== C) Teste de variação do tempo máximo de escoamento ===")
    fig, ax = plt.subplots(figsize=(7, 5))
    for t_i in tempos:
        r = resolver_advdifusao(nx, LX, U, ALPHA, C0, CE, t_i,
                                 fator_seguranca=FATOR_SEGURANCA)
        ax.plot(r['x'], r['Q_final'], label=f"t_max={t_i}")
        print(f"  t_max={t_i:5.2f}  nsteps={r['nsteps']:6d}  "
              f"tempo_exec={r['tempo_exec']:.4f}s")
    ax.set_xlabel("x [m]"); ax.set_ylabel("c(x, t_max)")
    ax.set_title("Evolução do perfil c(x,t) para diferentes tempos de escoamento")
    ax.legend(); ax.grid(alpha=0.3)
    salvar_fig(fig, "C_variacao_tempo_max.png")


# ---------------------------------------------------------------------------
# D) Teste de tempo de execução em função do refinamento da malha
# ---------------------------------------------------------------------------
def teste_tempo_execucao(resultados_refinamento):
    print("\n=== D) Tempo de execução vs. refinamento de malha ===")
    nx_vals = [r['params']['nx'] for r in resultados_refinamento]
    nsteps_vals = [r['nsteps'] for r in resultados_refinamento]
    tempos = [r['tempo_exec'] for r in resultados_refinamento]

    # tabela em csv
    caminho_csv = os.path.join(OUT_DIR, "D_tempo_execucao.csv")
    with open(caminho_csv, "w") as f:
        f.write("nx,dx,dt,nsteps,tempo_exec_s\n")
        for r in resultados_refinamento:
            f.write(f"{r['params']['nx']},{r['dx']:.6f},{r['dt']:.6f},"
                     f"{r['nsteps']},{r['tempo_exec']:.6f}\n")
    print(f"  tabela salva: {caminho_csv}")

    fig, ax = plt.subplots(figsize=(6, 5))
    ax.loglog(nx_vals, tempos, 'o-', label="tempo medido")
    # linha de referência O(nx^2) (nsteps ~ 1/dx ~ nx, custo por passo ~ nx)
    ref = np.array(nx_vals, dtype=float)
    ref_escalada = tempos[0] * (ref / ref[0]) ** 2
    ax.loglog(nx_vals, ref_escalada, '--', label="referência O(nx²)")
    ax.set_xlabel("nx (número de volumes)")
    ax.set_ylabel("tempo de execução [s]")
    ax.set_title("Custo computacional vs. refinamento da malha")
    ax.legend(); ax.grid(alpha=0.3, which="both")
    salvar_fig(fig, "D_tempo_execucao.png")


# ---------------------------------------------------------------------------
# E) [Extra] Violação proposital da condição de estabilidade
# ---------------------------------------------------------------------------
def teste_violacao_estabilidade(nx=100):
    print("\n=== E) [Extra] Violação da condição de estabilidade (C + 2Fo <= 1) ===")
    dx = LX / nx
    dt_max = passo_max_estavel(dx, U, ALPHA)
    print(f"  dx={dx:.5f}  dt_max={dt_max:.6f}")

    casos = {
        "estavel (0.9 * dt_max)": 0.9 * dt_max,
        "no limite (1.0 * dt_max)": 1.0 * dt_max,
        "instavel (1.2 * dt_max)": 1.2 * dt_max,
        "instavel (1.5 * dt_max)": 1.5 * dt_max,
    }

    fig, ax = plt.subplots(figsize=(7, 5))
    for rotulo, dt_i in casos.items():
        r = resolver_advdifusao(nx, LX, U, ALPHA, C0, CE, T_MAX, dt_forcado=dt_i)
        C, Fo = r['C'], r['Fo']
        situacao = "divergiu" if r['divergiu'] else "não divergiu"
        print(f"  {rotulo:28s} dt={dt_i:.6f}  C+2Fo={C + 2*Fo:.3f}  "
              f"estavel(criterio)={r['estavel']}  {situacao}  "
              f"(parou em t={r['t_final']:.4f} de t_max={T_MAX})")
        # limita valores absurdos apenas para poder plotar em escala legível
        Q_plot = np.clip(r['Q_final'], -10, 10)
        ax.plot(r['x'], Q_plot, label=f"{rotulo} ({situacao})")

    ax.axhline(CE, color='k', linestyle=':', linewidth=0.8)
    ax.axhline(C0, color='k', linestyle=':', linewidth=0.8)
    ax.set_xlabel("x [m]"); ax.set_ylabel(f"c(x, t) [valores fora de [-10,10] cortados]")
    ax.set_title("Efeito de violar dt_max: oscilações espúrias e divergência")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)
    salvar_fig(fig, "E_violacao_estabilidade.png")


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print(f"Parâmetros de referência: Lx={LX}, u={U}, alpha={ALPHA}, "
          f"c0={C0}, ce={CE}, t_max={T_MAX}, fator_seguranca={FATOR_SEGURANCA}")

    resultados_A = teste_refinamento_malha()
    teste_sensibilidade()
    teste_tempo_max()
    teste_tempo_execucao(resultados_A)
    teste_violacao_estabilidade()

    print("\nTodos os testes concluídos. Resultados em:", os.path.abspath(OUT_DIR))
