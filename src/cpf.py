import re

class CPF:
    def __init__(self, cpf: str):
        self.cpf = cpf
    
    def validar(self) -> bool:
        """Valida o CPF seguindo o algoritmo oficial"""
        cpf_numeros = self._extrair_numeros()
        
        if not self._tem_11_digitos(cpf_numeros):
            return False
        
        if self._todos_digitos_iguais(cpf_numeros):
            return False
        
        digito1 = self._calcular_digito(cpf_numeros, 10)
        digito2 = self._calcular_digito(cpf_numeros, 11)
        
        return cpf_numeros.endswith(f"{digito1}{digito2}")
    
    def _extrair_numeros(self) -> str:
        """Remove caracteres não numéricos do CPF"""
        return re.sub(r'[^\D]', '', self.cpf)
    
    def _tem_11_digitos(self, cpf: str) -> bool:
        """Verifica se o CPF tem 11 dígitos"""
        return len(cpf) == 11
    
    def _todos_digitos_iguais(self, cpf: str) -> bool:
        """Verifica se todos os dígitos são iguais"""
        return len(set(cpf)) == 1
    
    def _calcular_digito(self, cpf: str, peso_inicial: int) -> int:
        """Calcula um dígito verificador do CPF"""
        soma = 0
        for digito in cpf[:peso_inicial-1]:
            soma += int(digito) * peso_inicial
            peso_inicial -= 1
        
        resto = soma % 11
        return 0 if resto < 2 else 11 - resto