# Download Automático de XMLs - NFS-e

## 📋 Pré-requisitos

1. **Python 3.7 ou superior** instalado
2. **Google Chrome** instalado no computador

## 🚀 Instalação

### Passo 1: Instalar as bibliotecas necessárias

Abra o terminal/prompt de comando e execute:

```bash
pip install selenium webdriver-manager
```

### Passo 2: Baixar o script

Salve o arquivo `download_nfse.py` em uma pasta de sua preferência.

## 💻 Como Usar

### Execução Básica

1. Abra o terminal na pasta onde salvou o script
2. Execute o comando:

```bash
python download_nfse.py
```

3. O script irá solicitar:
   - **CPF/CNPJ**: Digite seu CPF ou CNPJ
   - **Senha**: Digite sua senha do portal
   - **Data Inicial**: Ex: 01/01/2024
   - **Data Final**: Ex: 31/12/2024
   - **Limite de downloads**: Deixe em branco para baixar todos

4. O navegador Chrome será aberto automaticamente
5. Acompanhe o processo na tela
6. Os XMLs serão salvos em uma pasta criada automaticamente

## ⚠️ IMPORTANTE - Ajustes Necessários

O portal da NFS-e pode ter uma estrutura HTML específica que varia. Você provavelmente precisará ajustar os **seletores CSS/XPath** no script.

### Como identificar os seletores corretos:

1. Acesse o portal manualmente pelo Chrome
2. Pressione **F12** para abrir as ferramentas de desenvolvedor
3. Clique na seta de seleção (ou Ctrl+Shift+C)
4. Clique nos elementos que você quer interagir (campos, botões, etc)
5. No painel de desenvolvedor, você verá o HTML do elemento
6. Anote o `id`, `class` ou estrutura do elemento

### Locais no script que podem precisar de ajuste:

**Linha ~67-75:** Campos de login
```python
campo_cpf = self.wait.until(
    EC.presence_of_element_located((By.ID, "login"))  # ← Pode ser diferente
)
campo_senha = self.driver.find_element(By.ID, "senha")  # ← Pode ser diferente
```

**Linha ~93-100:** Navegação até notas recebidas
```python
menu_consulta = self.wait.until(
    EC.element_to_be_clickable((By.LINK_TEXT, "Consultar"))  # ← Ajustar conforme o site
)
```

**Linha ~113-119:** Campos de data
```python
campo_data_inicio = self.driver.find_element(By.ID, "dataInicio")  # ← Ajustar
campo_data_fim = self.driver.find_element(By.ID, "dataFim")  # ← Ajustar
```

**Linha ~142-145:** Botões de download
```python
botoes_download = self.driver.find_elements(
    By.XPATH, 
    "//a[contains(@href, 'xml') or contains(text(), 'XML')]"  # ← Ajustar
)
```

## 🔧 Dicas de Uso

### 1. Modo Debug (ver o que está acontecendo)

O script já está configurado para mostrar o navegador. Para acompanhar visualmente:
- O navegador Chrome abrirá automaticamente
- Você verá todas as ações sendo executadas

### 2. Modo Headless (sem interface gráfica)

Se quiser executar sem abrir o navegador, descomente a linha 46:

```python
chrome_options.add_argument("--headless")
```

### 3. Pausas Manuais

O script tem pontos de pausa onde você pode verificar se está tudo certo:
- Após aplicar filtros
- Antes de iniciar o download

### 4. Tratamento de Erros

Se algo der errado:
- O script mostrará a mensagem de erro
- Você pode navegar manualmente até o ponto correto
- Pressione ENTER para continuar

## 📁 Estrutura de Saída

Os XMLs serão salvos em uma pasta com nome:
```
nfse_xmls_AAAAMMDD_HHMMSS/
```

Exemplo: `nfse_xmls_20240209_143025/`

## 🐛 Problemas Comuns

### "Element not found" ou "Timeout"
- Os seletores do site mudaram
- Ajuste os seletores conforme instruções acima

### Download não inicia
- Verifique se o Chrome está bloqueando downloads
- Verifique permissões da pasta

### Login não funciona
- Verifique se CPF/CNPJ e senha estão corretos
- Verifique se o portal não usa captcha

## 📞 Alternativas

Se o script não funcionar para sua situação:

1. **Entre em contato com o suporte do portal** - Às vezes eles disponibilizam exportação em lote
2. **Use seu sistema contábil** - Muitos têm integração automática
3. **Contrate um desenvolvedor** - Para criar uma solução personalizada

## ⚖️ Considerações Legais

- Use apenas para baixar suas próprias notas fiscais
- Respeite os termos de uso do portal
- Mantenha suas credenciais seguras
- Não compartilhe o script com suas senhas salvas

## 📝 Licença

Este script é fornecido como Unlicensed. Fique à vontade para contribuir ou comentar.

---
