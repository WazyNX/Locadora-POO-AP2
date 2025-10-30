from datetime import datetime, timedelta

class LocadoraError(Exception):
    pass

class CarroIndisponivelError(LocadoraError):
    pass

class LimiteLocacoesExcedidoError(LocadoraError):
    pass

class Carro:
    def __init__(self, modelo: str, placa: str, diaria: float):
        self.modelo = modelo
        self.placa = placa
        self.diaria = diaria
        self.disponivel = True
        self.data_locacao = None
    
    def alugar(self):
        if not self.disponivel:
            raise CarroIndisponivelError(f"Carro {self.modelo} ({self.placa}) não está disponível.")
        self.disponivel = False
        self.data_locacao = datetime.now()
    
    def devolver(self):
        if self.disponivel:
            raise LocadoraError(f"Carro {self.modelo} já foi devolvido.")
        self.disponivel = True
        return self.calcular_multa()
    
    def calcular_multa(self):
        if not self.data_locacao:
            return 0.0
        dias_locado = (datetime.now() - self.data_locacao).days
        if dias_locado > 3:
            return (dias_locado - 3) * 50.0
        return 0.0

    def __str__(self):
        status = "Disponível" if self.disponivel else "Alugado"
        return f"{self.modelo} ({self.placa}) - {status}"

class Cliente:
    def __init__(self, nome: str, id_cliente: int):
        self.nome = nome
        self.id_cliente = id_cliente
        self.carros_alugados = []
    
    def alugar_carro(self, carro: Carro):
        if len(self.carros_alugados) >= 2:
            raise LimiteLocacoesExcedidoError(
                f"Cliente {self.nome} excedeu o limite de 2 locações."
            )
        carro.alugar()
        self.carros_alugados.append(carro)
        return f"Carro {carro.modelo} alugado com sucesso."
    
    def devolver_carro(self, carro: Carro):
        if carro not in self.carros_alugados:
            raise LocadoraError(f"Carro {carro.modelo} não foi alugado por este cliente.")
        
        multa = carro.devolver()
        self.carros_alugados.remove(carro)
        if multa > 0:
            return f"Carro devolvido com multa de R$ {multa:.2f}"
        return "Carro devolvido dentro do prazo."

    def __str__(self):
        return f"Cliente: {self.nome} - Carros alugados: {len(self.carros_alugados)}"

if __name__ == "__main__":
    carro1 = Carro("Honda Civic", "ABC-1234", 200.0)
    carro2 = Carro("Toyota Corolla", "XYZ-5678", 220.0)
    carro3 = Carro("Fiat Toro", "QWE-9876", 250.0)

    cliente = Cliente("Felipe", 101)

    try:
        print(cliente.alugar_carro(carro1))
        print(cliente.alugar_carro(carro2))
        print(cliente.alugar_carro(carro3))
    except (CarroIndisponivelError, LimiteLocacoesExcedidoError) as e:
        print(f"Erro: {e}")

    carro1.data_locacao = datetime.now() - timedelta(days=5)
    print(cliente.devolver_carro(carro1))
    print(f"Status do carro: {carro1}")
