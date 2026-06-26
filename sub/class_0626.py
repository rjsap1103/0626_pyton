class Payment:
  def __init__(self, amount):
    self.amount = amount

  def process_payment(self):
    print("결제 처리를 시작합니다.")



class CreditCard(Payment):
  def __init__(self, amount, card_number):
    super().__init__(amount)
    self.card_number = card_number

  def process_payment(self):
    print(f"카드번호 {self.card_number}(으)로 {self.amount:,}원을 결제합니다.")


pay1 = CreditCard(1000,"123456")
pay1.process_payment()
