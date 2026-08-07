from database import *
from ui import *

criar_tabela()


produtos = listar_produto()

for p in produtos:
    print(p)