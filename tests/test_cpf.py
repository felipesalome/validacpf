import unittest
from src.cpf import CPF

class TestCPF(unittest.TestCase):
    def test_cpf_valido(self):
        cpf_valido = CPF("529.982.247-25")
        self.assertTrue(cpf_valido.validar())
    
    def test_cpf_invalido(self):
        cpf_invalido = CPF("123.456.789-00")
        self.assertFalse(cpf_invalido.validar())
    
    def test_cpf_com_todos_numeros_iguais(self):
        cpf_ruim = CPF("111.111.111-11")
        self.assertFalse(cpf_ruim.validar())
    
    def test_cpf_com_tamanho_incorreto(self):
        cpf_curto = CPF("12345")
        self.assertFalse(cpf_curto.validar())
        
        cpf_longo = CPF("123456789012345")
        self.assertFalse(cpf_longo.validar())
    
    def test_cpf_sem_pontuacao(self):
        cpf_simples = CPF("52998224725")
        self.assertTrue(cpf_simples.validar())
    
    def test_cpf_com_letras(self):
        cpf_letras = CPF("ABC52998224725DEF")
        self.assertFalse(cpf_letras.validar())

if __name__ == '__main__':
    unittest.main()