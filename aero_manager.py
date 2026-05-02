import sys
import os

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QAction,
    QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLabel, QLineEdit, QTextEdit,
    QCheckBox, QRadioButton, QButtonGroup,
    QComboBox, QSlider, QLCDNumber,
    QMessageBox, QTabWidget, QGroupBox,
    QStatusBar, qApp
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor, QPalette, QIcon


# ─────────────────────────────────────────────
#  CHEMIN DU LOGO POUR L'ICÔNE DE LA FENÊTRE
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "icone_aero.ico")


# ─────────────────────────────────────────────
#  STYLES CSS — VERSION CLAIRE
# ─────────────────────────────────────────────
STYLE_GLOBAL = """
    QMainWindow, QWidget {
        background-color: #F4F8FB;
        color: #1E293B;
        font-family: Segoe UI, Arial, sans-serif;
        font-size: 13px;
    }

    QLabel {
        background: transparent;
        color: #1E293B;
    }

    QTabWidget::pane {
        border: 1px solid #D8E5F2;
        border-radius: 10px;
        background-color: #FFFFFF;
        padding: 6px;
    }

    QTabBar::tab {
        background-color: #EAF3FB;
        color: #475569;
        padding: 10px 22px;
        margin-right: 4px;
        border-top-left-radius: 8px;
        border-top-right-radius: 8px;
        font-weight: bold;
    }

    QTabBar::tab:selected {
        background-color: #0EA5E9;
        color: white;
    }

    QTabBar::tab:hover {
        background-color: #BAE6FD;
        color: #0F172A;
    }

    QGroupBox {
        background-color: #FFFFFF;
        border: 1px solid #D8E5F2;
        border-radius: 10px;
        margin-top: 12px;
        padding: 14px;
        font-weight: bold;
        color: #0369A1;
    }

    QGroupBox::title {
        subcontrol-origin: margin;
        subcontrol-position: top left;
        padding: 0 8px;
        background-color: #F4F8FB;
        color: #0369A1;
    }

    QLineEdit {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 7px;
        padding: 7px 11px;
        color: #0F172A;
    }

    QLineEdit:focus {
        border: 2px solid #0EA5E9;
        background-color: #F8FAFC;
    }

    QComboBox {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 7px;
        padding: 7px 11px;
        color: #0F172A;
    }

    QComboBox:hover {
        border: 1px solid #0EA5E9;
    }

    QComboBox::drop-down {
        border: none;
        width: 25px;
    }

    QComboBox QAbstractItemView {
        background-color: #FFFFFF;
        selection-background-color: #0EA5E9;
        selection-color: white;
        color: #0F172A;
        border: 1px solid #CBD5E1;
    }

    QPushButton {
        background-color: #E0F2FE;
        border: 1px solid #0EA5E9;
        border-radius: 8px;
        padding: 9px 18px;
        color: #0369A1;
        font-weight: bold;
    }

    QPushButton:hover {
        background-color: #0EA5E9;
        color: white;
    }

    QPushButton:pressed {
        background-color: #0284C7;
        color: white;
    }

    QCheckBox {
        color: #334155;
        spacing: 8px;
        background: transparent;
    }

    QCheckBox::indicator {
        width: 16px;
        height: 16px;
        border: 1px solid #94A3B8;
        border-radius: 4px;
        background-color: #FFFFFF;
    }

    QCheckBox::indicator:checked {
        background-color: #0EA5E9;
        border: 1px solid #0EA5E9;
    }

    QRadioButton {
        color: #334155;
        spacing: 8px;
        background: transparent;
    }

    QRadioButton::indicator {
        width: 14px;
        height: 14px;
        border: 1px solid #94A3B8;
        border-radius: 7px;
        background-color: #FFFFFF;
    }

    QRadioButton::indicator:checked {
        background-color: #10B981;
        border: 1px solid #10B981;
    }

    QSlider::groove:horizontal {
        height: 6px;
        background-color: #DDEAF6;
        border-radius: 3px;
    }

    QSlider::handle:horizontal {
        background-color: #0EA5E9;
        width: 18px;
        height: 18px;
        margin: -6px 0;
        border-radius: 9px;
    }

    QSlider::sub-page:horizontal {
        background-color: #0EA5E9;
        border-radius: 3px;
    }

    QLCDNumber {
        background-color: #FFFFFF;
        color: #047857;
        border: 1px solid #10B981;
        border-radius: 8px;
    }

    QTextEdit {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 8px;
        color: #0F172A;
        font-family: Consolas, monospace;
    }

    QTextEdit:focus {
        border: 2px solid #0EA5E9;
    }

    QStatusBar {
        background-color: #EAF3FB;
        color: #475569;
        border-top: 1px solid #D8E5F2;
    }

    QMenuBar {
        background-color: #FFFFFF;
        color: #1E293B;
        border-bottom: 1px solid #D8E5F2;
    }

    QMenuBar::item:selected {
        background-color: #0EA5E9;
        color: white;
    }

    QMenu {
        background-color: #FFFFFF;
        border: 1px solid #D8E5F2;
        color: #1E293B;
    }

    QMenu::item:selected {
        background-color: #0EA5E9;
        color: white;
    }
"""

STYLE_TITRE = """
    font-size: 17px;
    font-weight: bold;
    color: #0369A1;
    padding: 8px 0;
    background: transparent;
"""

STYLE_LABEL = "color: #64748B; font-size: 12px;"
STYLE_RESULT = "font-size: 14px; font-weight: bold; color: #047857;"
STYLE_ALERTE = "font-size: 13px; font-weight: bold; color: #DC2626;"

STYLE_BTN_VERT = """
    QPushButton {
        background-color: #ECFDF5;
        border: 1px solid #10B981;
        color: #047857;
        border-radius: 8px;
        padding: 9px 18px;
        font-weight: bold;
    }
    QPushButton:hover {
        background-color: #10B981;
        color: white;
    }
"""

STYLE_BTN_ROUGE = """
    QPushButton {
        background-color: #FEF2F2;
        border: 1px solid #EF4444;
        color: #DC2626;
        border-radius: 8px;
        padding: 9px 18px;
        font-weight: bold;
    }
    QPushButton:hover {
        background-color: #EF4444;
        color: white;
    }
"""


# ═══════════════════════════════════════════════════════════
#  INTERFACE 1 : ENREGISTREMENT DE VOL   (Zineb Ait Addi)
# ═══════════════════════════════════════════════════════════
class EnregistrementVol(QWidget):
    """
    Interface d'enregistrement d'un nouveau vol.
    Permet de saisir les informations d'un vol et de les valider.
    """
    def __init__(self):
        super().__init__()
        self.setUI()

    def setUI(self):
        layout_principal = QVBoxLayout()
        layout_principal.setSpacing(12)

        titre = QLabel(" ENREGISTREMENT D'UN NOUVEAU VOL")
        titre.setStyleSheet(STYLE_TITRE)
        titre.setAlignment(Qt.AlignCenter)
        layout_principal.addWidget(titre)

        groupe_info = QGroupBox("Informations du Vol")
        grille = QGridLayout()
        grille.setSpacing(8)

        grille.addWidget(QLabel("Numéro de vol :"), 0, 0)
        self.num_vol = QLineEdit()
        self.num_vol.setPlaceholderText("Ex : AF1234")
        grille.addWidget(self.num_vol, 0, 1)

        grille.addWidget(QLabel("Compagnie :"), 0, 2)
        self.compagnie = QComboBox()
        self.compagnie.addItems([
            "Air France", "Royal Air Maroc", "Emirates",
            "Lufthansa", "Turkish Airlines", "Delta Air Lines", "Autre"
        ])
        grille.addWidget(self.compagnie, 0, 3)

        grille.addWidget(QLabel("Aéroport départ :"), 1, 0)
        self.depart = QLineEdit()
        self.depart.setPlaceholderText("Ex : CMN (Casablanca)")
        grille.addWidget(self.depart, 1, 1)

        grille.addWidget(QLabel("Aéroport arrivée :"), 1, 2)
        self.arrivee = QLineEdit()
        self.arrivee.setPlaceholderText("Ex : CDG (Paris)")
        grille.addWidget(self.arrivee, 1, 3)

        grille.addWidget(QLabel("Heure départ :"), 2, 0)
        self.heure_dep = QLineEdit()
        self.heure_dep.setPlaceholderText("HH:MM")
        grille.addWidget(self.heure_dep, 2, 1)

        grille.addWidget(QLabel("Type d'avion :"), 2, 2)
        self.type_avion = QComboBox()
        self.type_avion.addItems([
            "Airbus A320", "Airbus A350", "Airbus A380",
            "Boeing 737", "Boeing 777", "Boeing 787"
        ])
        grille.addWidget(self.type_avion, 2, 3)

        grille.addWidget(QLabel("Nb passagers :"), 3, 0)
        self.passagers = QLineEdit()
        self.passagers.setPlaceholderText("Ex : 180")
        grille.addWidget(self.passagers, 3, 1)

        grille.addWidget(QLabel("Classe :"), 3, 2)
        self.classe = QComboBox()
        self.classe.addItems(["Économique", "Business", "Première classe", "Mixte"])
        grille.addWidget(self.classe, 3, 3)

        groupe_info.setLayout(grille)
        layout_principal.addWidget(groupe_info)

        groupe_options = QGroupBox("Options & Services")
        layout_options = QHBoxLayout()

        self.check_repas = QCheckBox("Repas à bord")
        self.check_wifi = QCheckBox("Wi-Fi disponible")
        self.check_cargo = QCheckBox("Vol cargo")
        self.check_inter = QCheckBox("Vol international")
        self.check_nuit = QCheckBox("Vol de nuit")

        for cb in [
            self.check_repas, self.check_wifi, self.check_cargo,
            self.check_inter, self.check_nuit
        ]:
            layout_options.addWidget(cb)

        groupe_options.setLayout(layout_options)
        layout_principal.addWidget(groupe_options)

        groupe_statut = QGroupBox("Statut du Vol")
        layout_statut = QHBoxLayout()

        self.groupe_radio = QButtonGroup(self)

        statuts = [
            ("À l'heure", "#047857"),
            ("Retardé", "#D97706"),
            ("Annulé", "#DC2626"),
            ("En vol", "#0369A1")
        ]

        self.radios = []
        for txt, couleur in statuts:
            rb = QRadioButton(txt)
            rb.setStyleSheet(f"color: {couleur}; font-weight: bold;")
            self.groupe_radio.addButton(rb)
            layout_statut.addWidget(rb)
            self.radios.append(rb)

        self.radios[0].setChecked(True)
        groupe_statut.setLayout(layout_statut)
        layout_principal.addWidget(groupe_statut)

        groupe_notes = QGroupBox("Notes / Observations")
        layout_notes = QVBoxLayout()

        self.zone_notes = QTextEdit()
        self.zone_notes.setPlaceholderText(
            "Saisir ici les observations particulières du vol...\n"
            "Ex : météo difficile, retard technique, passager VIP..."
        )
        self.zone_notes.setMaximumHeight(90)

        layout_notes.addWidget(self.zone_notes)
        groupe_notes.setLayout(layout_notes)
        layout_principal.addWidget(groupe_notes)

        layout_boutons = QHBoxLayout()

        self.btn_valider = QPushButton(" Enregistrer le Vol")
        self.btn_valider.setStyleSheet(STYLE_BTN_VERT)
        self.btn_valider.clicked.connect(self.valider_vol)

        self.btn_effacer = QPushButton(" Effacer")
        self.btn_effacer.setStyleSheet(STYLE_BTN_ROUGE)
        self.btn_effacer.clicked.connect(self.effacer_formulaire)

        layout_boutons.addWidget(self.btn_valider)
        layout_boutons.addWidget(self.btn_effacer)
        layout_principal.addLayout(layout_boutons)

        self.label_resultat = QLabel("")
        self.label_resultat.setAlignment(Qt.AlignCenter)
        self.label_resultat.setStyleSheet(STYLE_RESULT)
        layout_principal.addWidget(self.label_resultat)

        layout_principal.addStretch()
        self.setLayout(layout_principal)

    def valider_vol(self):
        if not self.num_vol.text() or not self.depart.text() or not self.arrivee.text():
            QMessageBox.warning(
                self,
                "Champs manquants",
                "Veuillez remplir au minimum :\n"
                "- Numéro de vol\n- Aéroport de départ\n- Aéroport d'arrivée"
            )
            return

        statut = "Inconnu"
        for rb in self.radios:
            if rb.isChecked():
                statut = rb.text()
                break

        options = []
        for cb, nom in [
            (self.check_repas, "Repas"),
            (self.check_wifi, "Wi-Fi"),
            (self.check_cargo, "Cargo"),
            (self.check_inter, "International"),
            (self.check_nuit, "Nuit")
        ]:
            if cb.isChecked():
                options.append(nom)

        options_str = ", ".join(options) if options else "Aucune"

        msg = (
            f"Vol {self.num_vol.text()} enregistré avec succès !\n\n"
            f"Compagnie  : {self.compagnie.currentText()}\n"
            f"Trajet     : {self.depart.text()} → {self.arrivee.text()}\n"
            f"Avion      : {self.type_avion.currentText()}\n"
            f"Classe     : {self.classe.currentText()}\n"
            f"Statut     : {statut}\n"
            f"Options    : {options_str}"
        )

        QMessageBox.information(self, "Enregistrement réussi", msg)

        self.label_resultat.setText(
            f"✔  Vol {self.num_vol.text()} | {self.depart.text()} → {self.arrivee.text()} | {statut}"
        )

    def effacer_formulaire(self):
        self.num_vol.clear()
        self.depart.clear()
        self.arrivee.clear()
        self.heure_dep.clear()
        self.passagers.clear()
        self.zone_notes.clear()

        self.compagnie.setCurrentIndex(0)
        self.type_avion.setCurrentIndex(0)
        self.classe.setCurrentIndex(0)

        for cb in [
            self.check_repas, self.check_wifi, self.check_cargo,
            self.check_inter, self.check_nuit
        ]:
            cb.setChecked(False)

        self.radios[0].setChecked(True)
        self.label_resultat.setText("")


# ═══════════════════════════════════════════════════════════
#  INTERFACE 2 : CALCULATEUR DE CARBURANT   (Anas Iazza)
# ═══════════════════════════════════════════════════════════
class CalculateurCarburant(QWidget):
    """
    Calculateur de carburant pour un vol.
    """
    def __init__(self):
        super().__init__()
        self.setUI()

    def setUI(self):
        layout_principal = QVBoxLayout()
        layout_principal.setSpacing(12)

        titre = QLabel(" CALCULATEUR DE CARBURANT")
        titre.setStyleSheet(STYLE_TITRE)
        titre.setAlignment(Qt.AlignCenter)
        layout_principal.addWidget(titre)

        groupe_params = QGroupBox("Paramètres du Vol")
        grille = QGridLayout()
        grille.setSpacing(8)

        grille.addWidget(QLabel("Type d'avion :"), 0, 0)

        self.combo_avion = QComboBox()
        self.combo_avion.addItems([
            "A320  (2 500 kg/h)",
            "A350  (5 800 kg/h)",
            "A380  (10 000 kg/h)",
            "B737  (2 800 kg/h)",
            "B777  (7 500 kg/h)",
            "B787  (5 200 kg/h)"
        ])
        self.combo_avion.currentIndexChanged.connect(self.mise_a_jour_conso)
        grille.addWidget(self.combo_avion, 0, 1)

        grille.addWidget(QLabel("Consommation :"), 0, 2)

        self.label_conso = QLabel("2 500 kg/h")
        self.label_conso.setStyleSheet("color: #D97706; font-weight: bold;")
        grille.addWidget(self.label_conso, 0, 3)

        grille.addWidget(QLabel("Distance (km) :"), 1, 0)

        self.champ_distance = QLineEdit()
        self.champ_distance.setPlaceholderText("Ex : 3500")
        grille.addWidget(self.champ_distance, 1, 1)

        grille.addWidget(QLabel("Vitesse (km/h) :"), 1, 2)

        self.champ_vitesse = QLineEdit("850")
        grille.addWidget(self.champ_vitesse, 1, 3)

        grille.addWidget(QLabel("Vent de face (km/h) :"), 2, 0)

        self.champ_vent = QLineEdit("0")
        grille.addWidget(self.champ_vent, 2, 1)

        grille.addWidget(QLabel("Réserve de sécurité (%) :"), 2, 2)

        self.champ_reserve = QLineEdit("10")
        grille.addWidget(self.champ_reserve, 2, 3)

        groupe_params.setLayout(grille)
        layout_principal.addWidget(groupe_params)

        groupe_slider = QGroupBox("Carburant à bord (kg) — Déplacer le curseur")
        layout_slider = QVBoxLayout()

        self.lcd_carburant = QLCDNumber(self)
        self.lcd_carburant.setDigitCount(7)
        self.lcd_carburant.setMinimumHeight(55)
        self.lcd_carburant.display(20000)

        self.slider_carburant = QSlider(Qt.Horizontal, self)
        self.slider_carburant.setMinimum(1000)
        self.slider_carburant.setMaximum(100000)
        self.slider_carburant.setValue(20000)
        self.slider_carburant.setTickInterval(5000)
        self.slider_carburant.setTickPosition(QSlider.TicksBelow)

        self.slider_carburant.valueChanged.connect(self.lcd_carburant.display)

        layout_slider_h = QHBoxLayout()
        layout_slider_h.addWidget(QLabel("1 000"))
        layout_slider_h.addWidget(self.slider_carburant)
        layout_slider_h.addWidget(QLabel("100 000"))

        layout_slider.addWidget(self.lcd_carburant)
        layout_slider.addLayout(layout_slider_h)

        groupe_slider.setLayout(layout_slider)
        layout_principal.addWidget(groupe_slider)

        groupe_unite = QGroupBox("Unité d'affichage du résultat")
        layout_unite = QHBoxLayout()

        self.groupe_radio = QButtonGroup(self)

        self.radio_kg = QRadioButton("Kilogrammes (kg)")
        self.radio_litres = QRadioButton("Litres (L)  — densité : 0.8")
        self.radio_tonnes = QRadioButton("Tonnes (t)")

        self.radio_kg.setChecked(True)

        for rb in [self.radio_kg, self.radio_litres, self.radio_tonnes]:
            self.groupe_radio.addButton(rb)
            layout_unite.addWidget(rb)

        groupe_unite.setLayout(layout_unite)
        layout_principal.addWidget(groupe_unite)

        self.btn_calculer = QPushButton(" CALCULER LE CARBURANT")
        self.btn_calculer.setStyleSheet("""
            QPushButton {
                background-color: #FFF7ED;
                border: 2px solid #F59E0B;
                color: #C2410C;
                border-radius: 8px;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #F59E0B;
                color: white;
            }
        """)
        self.btn_calculer.clicked.connect(self.calculer)
        layout_principal.addWidget(self.btn_calculer)

        groupe_res = QGroupBox("Résultats")
        grille_res = QGridLayout()
        grille_res.setSpacing(8)

        labels_res = [
            "Durée de vol :",
            "Carburant nécessaire :",
            "Avec réserve :",
            "Carburant restant :",
            "Verdict :"
        ]

        self.champs_res = {}

        for i, lbl in enumerate(labels_res):
            grille_res.addWidget(QLabel(lbl), i, 0)

            res_lbl = QLabel("—")
            res_lbl.setStyleSheet("color: #047857; font-weight: bold; font-size: 13px;")

            grille_res.addWidget(res_lbl, i, 1)
            self.champs_res[lbl] = res_lbl

        groupe_res.setLayout(grille_res)
        layout_principal.addWidget(groupe_res)

        layout_principal.addStretch()
        self.setLayout(layout_principal)

        self.consos = [2500, 5800, 10000, 2800, 7500, 5200]

    def mise_a_jour_conso(self, idx):
        conso = self.consos[idx]
        self.label_conso.setText(f"{conso:,} kg/h".replace(",", " "))

    def calculer(self):
        try:
            idx = self.combo_avion.currentIndex()
            conso = self.consos[idx]

            dist = float(self.champ_distance.text())
            vit = float(self.champ_vitesse.text())
            vent = float(self.champ_vent.text())
            reserve = float(self.champ_reserve.text()) / 100
            a_bord = self.slider_carburant.value()

            v_eff = vit - vent

            if v_eff <= 0:
                QMessageBox.critical(self, "Erreur", "La vitesse effective doit être > 0 !")
                return

            duree = dist / v_eff
            necessaire = duree * conso
            avec_reserve = necessaire * (1 + reserve)
            restant = a_bord - avec_reserve

            if self.radio_litres.isChecked():
                facteur, unite = 1 / 0.8, "L"
            elif self.radio_tonnes.isChecked():
                facteur, unite = 0.001, "t"
            else:
                facteur, unite = 1, "kg"

            h = int(duree)
            mn = int((duree - h) * 60)

            if restant >= 0:
                verdict = "✔  Vol possible"
                self.champs_res["Verdict :"].setStyleSheet("color: #047857; font-weight: bold;")
            elif restant >= -avec_reserve * 0.1:
                verdict = "⚠  Réserve insuffisante"
                self.champs_res["Verdict :"].setStyleSheet("color: #D97706; font-weight: bold;")
            else:
                verdict = "✖  Carburant insuffisant"
                self.champs_res["Verdict :"].setStyleSheet("color: #DC2626; font-weight: bold;")

            self.champs_res["Durée de vol :"].setText(f"{h}h {mn:02d}min")

            self.champs_res["Carburant nécessaire :"].setText(
                f"{necessaire * facteur:,.0f} {unite}".replace(",", " ")
            )

            self.champs_res["Avec réserve :"].setText(
                f"{avec_reserve * facteur:,.0f} {unite}".replace(",", " ")
            )

            self.champs_res["Carburant restant :"].setText(
                f"{restant * facteur:+,.0f} {unite}".replace(",", " ")
            )

            self.champs_res["Verdict :"].setText(verdict)

        except ValueError:
            QMessageBox.warning(
                self,
                "Erreur de saisie",
                "Vérifiez que tous les champs numériques\n"
                "sont correctement remplis."
            )


# ═══════════════════════════════════════════════════════════
#  INTERFACE 3 : RÉSERVATION DE BILLET D'AVION   (Mohamed Ait Bakadir)
# ═══════════════════════════════════════════════════════════
class ReservationBillet(QWidget):
    """
    Interface de réservation d'un billet d'avion.
    """
    def __init__(self):
        super().__init__()

        self.prix_destinations = {
            "Casablanca → Paris": 3500,
            "Casablanca → Madrid": 2800,
            "Casablanca → Dubaï": 6500,
            "Casablanca → Istanbul": 4200,
            "Casablanca → New York": 9800,
            "Casablanca → Dakar": 3900,
        }

        self.coef_classe = {
            "Économique": 1.0,
            "Business": 2.5,
            "Première classe": 4.0,
        }

        self.setUI()

    def setUI(self):
        layout_principal = QVBoxLayout()
        layout_principal.setSpacing(12)

        titre = QLabel(" RÉSERVATION DE BILLET D'AVION")
        titre.setStyleSheet(STYLE_TITRE)
        titre.setAlignment(Qt.AlignCenter)
        layout_principal.addWidget(titre)

        groupe_passager = QGroupBox("Informations du Passager")
        grille_p = QGridLayout()
        grille_p.setSpacing(8)

        grille_p.addWidget(QLabel("Nom :"), 0, 0)

        self.champ_nom = QLineEdit()
        self.champ_nom.setPlaceholderText("Ex : EL ALAMI")
        grille_p.addWidget(self.champ_nom, 0, 1)

        grille_p.addWidget(QLabel("Prénom :"), 0, 2)

        self.champ_prenom = QLineEdit()
        self.champ_prenom.setPlaceholderText("Ex : Yassine")
        grille_p.addWidget(self.champ_prenom, 0, 3)

        grille_p.addWidget(QLabel("Âge :"), 1, 0)

        self.champ_age = QLineEdit()
        self.champ_age.setPlaceholderText("Ex : 25")
        grille_p.addWidget(self.champ_age, 1, 1)

        grille_p.addWidget(QLabel("Téléphone :"), 1, 2)

        self.champ_tel = QLineEdit()
        self.champ_tel.setPlaceholderText("Ex : 0612345678")
        grille_p.addWidget(self.champ_tel, 1, 3)

        groupe_passager.setLayout(grille_p)
        layout_principal.addWidget(groupe_passager)

        groupe_vol = QGroupBox("Choix du Vol")
        grille_v = QGridLayout()
        grille_v.setSpacing(8)

        grille_v.addWidget(QLabel("Destination :"), 0, 0)

        self.combo_destination = QComboBox()

        for dest, prix in self.prix_destinations.items():
            self.combo_destination.addItem(f"{dest}  ({prix} DH)")

        self.combo_destination.currentIndexChanged.connect(self.maj_prix_base)
        grille_v.addWidget(self.combo_destination, 0, 1, 1, 3)

        grille_v.addWidget(QLabel("Date du vol :"), 1, 0)

        self.champ_date = QLineEdit()
        self.champ_date.setPlaceholderText("JJ/MM/AAAA")
        grille_v.addWidget(self.champ_date, 1, 1)

        grille_v.addWidget(QLabel("Nombre de bagages :"), 1, 2)

        self.combo_bagages = QComboBox()
        self.combo_bagages.addItems(["0", "1", "2", "3"])
        grille_v.addWidget(self.combo_bagages, 1, 3)

        groupe_vol.setLayout(grille_v)
        layout_principal.addWidget(groupe_vol)

        groupe_classe = QGroupBox("Classe du Voyage")
        layout_classe = QHBoxLayout()

        self.groupe_radio_classe = QButtonGroup(self)

        self.radio_eco = QRadioButton("Économique  (×1.0)")
        self.radio_eco.setStyleSheet("color: #047857; font-weight: bold;")
        self.radio_eco.setChecked(True)

        self.radio_business = QRadioButton("Business  (×2.5)")
        self.radio_business.setStyleSheet("color: #0369A1; font-weight: bold;")

        self.radio_premiere = QRadioButton("Première classe  (×4.0)")
        self.radio_premiere.setStyleSheet("color: #D97706; font-weight: bold;")

        for rb in [self.radio_eco, self.radio_business, self.radio_premiere]:
            self.groupe_radio_classe.addButton(rb)
            layout_classe.addWidget(rb)

        groupe_classe.setLayout(layout_classe)
        layout_principal.addWidget(groupe_classe)

        groupe_options = QGroupBox("Options Supplémentaires (cochez ce qui vous intéresse)")
        layout_options = QHBoxLayout()

        self.check_repas = QCheckBox("Repas spécial (+150 DH)")
        self.check_assurance = QCheckBox("Assurance voyage (+250 DH)")
        self.check_priorite = QCheckBox("Embarquement prioritaire (+100 DH)")
        self.check_siege = QCheckBox("Siège côté hublot (+80 DH)")

        for cb in [
            self.check_repas,
            self.check_assurance,
            self.check_priorite,
            self.check_siege
        ]:
            layout_options.addWidget(cb)

        groupe_options.setLayout(layout_options)
        layout_principal.addWidget(groupe_options)

        layout_btns = QHBoxLayout()

        self.btn_reserver = QPushButton(" CALCULER LE PRIX & RÉSERVER")
        self.btn_reserver.setStyleSheet(STYLE_BTN_VERT)
        self.btn_reserver.clicked.connect(self.calculer_prix)

        self.btn_effacer = QPushButton("✖  Effacer")
        self.btn_effacer.setStyleSheet(STYLE_BTN_ROUGE)
        self.btn_effacer.clicked.connect(self.effacer)

        layout_btns.addWidget(self.btn_reserver)
        layout_btns.addWidget(self.btn_effacer)

        layout_principal.addLayout(layout_btns)

        groupe_recap = QGroupBox("Récapitulatif de la Réservation")
        layout_recap = QVBoxLayout()

        self.label_recap = QLabel("Remplissez le formulaire puis cliquez sur 'CALCULER LE PRIX'.")
        self.label_recap.setAlignment(Qt.AlignCenter)
        self.label_recap.setStyleSheet(
            "color: #64748B; font-size: 13px; padding: 10px; "
            "background-color: #F8FAFC; border: 1px solid #D8E5F2; border-radius: 8px;"
        )
        self.label_recap.setMinimumHeight(60)
        layout_recap.addWidget(self.label_recap)

        self.label_prix = QLabel("PRIX TOTAL : —")
        self.label_prix.setAlignment(Qt.AlignCenter)
        self.label_prix.setStyleSheet(
            "color: #047857; font-size: 20px; font-weight: bold; padding: 10px;"
        )
        layout_recap.addWidget(self.label_prix)

        groupe_recap.setLayout(layout_recap)
        layout_principal.addWidget(groupe_recap)

        layout_principal.addStretch()
        self.setLayout(layout_principal)

    def maj_prix_base(self, idx):
        self.label_recap.setText("Destination changée. Cliquez à nouveau sur 'CALCULER LE PRIX'.")
        self.label_prix.setText("PRIX TOTAL : —")

    def calculer_prix(self):
        if not self.champ_nom.text() or not self.champ_prenom.text():
            QMessageBox.warning(
                self,
                "Champs manquants",
                "Veuillez saisir au minimum :\n"
                "- Nom\n- Prénom"
            )
            return

        try:
            age = int(self.champ_age.text()) if self.champ_age.text() else 0
        except ValueError:
            QMessageBox.warning(self, "Erreur", "L'âge doit être un nombre entier.")
            return

        idx_dest = self.combo_destination.currentIndex()
        nom_destination = list(self.prix_destinations.keys())[idx_dest]
        prix_base = self.prix_destinations[nom_destination]

        if self.radio_eco.isChecked():
            classe = "Économique"
        elif self.radio_business.isChecked():
            classe = "Business"
        else:
            classe = "Première classe"

        coefficient = self.coef_classe[classe]
        prix_classe = prix_base * coefficient

        prix_options = 0
        liste_options = []

        if self.check_repas.isChecked():
            prix_options += 150
            liste_options.append("Repas spécial")

        if self.check_assurance.isChecked():
            prix_options += 250
            liste_options.append("Assurance voyage")

        if self.check_priorite.isChecked():
            prix_options += 100
            liste_options.append("Embarquement prioritaire")

        if self.check_siege.isChecked():
            prix_options += 80
            liste_options.append("Siège côté hublot")

        nb_bagages = int(self.combo_bagages.currentText())
        prix_bagages = nb_bagages * 50

        reduction = 0

        if 0 < age < 12:
            reduction = (prix_classe + prix_options + prix_bagages) * 0.20

        prix_total = prix_classe + prix_options + prix_bagages - reduction

        nom_complet = f"{self.champ_prenom.text()} {self.champ_nom.text().upper()}"
        options_str = ", ".join(liste_options) if liste_options else "Aucune"

        recap = (
            f"Passager : {nom_complet}  (Âge : {age})\n"
            f"Destination : {nom_destination}\n"
            f"Classe : {classe}  |  Bagages : {nb_bagages}\n"
            f"Options : {options_str}"
        )

        self.label_recap.setText(recap)
        self.label_recap.setStyleSheet(
            "color: #1E293B; font-size: 13px; padding: 10px; "
            "background-color: #F8FAFC; border: 1px solid #D8E5F2; border-radius: 8px;"
        )

        if reduction > 0:
            texte_prix = (
                f"PRIX TOTAL : {prix_total:,.0f} DH\n"
                f"(réduction enfant -20% appliquée : -{reduction:,.0f} DH)"
            )
        else:
            texte_prix = f"PRIX TOTAL : {prix_total:,.0f} DH"

        self.label_prix.setText(texte_prix.replace(",", " "))

        QMessageBox.information(
            self,
            "Réservation confirmée ✔",
            f"Réservation enregistrée pour :\n\n"
            f"{nom_complet}\n"
            f"{nom_destination}\n"
            f"Classe : {classe}\n\n"
            f"Prix de base    : {prix_base} DH\n"
            f"Prix classe     : {prix_classe:,.0f} DH\n"
            f"Options         : +{prix_options} DH\n"
            f"Bagages         : +{prix_bagages} DH\n"
            f"Réduction       : -{reduction:,.0f} DH\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"PRIX TOTAL      : {prix_total:,.0f} DH".replace(",", " ")
        )

    def effacer(self):
        self.champ_nom.clear()
        self.champ_prenom.clear()
        self.champ_age.clear()
        self.champ_tel.clear()
        self.champ_date.clear()

        self.combo_destination.setCurrentIndex(0)
        self.combo_bagages.setCurrentIndex(0)

        self.radio_eco.setChecked(True)

        for cb in [
            self.check_repas,
            self.check_assurance,
            self.check_priorite,
            self.check_siege
        ]:
            cb.setChecked(False)

        self.label_recap.setText("Formulaire effacé. Remplissez à nouveau.")
        self.label_recap.setStyleSheet(
            "color: #64748B; font-size: 13px; padding: 10px; "
            "background-color: #F8FAFC; border: 1px solid #D8E5F2; border-radius: 8px;"
        )

        self.label_prix.setText("PRIX TOTAL : —")


# ═══════════════════════════════════════════════════════════
#  FENÊTRE PRINCIPALE  (QMainWindow + QMenuBar + QTabWidget)
# ═══════════════════════════════════════════════════════════
class FenetrePrincipale(QMainWindow):
    """
    Fenêtre principale de l'application.
    Contient : QMenuBar, QStatusBar, QTabWidget avec les 3 interfaces.
    """
    def __init__(self):
        super().__init__()

        self.setWindowTitle(" AERO MANAGER — Application Aéronautique | PyQt5")

        # Icône en haut à gauche de la fenêtre
        self.setWindowIcon(QIcon(LOGO_PATH))

        self.setGeometry(200, 60, 980, 780)

        self.setUI()

    def setUI(self):
        menu = self.menuBar()

        fichier_menu = menu.addMenu("&Fichier")

        action_nouveau = QAction("Nouveau Vol", self)
        action_quitter = QAction("Quitter", self)
        action_quitter.setShortcut("Ctrl+Q")

        action_nouveau.triggered.connect(self.nouveau_vol)
        action_quitter.triggered.connect(qApp.quit)

        fichier_menu.addAction(action_nouveau)
        fichier_menu.addSeparator()
        fichier_menu.addAction(action_quitter)

        affichage_menu = menu.addMenu("&Affichage")

        for i, titre in enumerate([
            "Enregistrement de Vol",
            "Calculateur de Carburant",
            "Réservation de Billet"
        ]):
            action = QAction(titre, self)
            action.triggered.connect(lambda checked, idx=i: self.tabs.setCurrentIndex(idx))
            affichage_menu.addAction(action)

        apropos_menu = menu.addMenu("&À propos")

        action_info = QAction("Informations", self)
        action_info.triggered.connect(self.afficher_info)
        apropos_menu.addAction(action_info)

        # Ici, on garde seulement les onglets.
        # Aucun logo n'est affiché dans la page.
        self.tabs = QTabWidget()

        self.interface1 = EnregistrementVol()
        self.interface2 = CalculateurCarburant()
        self.interface3 = ReservationBillet()

        self.tabs.addTab(self.interface1, " Enregistrement Vol")
        self.tabs.addTab(self.interface2, " Calculateur Carburant")
        self.tabs.addTab(self.interface3, " Réservation Billet")

        self.tabs.currentChanged.connect(self.changer_onglet)

        self.setCentralWidget(self.tabs)

        self.statusBar().showMessage(
            "✈  AERO MANAGER | Projet Groupe — Domaine Aéronautique | PyQt5"
        )

    def changer_onglet(self, index):
        noms = [
            "Enregistrement de Vol",
            "Calculateur de Carburant",
            "Réservation de Billet"
        ]

        membres = [
            "Membre 1",
            "Membre 2",
            "Membre 3"
        ]

        self.statusBar().showMessage(
            f"Interface active : {noms[index]}  |  {membres[index]}"
        )

    def nouveau_vol(self):
        self.tabs.setCurrentIndex(0)
        self.interface1.effacer_formulaire()
        self.statusBar().showMessage("Nouveau vol — Formulaire prêt")

    def afficher_info(self):
        QMessageBox.information(
            self,
            "À propos — AERO MANAGER",
            "AERO MANAGER — Application Aéronautique\n\n"
            "Projet de groupe | Domaine : Aéronautique\n"
            "Framework : PyQt5 (cours de l'enseignant)\n\n"
            "Interface 1 : Enregistrement de Vol   Zineb Ait Addi\n"
            "Interface 2 : Calculateur de Carburant Anas Iazza\n"
            "Interface 3 : Réservation de Billet   Mohamed Ait Bakadir\n\n"
            "Widgets utilisés :\n"
            "QMainWindow, QMenuBar, QTabWidget, QWidget,\n"
            "QVBoxLayout, QHBoxLayout, QGridLayout,\n"
            "QPushButton, QLabel, QLineEdit, QTextEdit,\n"
            "QCheckBox, QRadioButton, QButtonGroup,\n"
            "QComboBox, QSlider, QLCDNumber, QMessageBox,\n"
            "QGroupBox, QStatusBar, QAction"
        )


# ─── Point d'entrée ────────────────────────────────────────
if __name__ == "__main__":
    app = QApplication.instance()

    if not app:
        app = QApplication(sys.argv)

    # Icône globale de l'application
    app.setWindowIcon(QIcon(LOGO_PATH))

    app.setStyleSheet(STYLE_GLOBAL)

    fenetre = FenetrePrincipale()
    fenetre.show()

    sys.exit(app.exec_())