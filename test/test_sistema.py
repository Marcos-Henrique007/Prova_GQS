import unittest
import os

from selenium import webdriver
from selenium.webdriver.common.by import By


class TestSistema(unittest.TestCase):

    def setUp(self):

        self.driver = webdriver.Chrome()

        self.driver.set_window_size(1366, 768)

        base = os.path.dirname(__file__)

        self.index = "file:///" + os.path.abspath(
            os.path.join(base, "..", "Html", "index.html")
        )

        self.cadastro = "file:///" + os.path.abspath(
            os.path.join(base, "..", "Html", "Cadastro.html")
        )

        self.login = "file:///" + os.path.abspath(
            os.path.join(base, "..", "Html", "Login.html")
        )

    def tearDown(self):

        self.driver.quit()

    # Cadastro com sucesso

    def test_01_cadastro_sucesso(self):

        driver = self.driver

        driver.get(self.cadastro)

        driver.execute_script("localStorage.clear();")

        driver.find_element(By.ID, "nome").send_keys("Marcos")

        driver.find_element(By.ID, "email-cadastro").send_keys("marcos@email.com")

        driver.find_element(By.ID, "senha-cadastro").send_keys("123")

        driver.find_element(By.ID, "confirmar").send_keys("123")

        driver.find_element(By.TAG_NAME, "button").click()

        mensagem = driver.find_element(By.ID, "mensagem")

        self.assertEqual(
            mensagem.text,
            "Cadastro realizado com sucesso!"
        )

    # Campo obrigatório

    def test_02_campo_obrigatorio(self):

        driver = self.driver

        driver.get(self.cadastro)

        driver.find_element(By.ID, "email-cadastro").send_keys("teste@email.com")

        driver.find_element(By.ID, "senha-cadastro").send_keys("123")

        driver.find_element(By.ID, "confirmar").send_keys("123")

        driver.find_element(By.TAG_NAME, "button").click()

        campo = driver.find_element(By.ID, "nome")

        self.assertEqual(campo.get_attribute("value"), "")

    # Login com sucesso

    def test_03_login_sucesso(self):

        driver = self.driver

        driver.get(self.cadastro)

        driver.execute_script("localStorage.clear();")

        driver.find_element(By.ID, "nome").send_keys("Marcos")

        driver.find_element(By.ID, "email-cadastro").send_keys("marcos@email.com")

        driver.find_element(By.ID, "senha-cadastro").send_keys("123")

        driver.find_element(By.ID, "confirmar").send_keys("123")

        driver.find_element(By.TAG_NAME, "button").click()

        driver.get(self.login)

        driver.find_element(By.ID, "email-login").send_keys("marcos@email.com")

        driver.find_element(By.ID, "senha-login").send_keys("123")

        driver.find_element(By.TAG_NAME, "button").click()

        mensagem = driver.find_element(By.ID, "mensagemLogin")

        self.assertEqual(
            mensagem.text,
            "Login realizado com sucesso!"
        )

    # Login inválido

    def test_04_login_invalido(self):

        driver = self.driver

        driver.get(self.login)

        driver.execute_script("localStorage.clear();")

        driver.find_element(By.ID, "email-login").send_keys("teste@email.com")

        driver.find_element(By.ID, "senha-login").send_keys("999")

        driver.find_element(By.TAG_NAME, "button").click()

        mensagem = driver.find_element(By.ID, "mensagemLogin")

        self.assertEqual(
            mensagem.text,
            "E-mail ou senha inválidos."
        )

    # Lista de usuários


    def test_05_lista_usuarios(self):

        driver = self.driver

        driver.get(self.cadastro)

        driver.execute_script("localStorage.clear();")

        driver.find_element(By.ID, "nome").send_keys("João")

        driver.find_element(By.ID, "email-cadastro").send_keys("joao@email.com")

        driver.find_element(By.ID, "senha-cadastro").send_keys("123")

        driver.find_element(By.ID, "confirmar").send_keys("123")

        driver.find_element(By.TAG_NAME, "button").click()

        lista = driver.find_element(By.ID, "listaUsuarios")

        self.assertIn(
            "João",
            lista.text
        )

    # Navegação

    def test_06_navegacao(self):

        driver = self.driver

        driver.get(self.index)

        self.assertIn("Prova", driver.title)

        driver.get(self.cadastro)

        self.assertIn("Cadastro", driver.title)

        driver.get(self.login)

        self.assertIn("Login", driver.title)

    # 07 - Cadastro com e-mail duplicado

    def test_07_email_duplicado(self):

        driver = self.driver

        driver.get(self.cadastro)
        driver.execute_script("localStorage.clear();")

        # Primeiro cadastro
        driver.find_element(By.ID, "nome").send_keys("Marcos")
        driver.find_element(By.ID, "email-cadastro").send_keys("marcos@email.com")
        driver.find_element(By.ID, "senha-cadastro").send_keys("123")
        driver.find_element(By.ID, "confirmar").send_keys("123")
        driver.find_element(By.TAG_NAME, "button").click()

        # Segundo cadastro com o mesmo e-mail
        driver.find_element(By.ID, "nome").send_keys("João")
        driver.find_element(By.ID, "email-cadastro").send_keys("marcos@email.com")
        driver.find_element(By.ID, "senha-cadastro").send_keys("456")
        driver.find_element(By.ID, "confirmar").send_keys("456")
        driver.find_element(By.TAG_NAME, "button").click()

        mensagem = driver.find_element(By.ID, "mensagem")

        self.assertEqual(
            mensagem.text,
            "Este e-mail já está cadastrado."
        )

    # 08 - Verifica se salvou no localStorage

    def test_08_localstorage(self):

        driver = self.driver

        driver.get(self.cadastro)
        driver.execute_script("localStorage.clear();")

        driver.find_element(By.ID, "nome").send_keys("Maria")
        driver.find_element(By.ID, "email-cadastro").send_keys("maria@email.com")
        driver.find_element(By.ID, "senha-cadastro").send_keys("123")
        driver.find_element(By.ID, "confirmar").send_keys("123")

        driver.find_element(By.TAG_NAME, "button").click()

        usuarios = driver.execute_script(
            "return JSON.parse(localStorage.getItem('usuarios'));"
        )

        self.assertEqual(len(usuarios), 1)
        self.assertEqual(usuarios[0]["nome"], "Maria")

    # 09 - Formulário é limpo após cadastro

    def test_09_formulario_limpo(self):

        driver = self.driver

        driver.get(self.cadastro)
        driver.execute_script("localStorage.clear();")

        driver.find_element(By.ID, "nome").send_keys("Carlos")
        driver.find_element(By.ID, "email-cadastro").send_keys("carlos@email.com")
        driver.find_element(By.ID, "senha-cadastro").send_keys("123")
        driver.find_element(By.ID, "confirmar").send_keys("123")

        driver.find_element(By.TAG_NAME, "button").click()

        nome = driver.find_element(By.ID, "nome").get_attribute("value")
        email = driver.find_element(By.ID, "email-cadastro").get_attribute("value")

        self.assertEqual(nome, "")
        self.assertEqual(email, "")

    # 10 - Verifica título das páginas

    def test_10_titulos(self):

        driver = self.driver

        driver.get(self.index)
        self.assertIn("Prova", driver.title)

        driver.get(self.cadastro)
        self.assertIn("Cadastro", driver.title)

        driver.get(self.login)
        self.assertIn("Login", driver.title)

if __name__ == "__main__":
    unittest.main(verbosity=2)