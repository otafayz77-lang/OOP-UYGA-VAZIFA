class Transport:
    def __init__(self, model, yil):
        self.model = model
        self.yil = yil

    def info(self):
        return f"Model: {self.model}, Ishlab chiqarilgan yili: {self.yil}"

class Avtomobil(Transport):
    def __init__(self, model, yil, eshiklar_soni):
        super().__init__(model, yil)
        self.eshiklar_soni = eshiklar_soni
    def info(self):
        ota_info = super().info()
        return f"{ota_info}, Eshiklar soni: {self.eshiklar_soni}"
malibu = Avtomobil("Chevrolet Malibu", 2024, 4)
print(malibu.info())
