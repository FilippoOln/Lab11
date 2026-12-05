import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model
        self._current_stazione = None

    def handle_calcola(self, e):
        """Callback per il bottone 'Calcola tratte'."""
        year = self._view.txt_anno.value
        try:
            year_n = int(year)
        except (ValueError, TypeError):
            self._view.show_alert("Inserisci un valore numerico nel campo anno.")
            return

        if year_n < 1950 or year_n > 2024:
            self._view.show_alert("Inserisci un valore compreso tra 1950 e 2024.")
            return

        # costruisce il grafo con il model
        self._model.build_graph(year_n)
        self._view.dd_stazione.disabled = False
        self._view.pulsante_raggiungibili.disabled = False
        # aggiorna l'area risultati
        self._view.lista_visualizzazione.controls.clear()
        num_cc = self._model.get_num_connected_components()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Il grafo ha {num_cc} componenti connesse."))
        self._view.lista_visualizzazione.controls.append(ft.Text("Di seguito il dettaglio sui nodi:"))

        nodes = self._model.get_nodes()
        if nodes is not None:
            for n in nodes:
                # n è un oggetto Stazione
                grado = self._model.get_num_neighbors(n)
                self._view.lista_visualizzazione.controls.append(ft.Text(f"{n} -- {grado} vicini."))

        # abilita dropdown e bottone raggiungibili (se erano disabilitati)
        self._view.dd_stazione.disabled = False
        self._view.pulsante_raggiungibili.disabled = False

        # riempie il dropdown con le stazioni attuali
        self._current_stazione = None
        self._view.dd_stazione.value = None
        self._fill_dropdown()
        self._view.update()

    def handle_raggiungibili(self, e):
        """Callback per il bottone 'Stazioni raggiungibili'."""
        if self._current_stazione is None:
            self._view.show_alert("Seleziona prima una stazione dal menu a tendina.")
            return

        raggiungibili = self._model.get_reachable(self._current_stazione)
        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Da '{self._current_stazione.nome}' è possibile raggiungere in treno {len(raggiungibili)} stazioni:"))
        for s in raggiungibili:
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{s}"))

        self._view.update()

    def _fill_dropdown(self):
        """Popola il dropdown con le stazioni presenti nel grafo."""
        self._view.dd_stazione.options.clear()

        nodes = self._model.get_nodes()
        if nodes is not None:
            for s in nodes:
                # key = id della stazione (come stringa), text = nome mostrato
                self._view.dd_stazione.options.append(ft.dropdown.Option(key=str(s.id), text=s.nome))

        self._view.dd_stazione.update()

    def read_dd_stazione(self, e):
        """Callback chiamato quando si seleziona un'opzione nel dropdown."""
        if e.control.value is None:
            self._current_stazione = None
            return

        # il value del dropdown è la key dell'opzione, cioè l'id della stazione
        id_stazione = int(e.control.value)
        self._current_stazione = next((s for s in self._model.get_nodes() if s.id == id_stazione), None)
        print("Stazione selezionata:", self._current_stazione)
