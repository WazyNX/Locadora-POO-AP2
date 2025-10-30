import pytest
from datetime import datetime, timedelta
from src.locadora import Carro, Cliente, CarroIndisponivelError, LimiteLocacoesExcedidoError

class TestLocadora:
    def test_alugar_e_devolver_carro(self):
        carro = Carro("Gol", "AAA-1111", 100)
        assert carro.disponivel is True
        carro.alugar()
        assert carro.disponivel is False
        carro.devolver()
        assert carro.disponivel is True

    def test_alugar_carro_indisponivel(self):
        carro = Carro("Corsa", "BBB-2222", 120)
        carro.alugar()
        with pytest.raises(CarroIndisponivelError):
            carro.alugar()

    def test_limite_locacoes_cliente(self):
        cliente = Cliente("Ana", 1)
        carros = [Carro(f"Carro{i}", f"XYZ-{i}", 150) for i in range(3)]
        cliente.alugar_carro(carros[0])
        cliente.alugar_carro(carros[1])
        with pytest.raises(LimiteLocacoesExcedidoError):
            cliente.alugar_carro(carros[2])

    def test_calculo_multa_por_atraso(self):
        carro = Carro("Onix", "CCC-3333", 130)
        carro.alugar()
        carro.data_locacao = datetime.now() - timedelta(days=6)
        multa = carro.devolver()
        assert multa == 150.0
