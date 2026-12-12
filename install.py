import os

print('iniciando instalação')
def manifest():
    global system
    global arch
    global name
    global version
    global path
    system = 'linux'
    arch = 'x86_64'
    name = 'teste'
    version = '1.0'
    path = '/usr/local/bin/'
manifest()

try:
    os.system(f'cp ./product/teste {path}')
    print('pacote instalado remova a pasta que ficou em /home/caio/app-teste/')

except:
    print('um erro aconteceu enquanto instalava')