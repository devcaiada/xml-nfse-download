"""
Script para Download Automático de XMLs de NFS-e
Portal: https://www.nfse.gov.br/EmissorNacional/Login

Requisitos:
- Python 3.7+
- selenium
- webdriver-manager

Instalação:
pip install selenium webdriver-manager
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
from datetime import datetime

class NFSeDownloader:
    def __init__(self, download_dir="nfse_xmls"):
        """
        Inicializa o downloader de NFS-e
        
        Args:
            download_dir: Diretório onde os XMLs serão salvos
        """
        self.download_dir = os.path.abspath(download_dir)
        if not os.path.exists(self.download_dir):
            os.makedirs(self.download_dir)
        
        self.driver = None
        self.wait = None
    
    def configurar_navegador(self):
        """Configura o navegador Chrome com as opções necessárias"""
        chrome_options = Options()
        
        # Configurações de download
        prefs = {
            "download.default_directory": self.download_dir,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True
        }
        chrome_options.add_experimental_option("prefs", prefs)
        
        # Descomente a linha abaixo se quiser executar sem abrir a janela do navegador
        # chrome_options.add_argument("--headless")
        
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.wait = WebDriverWait(self.driver, 20)
        
        print("✓ Navegador configurado com sucesso")
    
    def fazer_login(self, cpf_cnpj, senha):
        """
        Realiza login no portal da NFS-e
        
        Args:
            cpf_cnpj: CPF ou CNPJ para login
            senha: Senha de acesso
        """
        print("\n→ Acessando portal da NFS-e...")
        self.driver.get("https://www.nfse.gov.br/EmissorNacional/Login")
        time.sleep(3)
        
        try:
            # Preenche CPF/CNPJ
            print("→ Preenchendo credenciais...")
            campo_cpf = self.wait.until(
                EC.presence_of_element_located((By.ID, "login"))
            )
            campo_cpf.clear()
            campo_cpf.send_keys(cpf_cnpj)
            
            # Preenche senha
            campo_senha = self.driver.find_element(By.ID, "senha")
            campo_senha.clear()
            campo_senha.send_keys(senha)
            
            # Clica no botão de login
            botao_login = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            botao_login.click()
            
            time.sleep(5)
            print("✓ Login realizado")
            
        except Exception as e:
            print(f"✗ Erro ao fazer login: {str(e)}")
            raise
    
    def acessar_notas_recebidas(self):
        """Navega até a área de notas fiscais recebidas"""
        print("\n→ Acessando notas fiscais recebidas...")
        try:
            # Aqui você precisa ajustar os seletores conforme a estrutura real do site
            # Este é um exemplo genérico
            menu_consulta = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Consultar"))
            )
            menu_consulta.click()
            time.sleep(2)
            
            notas_recebidas = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Notas Recebidas"))
            )
            notas_recebidas.click()
            time.sleep(3)
            
            print("✓ Área de notas recebidas acessada")
            
        except Exception as e:
            print(f"⚠ Aviso: {str(e)}")
            print("Você pode precisar navegar manualmente até as notas recebidas")
            input("Pressione ENTER quando estiver na página de notas recebidas...")
    
    def aplicar_filtro_periodo(self, data_inicio, data_fim):
        """
        Aplica filtro de período nas notas
        
        Args:
            data_inicio: Data inicial (formato: DD/MM/AAAA)
            data_fim: Data final (formato: DD/MM/AAAA)
        """
        print(f"\n→ Aplicando filtro de período: {data_inicio} a {data_fim}")
        try:
            # Ajuste os seletores conforme necessário
            campo_data_inicio = self.driver.find_element(By.ID, "dataInicio")
            campo_data_inicio.clear()
            campo_data_inicio.send_keys(data_inicio)
            
            campo_data_fim = self.driver.find_element(By.ID, "dataFim")
            campo_data_fim.clear()
            campo_data_fim.send_keys(data_fim)
            
            botao_consultar = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Consultar')]")
            botao_consultar.click()
            
            time.sleep(5)
            print("✓ Filtro aplicado")
            
        except Exception as e:
            print(f"⚠ Erro ao aplicar filtro: {str(e)}")
            print("Você pode precisar aplicar o filtro manualmente")
            input("Pressione ENTER quando as notas estiverem filtradas...")
    
    def baixar_xmls(self, limite=None):
        """
        Baixa os XMLs das notas fiscais listadas
        
        Args:
            limite: Número máximo de XMLs para baixar (None = todos)
        """
        print(f"\n→ Iniciando download dos XMLs...")
        contador = 0
        
        try:
            # Localiza todos os botões/links de download de XML
            # Ajuste o seletor conforme a estrutura real do site
            botoes_download = self.driver.find_elements(
                By.XPATH, 
                "//a[contains(@href, 'xml') or contains(text(), 'XML')]"
            )
            
            total = len(botoes_download)
            if limite:
                total = min(total, limite)
            
            print(f"  Encontradas {len(botoes_download)} notas fiscais")
            print(f"  Serão baixadas {total} notas")
            
            for i, botao in enumerate(botoes_download[:total]):
                try:
                    print(f"  [{i+1}/{total}] Baixando XML...", end=" ")
                    
                    # Scroll até o elemento
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", botao)
                    time.sleep(0.5)
                    
                    # Clica no botão de download
                    botao.click()
                    time.sleep(2)  # Aguarda o download
                    
                    contador += 1
                    print("✓")
                    
                except Exception as e:
                    print(f"✗ Erro: {str(e)}")
                    continue
            
            print(f"\n✓ Download concluído: {contador} XMLs baixados")
            print(f"  Arquivos salvos em: {self.download_dir}")
            
        except Exception as e:
            print(f"\n✗ Erro ao baixar XMLs: {str(e)}")
            raise
    
    def fechar(self):
        """Fecha o navegador"""
        if self.driver:
            self.driver.quit()
            print("\n✓ Navegador fechado")


def main():
    """Função principal"""
    print("="*60)
    print("  DOWNLOAD AUTOMÁTICO DE XMLs - NFS-e")
    print("="*60)
    
    # CONFIGURAÇÕES - AJUSTE AQUI
    CPF_CNPJ = input("\nDigite seu CPF/CNPJ: ").strip()
    SENHA = input("Digite sua senha: ").strip()
    
    DATA_INICIO = input("Data inicial (DD/MM/AAAA): ").strip()
    DATA_FIM = input("Data final (DD/MM/AAAA): ").strip()
    
    limite_input = input("Limite de downloads (deixe em branco para todos): ").strip()
    LIMITE = int(limite_input) if limite_input else None
    
    DIRETORIO_DOWNLOAD = f"nfse_xmls_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    # Execução
    downloader = NFSeDownloader(download_dir=DIRETORIO_DOWNLOAD)
    
    try:
        downloader.configurar_navegador()
        downloader.fazer_login(CPF_CNPJ, SENHA)
        downloader.acessar_notas_recebidas()
        downloader.aplicar_filtro_periodo(DATA_INICIO, DATA_FIM)
        
        print("\n" + "="*60)
        input("⚠ IMPORTANTE: Verifique se as notas estão sendo exibidas corretamente\n"
              "e pressione ENTER para iniciar o download...")
        print("="*60)
        
        downloader.baixar_xmls(limite=LIMITE)
        
        print("\n" + "="*60)
        print("  PROCESSO CONCLUÍDO!")
        print("="*60)
        
    except Exception as e:
        print(f"\n✗ Erro durante a execução: {str(e)}")
        print("\nDica: Verifique se os seletores do site mudaram")
        
    finally:
        input("\nPressione ENTER para fechar...")
        downloader.fechar()


if __name__ == "__main__":
    main()
