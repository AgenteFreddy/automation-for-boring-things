import os
import time

fileow = 'main.bat'
fileda = 'NiniteDiscordEpicGamesLauncherSteamTeamsInstaller.exe'
filedw = 'Microsoft.DesktopAppInstaller_8wekyb3d8bbwe.msixbundle'
fileuv = 'updatevscode.bat'

def open_websites():
    if os.path.exists(fileow) == True:
        os.startfile(fileow)
    else:
        print(f'O arquivo: main.bat não existe ou está em um diretorio incorreto\nError:{fileow}')

def dowload_apps():
    if os.path.exists(fileda) == True:
        os.startfile(fileda)
    else:
        print(f'O arquivo: NiniteDiscordEpicGamesLauncherSteamTeamsInstaller.exe não existe ou está em um diretorio incorreto\nError:{fileda}')

def admin_features():
    ipassword = input('')
    password = 'adptoptab'

    while(True):
        if ipassword == password:
            print('Bem vindo as mecanicas admin')
            time.sleep(2)
            print('Algumas não estão funcionando corretamente e poderao destruir o seu pc')
            time.sleep(1)
            print('Algumas ainda estão em desenvolvimento')
            time.sleep(2)
            while(True):
                print('Para testar escolha de uma de nossas opções')
                time.sleep(1)
                print('0.Sair')
                print('1.Dowload Winget')
                print('2.Update Vscode')
                
                q = input()
                if q == 0:
                    print('Saindo...')
                    time.sleep(1)
                    break
                elif q == 1:
                    print('Rodando...')
                    if os.path.exists(filedw):
                        os.startfile(filedw)
                        break
                    else:
                        print(f'O arquivo: {filedw} não existe ou está em um diretorio incorreto\nError:{filedw}')
                elif q == 2:
                    print('Rodando...')
                    if os.path.exists(fileuv):
                        os.startfile(fileuv)
                        break
                    else:
                        print(f'O arquivo: {fileuv} não existe ou está em um diretorio incorreto\nError:{fileuv}')
                else:
                    print('Escolha uma correta ou Saia')
                    continue
        else:
            break

def main():
    print('Olá bem vindo ao iremos resolver o seu problema claro iremos fazer de tudo pra que sua experiencia seja boa')
    time.sleep(2)
    print('Primeiramente vamos Abrir alguns sites pra você \n Abrindo...')
    time.sleep(2)
    open_websites()
    time.sleep(2)
    print('Agora iremos baixar os arquivos que deseja')
    time.sleep(2)
    dowload_apps()
    print('Pronto')
main()
admin_features()
