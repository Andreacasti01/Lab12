import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()
        self.lista_magazzini = []
        self.lista_rotte_before_year = []
        self.diz_magazzini = {}
        self.fattore_strada = {
            "autostrada":1,
            "statale":1.5,
            "sterrata":2
        }

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        if len(self.lista_magazzini) == 0:
            self.lista_magazzini = DAO.get_magazzini()
            for m in self.lista_magazzini:
                self.diz_magazzini[m.id] = m
        if len(self.lista_rotte_before_year) == 0:
            self.lista_rotte_before_year = DAO.get_rotte(year)

        for m in self.lista_magazzini:
            for r in self.lista_rotte_before_year:
                if m.id == r.id_magazzino1 or m.id == r.id_magazzino2:
                    self.G.add_node(m)

        for rotta in self.lista_rotte_before_year:
            peso = round(float(rotta.distanza) * self.fattore_strada[rotta.tipo_strada], 2)


            self.G.add_edge(self.diz_magazzini[rotta.id_magazzino1], self.diz_magazzini[rotta.id_magazzino2], peso=peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        if self.G.number_of_edges()==0:
            return None, None
        peso_min = float('inf')
        peso_max = float('-inf')
        for u,v,data in self.G.edges(data=True):
            peso = data["peso"]
            if peso<peso_min:
                peso_min = peso
            if peso>peso_max:
                peso_max = peso
        return peso_min, peso_max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        if self.G.number_of_edges()==0:
            return None, None
        minori = 0
        maggiori = 0

        for u,v,data in self.G.edges(data=True):
            peso = data["peso"]
            if peso<soglia:
                minori += 1
            if peso>soglia:
                maggiori += 1
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def calcola_cammino_minimo(self, s):
        self.miglior_percorso = []
        self.peso_minimo = float('inf')

        for n in self.G.nodes():
            parziale = [n]
            self.ricorsione(parziale,0.0,s)

        return self.miglior_percorso

    def ricorsione(self, parziale, peso_corrente, s):
        if peso_corrente >= self.peso_minimo:
            return
        if len(parziale) >= 3:
            self.peso_minimo = peso_corrente
            self.miglior_percorso = parziale.copy()

        ultimo_nodo = parziale[-1]
        for vicino in self.G.neighbors(ultimo_nodo):
            if vicino not in parziale:
                peso_arco = self.G[ultimo_nodo][vicino]["peso"]
                if peso_arco > s:
                    parziale.append(vicino)
                    self.ricorsione(parziale, peso_corrente+peso_arco, s)
                    parziale.pop()

    def get_peso(self, u, v):
        return self.G[u][v]["peso"]