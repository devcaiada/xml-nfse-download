"""
Script de DEBUG para Download de XMLs - NFS-e
Esta versão mostra informações detalhadas para identificar problemas

Instalação:
pip install selenium webdriver-manager
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import os


def configurar_chrome(pasta_download):
    chrome_options = Options()
    prefs = {
        "download.default_directory": pasta_download,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }
    chrome_options.add_experimental_option("prefs", prefs)
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver


def main():
    print("=" * 70)
    print("  MODO DEBUG - Download XMLs NFS-e")
    print("=" * 70)
    print("\nEste modo mostrará informações detalhadas para debug")
    print("=" * 70)

    pasta_download = os.path.abspath("nfse_xmls_download")
    if not os.path.exists(pasta_download):
        os.makedirs(pasta_download)

    print(f"\n✓ Pasta: {pasta_download}")
    print("→ Abrindo Chrome...")

    driver = configurar_chrome(pasta_download)
    driver.maximize_window()

    try:
        driver.get("https://www.nfse.gov.br/EmissorNacional/Login")
        print("✓ Portal aberto\n")

        print("=" * 70)
        print("  FAÇA LOGIN")
        print("=" * 70)
        input("Pressione ENTER após fazer login...")

        print("\n" + "=" * 70)
        print("  NAVEGUE ATÉ AS NOTAS")
        print("=" * 70)
        input("Pressione ENTER quando as notas estiverem visíveis...")

        print("\n" + "=" * 70)
        print("  INICIANDO ANÁLISE")
        print("=" * 70)

        # TESTE 1: Buscar pela classe diretamente
        print("\n[TESTE 1] Buscando por CLASS_NAME 'menu-suspenso-tabela'...")
        try:
            botoes1 = driver.find_elements(By.CLASS_NAME, "menu-suspenso-tabela")
            print(f"  → Encontrados: {len(botoes1)} elementos")
            if botoes1:
                for idx, btn in enumerate(botoes1[:3]):  # Mostra até 3
                    print(
                        f"     [{idx + 1}] Tag: {btn.tag_name}, Visível: {btn.is_displayed()}, Classe: {btn.get_attribute('class')}")
        except Exception as e:
            print(f"  ✗ Erro: {e}")

        # TESTE 2: Buscar por XPath com contains
        print("\n[TESTE 2] Buscando por XPATH '//button[contains(@class, 'menu-suspenso-tabela')]'...")
        try:
            botoes2 = driver.find_elements(By.XPATH, "//button[contains(@class, 'menu-suspenso-tabela')]")
            print(f"  → Encontrados: {len(botoes2)} elementos")
            if botoes2:
                for idx, btn in enumerate(botoes2[:3]):
                    print(
                        f"     [{idx + 1}] Tag: {btn.tag_name}, Visível: {btn.is_displayed()}, Classe: {btn.get_attribute('class')}")
        except Exception as e:
            print(f"  ✗ Erro: {e}")

        # TESTE 3: Buscar por XPath com classe exata
        print("\n[TESTE 3] Buscando por XPATH '//*[@class='menu-suspenso-tabela']'...")
        try:
            botoes3 = driver.find_elements(By.XPATH, "//*[@class='menu-suspenso-tabela']")
            print(f"  → Encontrados: {len(botoes3)} elementos")
            if botoes3:
                for idx, btn in enumerate(botoes3[:3]):
                    print(
                        f"     [{idx + 1}] Tag: {btn.tag_name}, Visível: {btn.is_displayed()}, Classe: {btn.get_attribute('class')}")
        except Exception as e:
            print(f"  ✗ Erro: {e}")

        # TESTE 4: Buscar qualquer elemento com essa classe
        print("\n[TESTE 4] Buscando por CSS_SELECTOR '.menu-suspenso-tabela'...")
        try:
            botoes4 = driver.find_elements(By.CSS_SELECTOR, ".menu-suspenso-tabela")
            print(f"  → Encontrados: {len(botoes4)} elementos")
            if botoes4:
                for idx, btn in enumerate(botoes4[:3]):
                    print(
                        f"     [{idx + 1}] Tag: {btn.tag_name}, Visível: {btn.is_displayed()}, Classe: {btn.get_attribute('class')}")
        except Exception as e:
            print(f"  ✗ Erro: {e}")

        # TESTE 5: Buscar elementos dropdown genéricos
        print("\n[TESTE 5] Buscando elementos dropdown genéricos...")
        try:
            botoes5 = driver.find_elements(By.XPATH, "//button[contains(@class, 'dropdown')]")
            print(f"  → Encontrados: {len(botoes5)} elementos com 'dropdown' na classe")
        except Exception as e:
            print(f"  ✗ Erro: {e}")

        # DECISÃO
        print("\n" + "=" * 70)
        print("  ANÁLISE COMPLETA")
        print("=" * 70)

        # Escolhe o método que funcionou
        botoes_finais = []
        metodo_usado = ""

        if botoes1:
            botoes_finais = [b for b in botoes1 if b.is_displayed()]
            metodo_usado = "CLASS_NAME"
        elif botoes2:
            botoes_finais = [b for b in botoes2 if b.is_displayed()]
            metodo_usado = "XPATH contains"
        elif botoes3:
            botoes_finais = [b for b in botoes3 if b.is_displayed()]
            metodo_usado = "XPATH classe exata"
        elif botoes4:
            botoes_finais = [b for b in botoes4 if b.is_displayed()]
            metodo_usado = "CSS_SELECTOR"

        if not botoes_finais:
            print("\n✗ NENHUM BOTÃO VISÍVEL ENCONTRADO!")
            print("\nPossíveis causas:")
            print("1. A página não carregou completamente")
            print("2. As notas não estão sendo exibidas")
            print("3. A classe do botão mudou")
            print("4. Os botões estão em um iframe")

            # Verifica iframes
            print("\n[VERIFICAÇÃO] Procurando iframes...")
            iframes = driver.find_elements(By.TAG_NAME, "iframe")
            print(f"  → Encontrados {len(iframes)} iframes")

            print("\nPor favor:")
            print("1. Pressione F12 no navegador")
            print("2. Clique na seta de inspeção")
            print("3. Clique em um dos botões dropdown (3 pontos)")
            print("4. Veja qual é a classe EXATA do elemento")
            classe_real = input("\nDigite a classe que você vê: ").strip()

            if classe_real:
                print(f"\n→ Testando com classe '{classe_real}'...")
                botoes_custom = driver.find_elements(By.CLASS_NAME, classe_real)
                print(f"  → Encontrados: {len(botoes_custom)} elementos")
                botoes_finais = [b for b in botoes_custom if b.is_displayed()]
                metodo_usado = f"CLASS_NAME '{classe_real}'"

        if not botoes_finais:
            print("\n✗ Ainda não foi possível encontrar os botões")
            print("Encerrando...")
            return

        print(f"\n✓ MÉTODO QUE FUNCIONOU: {metodo_usado}")
        print(f"✓ Botões visíveis encontrados: {len(botoes_finais)}")

        # Teste de clique
        print("\n" + "=" * 70)
        print("  TESTE DE CLIQUE")
        print("=" * 70)
        confirma = input(f"\nTestar download do primeiro XML? (S/N): ").strip().upper()

        if confirma == 'S':
            print("\n→ Tentando clicar no primeiro botão...")
            try:
                botao = botoes_finais[0]
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", botao)
                time.sleep(0.5)

                print("  → Clicando no dropdown...")
                botao.click()
                time.sleep(1)

                print("  → Procurando 'Download XML'...")
                links = driver.find_elements(By.XPATH, "//a[contains(text(), 'Download XML')]")
                links_visiveis = [l for l in links if l.is_displayed()]

                print(f"  → Links 'Download XML' visíveis: {len(links_visiveis)}")

                if links_visiveis:
                    print("  → Clicando em 'Download XML'...")
                    links_visiveis[0].click()
                    time.sleep(2)
                    print("  ✓ Teste de download concluído!")
                else:
                    print("  ✗ 'Download XML' não encontrado")

                    # Debug do menu
                    print("\n  [DEBUG] Elementos visíveis após abrir dropdown:")
                    elementos_visiveis = driver.find_elements(By.XPATH,
                                                              "//*[contains(text(), 'Download') or contains(text(), 'XML')]")
                    for elem in elementos_visiveis[:5]:
                        if elem.is_displayed():
                            print(f"     - Tag: {elem.tag_name}, Texto: {elem.text[:50]}")

            except Exception as e:
                print(f"  ✗ Erro no teste: {e}")
                import traceback
                traceback.print_exc()

        print("\n" + "=" * 70)
        print("  DEBUG CONCLUÍDO")
        print("=" * 70)
        print("\nInformações importantes foram exibidas acima.")
        print("Use essas informações para ajustar o script principal.")

    except Exception as e:
        print(f"\n✗ Erro geral: {e}")
        import traceback
        traceback.print_exc()
    finally:
        input("\nPressione ENTER para fechar...")
        driver.quit()


if __name__ == "__main__":
    main()