Software como fluxo, não como funções.
One flow, multiple interfaces.
opso é um runtime para software orientado a fluxos.


opso/
  core/
    executable.py
    flow.py
    context.py
    result.py
    runtime.py
    lifecycle.py

  foundation/
    web/
    cli/
    desktop/
    data/
    ai/

  applications/
    web.py
    cli.py
===================================
Então o usuário escreve uma vez:

create_user = Flow(
  ValidateUser(),
  SaveUser(),
  SendWelcomeEmail()
)

E usa em vários lugares:

web.route("POST", "/users", create_user)
cli.command("create-user", create_user)
desktop.action("Create User", create_user)
worker.job("create-user", create_user)

===================================

Software como fluxo, não como funções.
opso é um runtime extensível para compor, executar e distribuir fluxos tipados, independente da interface de entrada.

================================

opso é um runtime para software orientado a fluxos.

# opso

Software as flow, not as functions.

opso is an extensible runtime for composing and executing typed flows, independent of the input interface.

Web, CLI, desktop, agents and data pipelines are applications built on top of the same core.



===================================


Então eu faria um pequeno ajuste na definição.

Em vez de:

opso é um runtime extensível...

Eu diria hoje:

opso é um motor extensível para composição e execução de fluxos tipados.

ou:

opso é um framework orientado a fluxos para construir aplicações independentes da interface de entrada.

E quando você adicionar:

contexto
estado
retries
paralelismo
scheduler
observabilidade

aí a palavra runtime fica perfeita.