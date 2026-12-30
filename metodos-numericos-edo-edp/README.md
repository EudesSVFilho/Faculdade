# Métodos Numéricos para Equações Diferenciais (MNED / MNEDO)

Implementações numéricas, estudos de convergência, relatórios técnicos e apresentações desenvolvidos em Python, Jupyter e LaTeX.

## Projetos

| Pasta | Tema | Métodos / Destaques |
| :--- | :--- | :--- |
| [`01-runge-kutta-4-reator/`](./01-runge-kutta-4-reator) | Dinâmica de reator químico | Sistema de EDOs resolvido com Runge–Kutta de 4ª ordem (RK4). |
| [`02-deflexao-vigas-mdf/`](./02-deflexao-vigas-mdf) | Deflexão em vigas sob flexão | Método de Diferenças Finitas (MDF), estudo de refinamento de malha (`deflexoes_por_N.csv`), relatório técnico e apresentação. |
| [`03-difusao-calor-1d-implicito/`](./03-difusao-calor-1d-implicito) | Equação do calor 1D transiente | Formulação totalmente implícita por Diferenças Finitas (inversão direta de matriz) e texto-base em LaTeX. |
| [`04-adveccao-1d/`](./04-adveccao-1d) | Equação de advecção 1D | Estudo numérico de transporte convectivo, condição de estabilidade CFL, resultados em CSV e relatório técnico. |
| [`05-volumes-finitos-adveccao-difusao/`](./05-volumes-finitos-adveccao-difusao) | Advecção–difusão 1D (MVF) | Solver explícito pelo Método dos Volumes Finitos (`fvm_solver.py`) com fluxo advectivo *upwind*, difusão centrada e suíte de testes de refinamento, sensibilidade paramétrica e estabilidade (`run_testes.py`). |
