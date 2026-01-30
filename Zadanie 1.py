class LinkedList:
    def __init__(this):
        this.first = None

    def AddFirst(this, data):
        this.first = {
            'data': data,
            'next': this.first
        }

    def RemoveFirst(this):
        oldNode = this.first
        if oldNode is None:
            return None
        this.first = oldNode['next']
        return oldNode['data']

    def AddLast(this, data):
        newNode = {
            'data': data,
            'next': None
        }

        # jeśli lista jest pusta
        if this.first is None:
            this.first = newNode
            return

        # przejście na koniec listy
        p = this.first
        while p['next'] is not None:
            p = p['next']

        # dopięcie nowego elementu
        p['next'] = newNode



