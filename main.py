import os
import shutil
from tkinter import Tk, filedialog, messagebox

def organizar_arquivos():

    root = Tk()
    root.withdraw()

    try: 
        
        caminho = filedialog.askdirectory(title="Selecione a pasta para organizar")

        if not caminho:
            messagebox.showwarning("Operação Cancelada", "Nenhuma pasta foi selecionada.")
            return
        
        locais = {
            'Documentos': ('.pdf', '.doc', '.docx', '.txt', '.odt'),
            'Imagens': ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'),
            'Planilhas': ('.xls', '.xlsx', '.csv', '.ods'),
            'Apresentações': ('.ppt', '.pptx', '.odp'),
            'Vídeos': ('.mp4', '.avi', '.mov', '.mkv'),
            'Áudios': ('.mp3', '.wav', '.flac'),
            'Compactados': ('.zip', '.rar', '.7z'),
            'Executáveis': ('.exe', '.msi'),
        }

        arquivos_movidos = 0 
        lista_arquivos = os.listdir(caminho)

        for arquivo in lista_arquivos:

            caminho_completo_arquivo = os.path.join(caminho, arquivo)

            if not os.path.isfile(caminho_completo_arquivo):
                continue
            
            nome, extensao = os.path.splitext(arquivo)
            extensao = extensao.lower()

            pasta_destino_nome = None
            for pasta, extensoes in locais.items():
                if extensao in extensoes:
                    pasta_destino_nome = pasta
                    break
            
            if pasta_destino_nome:
                caminho_pasta_destino = os.path.join(caminho, pasta_destino_nome)
                
                os.makedirs(caminho_pasta_destino, exist_ok=True)

                caminho_final_arquivo = os.path.join(caminho_pasta_destino, arquivo)

                contador = 1
                while os.path.exists(caminho_final_arquivo):
                    novo_nome_arquivo = f"{nome} ({contador}){extensao}"
                    caminho_final_arquivo = os.path.join(caminho_pasta_destino, novo_nome_arquivo)
                    contador += 1
                
                shutil.move(caminho_completo_arquivo, caminho_final_arquivo)
                arquivos_movidos += 1

        if arquivos_movidos > 0:
            messagebox.showinfo("Sucesso!", f"{arquivos_movidos} arquivos foram organizados com sucesso.")
        else:
            messagebox.showinfo("Concluído", "Nenhum arquivo precisou ser movido.")

    except Exception as e:
        messagebox.showerror("Erro Inesperado", f"Ocorreu um erro durante a organização:\n\n{e}")


if __name__ == "__main__":  
    organizar_arquivos()
