"""
Script para Download de XMLs - NFS-e
Versão com suporte a DROPDOWN e PAGINAÇÃO

Este script:
- Abre o navegador e aguarda você fazer login
- Clica nos menus dropdown (3 pontos)
- Seleciona "Download XML"
- Processa múltiplas páginas automaticamente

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
    """Configura o Chrome para baixar na pasta especificada"""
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
    print("="*70)
    print("  DOWNLOAD AUTOMÁTICO DE XMLs - NFS-e")
    print("  Versão com suporte a DROPDOWN e PAGINAÇÃO")
    print("="*70)
    print()
    print("Este script vai:")
    print("1. Abrir o navegador no portal da NFS-e")
    print("2. VOCÊ faz login manualmente")
    print("3. VOCÊ navega até as notas e aplica os filtros")
    print("4. O script:")
    print("   - Clica no botão dropdown (3 pontos)")
    print("   - Clica em 'Download XML'")
    print("   - Repete para todas as notas da página")
    print("   - Avança para próxima página automaticamente")
    print()
    print("="*70)

    # Cria pasta para downloads
    pasta_download = os.path.abspath("nfse_xmls_download")
    if not os.path.exists(pasta_download):
        os.makedirs(pasta_download)

    print(f"\n✓ Pasta de download criada: {pasta_download}")

    # Configura navegador
    print("\n→ Abrindo navegador Chrome...")
    driver = configurar_chrome(pasta_download)
    driver.maximize_window()

    try:
        # Abre o portal
        driver.get("https://www.nfse.gov.br/EmissorNacional/Login")
        print("✓ Portal aberto")

        # Pausa 1: Login
        print("\n" + "="*70)
        print("  PASSO 1: FAÇA LOGIN NO PORTAL")
        print("="*70)
        input("Faça login manualmente no navegador e pressione ENTER...")

        # Pausa 2: Navegação e filtros
        print("\n" + "="*70)
        print("  PASSO 2: NAVEGUE ATÉ AS NOTAS RECEBIDAS")
        print("="*70)
        print("Instruções:")
        print("- Acesse o menu de consulta de notas RECEBIDAS")
        print("- Aplique os filtros de data desejados")
        print("- Certifique-se que as notas estão sendo exibidas na tela")
        print("="*70)
        input("Quando as notas estiverem exibidas, pressione ENTER...")

        # Configuração
        print("\n" + "="*70)
        print("  CONFIGURAÇÃO DO DOWNLOAD")
        print("="*70)
        print("\nO script irá:")
        print("- Clicar no menu dropdown de cada nota (botão com 3 pontos)")
        print("- Selecionar 'Download XML'")
        print("- Processar todas as páginas")
        print("="*70)

        # Pergunta quantas páginas processar
        num_paginas = input("\nQuantas páginas deseja processar? (deixe vazio para todas): ").strip()
        if num_paginas:
            num_paginas = int(num_paginas)
        else:
            num_paginas = None

        # Confirmação
        print("\n" + "="*70)
        if num_paginas:
            confirma = input(f"Processar {num_paginas} página(s)? (S/N): ").strip().upper()
        else:
            confirma = input(f"Processar TODAS as páginas? (S/N): ").strip().upper()

        if confirma != 'S':
            print("Download cancelado.")
            return

        # Download
        print("\n→ Iniciando downloads...")
        print("="*70)

        sucesso = 0
        erro = 0
        pagina_atual = 1

        while True:
            print(f"\n--- PROCESSANDO PÁGINA {pagina_atual} ---")

            # Aguarda a página carregar completamente
            time.sleep(2)

            # Tenta diferentes seletores para os botões dropdown
            print("→ Localizando menus dropdown...")
            seletores_dropdown = [
                "//button[contains(@class, 'menu-suspenso-tabela')]",
                "//button[@data-toggle='dropdown']",
                "//button[contains(@aria-label, 'menu')]",
                "//button[contains(@class, 'dropdown')]",
                "//button[.//i[contains(@class, 'ellipsis')]]",  # Ícone de 3 pontos
                "//*[contains(@class, 'menu-suspenso-tabela')]",
                "//button[@type='button'][contains(@class, 'btn')]//following-sibling::ul[contains(@class, 'dropdown')]/../button",
            ]

            botoes_dropdown = []
            for seletor in seletores_dropdown:
                try:
                    botoes_dropdown = driver.find_elements(By.XPATH, seletor)
                    # Filtra apenas botões visíveis
                    botoes_dropdown = [b for b in botoes_dropdown if b.is_displayed()]
                    if botoes_dropdown:
                        print(f"  ✓ Seletor funcionou: {seletor[:50]}...")
                        break
                except:
                    continue

            if not botoes_dropdown:
                print("  ! Não foi possível localizar os botões dropdown automaticamente")
                print("\n  Vamos tentar uma abordagem alternativa...")
                print("  Pressione F12, inspecione o botão dropdown e veja:")
                print("  - A classe CSS do botão")
                print("  - O atributo 'aria-label' se houver")

                classe_custom = input("\n  Digite a classe CSS do botão dropdown (ou ENTER para pular): ").strip()
                if classe_custom:
                    botoes_dropdown = driver.find_elements(By.CLASS_NAME, classe_custom)

                if not botoes_dropdown:
                    print("\n  ✗ Nenhum botão encontrado. Pulando para próxima página...")
                    # Tenta ir para próxima página
                    if not tentar_proxima_pagina(driver, pagina_atual, num_paginas):
                        break
                    pagina_atual += 1
                    continue

            print(f"  ✓ Encontrados {len(botoes_dropdown)} menus dropdown nesta página")

            # Processa cada nota da página
            notas_processadas = 0
            for i in range(len(botoes_dropdown)):
                try:
                    # Re-localiza os botões a cada iteração (importante!)
                    # porque o DOM pode mudar após cada clique
                    time.sleep(0.3)
                    for seletor in seletores_dropdown:
                        try:
                            botoes_dropdown = driver.find_elements(By.XPATH, seletor)
                            botoes_dropdown = [b for b in botoes_dropdown if b.is_displayed()]
                            if botoes_dropdown:
                                break
                        except:
                            continue

                    if i >= len(botoes_dropdown):
                        break

                    botao_dropdown = botoes_dropdown[i]

                    # Scroll até o botão
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", botao_dropdown)
                    time.sleep(0.5)

                    # Clica no dropdown para abrir o menu
                    try:
                        botao_dropdown.click()
                    except:
                        # Se não conseguir clicar normalmente, usa JavaScript
                        driver.execute_script("arguments[0].click();", botao_dropdown)

                    time.sleep(0.8)

                    # Procura a opção "Download XML" no menu que abriu
                    # Tenta vários seletores possíveis
                    link_download = None
                    seletores_xml = [
                        "//a[contains(text(), 'Download XML')]",
                        "//button[contains(text(), 'Download XML')]",
                        "//a[normalize-space()='Download XML']",
                        "//*[contains(text(), 'Download XML')]",
                        "//ul[contains(@class, 'dropdown-menu')]//a[contains(text(), 'XML')]",
                    ]

                    for seletor_xml in seletores_xml:
                        try:
                            links = driver.find_elements(By.XPATH, seletor_xml)
                            # Pega apenas os que estão visíveis
                            links_visiveis = [l for l in links if l.is_displayed()]
                            if links_visiveis:
                                link_download = links_visiveis[0]
                                break
                        except:
                            continue

                    if not link_download:
                        print(f"    [{i+1}/{len(botoes_dropdown)}] ⚠ Menu aberto mas 'Download XML' não encontrado")
                        # Fecha o menu clicando fora
                        driver.find_element(By.TAG_NAME, 'body').click()
                        time.sleep(0.3)
                        erro += 1
                        continue

                    # Clica no Download XML
                    try:
                        link_download.click()
                    except:
                        driver.execute_script("arguments[0].click();", link_download)

                    time.sleep(1.8)

                    sucesso += 1
                    notas_processadas += 1
                    print(f"    [{i+1}/{len(botoes_dropdown)}] ✓ XML baixado")

                except Exception as e:
                    erro += 1
                    print(f"    [{i+1}/{len(botoes_dropdown)}] ✗ Erro: {str(e)[:60]}")
                    # Tenta fechar qualquer menu aberto
                    try:
                        driver.find_element(By.TAG_NAME, 'body').click()
                    except:
                        pass

            print(f"  → {notas_processadas} XMLs baixados nesta página")

            # Verifica se deve continuar para próxima página
            if num_paginas and pagina_atual >= num_paginas:
                print(f"\n✓ Limite de {num_paginas} página(s) atingido")
                break

            # Tenta ir para próxima página
            if not tentar_proxima_pagina(driver, pagina_atual, num_paginas):
                break

            pagina_atual += 1

        # Resumo
        print("\n" + "="*70)
        print("  DOWNLOAD CONCLUÍDO")
        print("="*70)
        print(f"📊 Páginas processadas: {pagina_atual}")
        print(f"✓ XMLs baixados com sucesso: {sucesso}")
        print(f"✗ Erros encontrados: {erro}")
        print(f"\n📁 Arquivos salvos em:\n   {pasta_download}")
        print("="*70)

    except Exception as e:
        print(f"\n✗ Erro geral: {str(e)}")
        import traceback
        traceback.print_exc()

    finally:
        input("\nPressione ENTER para fechar o navegador...")
        driver.quit()
        print("✓ Navegador fechado")

def tentar_proxima_pagina(driver, pagina_atual, num_paginas):
    """
    Tenta navegar para a próxima página
    Retorna True se conseguiu, False se não há mais páginas
    """
    try:
        print("\n→ Procurando botão de próxima página...")

        # Scroll para o fim da página onde geralmente fica a paginação
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)

        # Tenta diferentes seletores para o botão de próxima página
        botao_proxima = None
        seletores_proxima = [
            "//button[contains(text(), 'Próxima')]",
            "//a[contains(text(), 'Próxima')]",
            "//button[contains(@aria-label, 'Next')]",
            "//a[contains(@aria-label, 'Next')]",
            "//li[contains(@class, 'next')]/a",
            "//button[@aria-label='Go to next page']",
            "//*[contains(@class, 'pagination')]//a[contains(text(), '>')]",
            "//a[@aria-label='Next page']",
            "//button[@aria-label='Next page']",
            "//*[contains(@class, 'next')]/button",
            "//a[contains(@class, 'next')]",
        ]

        for seletor in seletores_proxima:
            try:
                elementos = driver.find_elements(By.XPATH, seletor)
                for elem in elementos:
                    if elem.is_displayed() and elem.is_enabled():
                        botao_proxima = elem
                        print(f"  ✓ Botão encontrado: {seletor[:50]}...")
                        break
                if botao_proxima:
                    break
            except:
                continue

        if not botao_proxima:
            print("  ! Botão de próxima página não encontrado")
            print("  Tentando localizar manualmente...")

            # Última tentativa: procura por número da próxima página
            try:
                proxima_num = pagina_atual + 1
                botao_proxima = driver.find_element(By.XPATH, f"//a[text()='{proxima_num}']")
            except:
                pass

        if not botao_proxima:
            print("  ✓ Não há mais páginas (esta é a última)")
            return False

        # Verifica se o botão está desabilitado
        classes = botao_proxima.get_attribute('class') or ''
        aria_disabled = botao_proxima.get_attribute('aria-disabled') or ''

        if 'disabled' in classes.lower() or aria_disabled == 'true':
            print("  ✓ Última página alcançada (botão desabilitado)")
            return False

        # Clica no botão de próxima página
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", botao_proxima)
        time.sleep(0.5)

        try:
            botao_proxima.click()
        except:
            driver.execute_script("arguments[0].click();", botao_proxima)

        print("  ✓ Avançando para próxima página...")
        time.sleep(3)  # Aguarda carregar

        return True

    except Exception as e:
        print(f"  ! Erro ao tentar próxima página: {str(e)[:60]}")
        print("  ! Provavelmente esta é a última página")
        return False

if __name__ == "__main__":
    main()