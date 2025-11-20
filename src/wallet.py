class myWallet:

    def __init__(self, color, size):
        self.color = color
        self.size = size
        self.volaList = []

    def addVola(self, vola):
        self.volaList.append(vola)
        return "Vola added"

    def getVola(self):
        return self.volaList

    def open(self):
        return "Wallet opened"

    def close(self):
        return "Wallet closed"

    def isLost(self):
        return "Wallet not lost"

    def checkVola(self):
        return "Vola checked"
