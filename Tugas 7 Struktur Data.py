"""
JAWABAN LATIHAN BAB 8
Queue & TicketCounterSimulation
"""

import random

# =====================================================
# SOAL 1 — KOMPLEKSITAS (DITULIS DALAM KOMENTAR)
# =====================================================
"""
Kompleksitas Waktu (Worst Case):

__init__()               → O(n)
run()                    → O(m × n)
printResults()           → O(1)
_handleArrival()         → O(1)
_handleBeginService()    → O(n)
_handleEndService()      → O(n)

n = jumlah agen
m = jumlah waktu (detik)
"""

# =====================================================
# QUEUE IMPLEMENTATION
# =====================================================
class Queue:
    def __init__(self):
        self._items = []

    def isEmpty(self):
        return len(self._items) == 0

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self.isEmpty():
            return self._items.pop(0)

    def size(self):
        return len(self._items)

    def __str__(self):
        return str(self._items)


# =====================================================
# SOAL 2
# =====================================================
def soal2():
    print("\n=== SOAL 2 ===")
    values = Queue()
    for i in range(16):
        if i % 3 == 0:
            values.enqueue(i)
    print("Isi Queue:", values)


# =====================================================
# SOAL 3
# =====================================================
def soal3():
    print("\n=== SOAL 3 ===")
    values = Queue()
    for i in range(16):
        if i % 3 == 0:
            values.enqueue(i)
        elif i % 4 == 0:
            if not values.isEmpty():
                values.dequeue()
    print("Isi Queue:", values)


# =====================================================
# SOAL 6 — REVERSE QUEUE
# =====================================================
def reverseQueue(queue):
    stack = []

    while not queue.isEmpty():
        stack.append(queue.dequeue())

    while stack:
        queue.enqueue(stack.pop())

    return queue


# =====================================================
# SOAL 4 — CLASS
# =====================================================
class Passenger:
    def __init__(self, arrivalTime):
        self._arrivalTime = arrivalTime

    def arrivalTime(self):
        return self._arrivalTime


class TicketAgent:
    def __init__(self, idNum):
        self._idNum = idNum
        self._passenger = None
        self._stopTime = -1

    def isFree(self):
        return self._passenger is None

    def isFinished(self, curTime):
        return self._passenger is not None and self._stopTime == curTime

    def startService(self, passenger, stopTime):
        self._passenger = passenger
        self._stopTime = stopTime

    def stopService(self):
        p = self._passenger
        self._passenger = None
        return p


# =====================================================
# SOAL 5 — SIMULASI (DETIK)
# =====================================================
class TicketCounterSimulation:
    def __init__(self, numAgents, numSeconds, serviceTime, betweenTime):
        self._numAgents = numAgents
        self._numSeconds = numSeconds
        self._serviceTime = serviceTime
        self._betweenTime = betweenTime

        self._passengerQ = Queue()
        self._theAgents = [TicketAgent(i) for i in range(numAgents)]

        self._totalWaitTime = 0
        self._numPassengers = 0

        self._arriveProb = 1.0 / betweenTime

    def run(self):
        for curTime in range(self._numSeconds):
            self._handleArrival(curTime)
            self._handleBeginService(curTime)
            self._handleEndService(curTime)

        self.printResults()

    def _handleArrival(self, curTime):
        if random.random() <= self._arriveProb:
            p = Passenger(curTime)
            self._passengerQ.enqueue(p)
            self._numPassengers += 1

    def _handleBeginService(self, curTime):
        for agent in self._theAgents:
            if agent.isFree() and not self._passengerQ.isEmpty():
                passenger = self._passengerQ.dequeue()
                waitTime = curTime - passenger.arrivalTime()
                self._totalWaitTime += waitTime
                stopTime = curTime + self._serviceTime
                agent.startService(passenger, stopTime)

    def _handleEndService(self, curTime):
        for agent in self._theAgents:
            if agent.isFinished(curTime):
                agent.stopService()

    def printResults(self):
        if self._numPassengers > 0:
            avgWait = self._totalWaitTime / self._numPassengers
        else:
            avgWait = 0

        print("\n=== HASIL SIMULASI ===")
        print("Jumlah Penumpang:", self._numPassengers)
        print("Sisa Antrian:", self._passengerQ.size())
        print("Rata-rata Waktu Tunggu: %.2f detik" % avgWait)


# =====================================================
# MAIN
# =====================================================
if __name__ == "__main__":

    # Soal 2 & 3
    soal2()
    soal3()

    # Soal 6
    print("\n=== SOAL 6 (REVERSE QUEUE) ===")
    q = Queue()
    for i in [1, 2, 3, 4, 5]:
        q.enqueue(i)
    print("Sebelum:", q)
    reverseQueue(q)
    print("Sesudah:", q)

    # Soal 5 (Simulasi)
    sim = TicketCounterSimulation(
        numAgents=2,
        numSeconds=6000,
        serviceTime=180,
        betweenTime=120
    )
    sim.run()