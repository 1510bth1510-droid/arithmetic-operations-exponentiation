class FourCal:
    def numdata(self, fir, sec):
        self.fir = fir
        self.sec = sec
    def add(self):
        result = self.fir + self.sec
        return result
    def sub(self):
        result = self.fir - self.sec
        return result
    def mul(self):
        result = self.fir * self.sec
        return result
    def div(self):
        result = self.fir / self.sec
        return result
    def sqa(self):
        result = self.fir ** self.sec
        return result

while True:
    a = FourCal()
    a.numdata(int(input('첫번째 숫자')), int(input('두번째 숫자')))
    print()
    b = (int(input('더하기 = 1\n빼기   = 2\n곱하기 = 3\n나누기 = 3\n제곱   = 5\n선택 =>')))
    print()
    if b == 1:
        print(a.add())
    elif b == 2:
        print(a,sub())
    elif b == 3:
        print(a.mul())
    elif b == 4:
        print(a.div())
    elif b == 5:
        print(a.sqa())






