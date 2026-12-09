import networkx as nx
from database.dao import DAO
import matplotlib.pyplot as plt

class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._nodes = None
        self._edges = None

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """

        self.G.clear()

        self._nodes = DAO.read_stazioni_collegate(year) # dizionario delle stazioni collegate da almeno una tratta fino all'anno passato da parametro

        for station in self._nodes.values():
            self.G.add_node(station)


        self._edges = DAO.read_tratte_disponibili(year)
        # restituisce una lista di dizionari del tipo {"id_s1":... , "id_s2":... }
        for tratta in self._edges:
            (id_s1, id_s2) = (tratta["id_s1"], tratta["id_s2"])
            start_station = self._nodes[id_s1]
            end_station = self._nodes[id_s2]
            self.G.add_edge(start_station, end_station)

        pos = nx.circular_layout(self.G)
        nx.draw(self.G, pos, with_labels=True)
        plt.show()


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return self.G.nodes()

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        n_vicini = 0
        for vicino in self.G.neighbors(node):
            n_vicini += 1
        return n_vicini

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        n_componenti_connesse = 0

        nodi_visitati = set()

        for node in self.G.nodes():
            # se il nodo non è ancora stato visitato lo prendo come noodo sorgente
            # per calcolarne la componente connessa a cui apparatiene
            if node not in nodi_visitati:
                componente_connessa = self.get_reachable_DFS_recursive(node)
                # ho trovato una componente connessa quindi aumento il contatore di 1
                n_componenti_connesse += 1
                # aggiungo al set di nodi_visitati tutti i nodi che appartengono
                # alla lista dei nodi della componente connessa calcolata
                nodi_visitati.update(componente_connessa)

        return n_componenti_connesse



    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        a = self.get_reachable_DFS_recursive(start)[1:] # il 1° elemento è il nodo sorgente
        b = self.get_reachable_bfs_tree(start)
        c = self.get_reachable_dfs_tree(start)
        return a



    def get_reachable_DFS_recursive(self, nodo_sorgente):
        visitati = set()
        elenco_nodi = []

        def ricorsione(nodo):
            visitati.add(nodo)
            elenco_nodi.append(nodo)

            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        ricorsione(nodo_sorgente)
        return elenco_nodi


    def get_reachable_bfs_tree(self, start):
        tree = nx.bfs_tree(self.G, start)
        reachable_nodes = [station for station in tree if station != start]
        return reachable_nodes

    def get_reachable_dfs_tree(self, start):
        tree = nx.dfs_tree(self.G, start)
        reachable_nodes = [station for station in tree if station != start]
        return reachable_nodes



