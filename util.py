"""Utility Funktionen für den Wärmepumpen Kostenrechner"""
from itertools import accumulate
import matplotlib.pyplot as plt


def Berechnung_Anschaffungskosten_Gasheizung(annahme_1=None, annahme_2=None, annahme_3=None):
    """Berechnung der Anschaffungskosten für die Gasheizung"""
    # TODO: Implementiere die Berechnung der Anschaffungskosten für die Gasheizung
    return 12000

def Berechnung_Anschaffungskosten_Wärmepumpe(annahme_1=None, annahme_2=None, annahme_3=None):
    """Berechnung der Anschaffungskosten für die Wärmepumpe"""
    # TODO: Implementiere die Berechnung der Anschaffungskosten für die Wärmepumpe
    return 15000

def Berechnung_Anschaffungskosten_Wärmepumpe_PV(annahme_1=None, annahme_2=None, annahme_3=None):
    """Berechnung der Anschaffungskosten für die Wärmepumpe mit PV"""
    # TODO: Implementiere die Berechnung der Anschaffungskosten für die Wärmepumpe mit PV
    return 25000

def Berechnung_Laufende_Kosten_Gasheizung(jaehrlicher_waermebedarf, grundpreis_gas, verbrauchspreis_gas, gaspreis_entwicklung):
    """Berechnung der laufenden Kosten für die Gasheizung"""
    # TODO: Implementiere die Berechnung der laufenden Kosten für die Gasheizung
    return [1500 for _ in range(25)]

def Berechnung_Laufende_Kosten_Wärmepumpe(jaehrlicher_waermebedarf, grundpreis_strom, verbrauchspreis_strom, stromkosten_entwicklung, förderquote_waermepumpe):
    """Berechnung der laufenden Kosten für die Wärmepumpe"""
    # TODO: Implementiere die Berechnung der laufenden Kosten für die Wärmepumpe
    return [700 for _ in range(25)]

def Berechnung_Laufende_Kosten_Wärmepumpe_PV(jaehrlicher_waermebedarf, grundpreis_strom, verbrauchspreis_strom, stromkosten_entwicklung, förderquote_waermepumpe):
    """Berechnung der laufenden Kosten für die Wärmepumpe mit PV"""
    # TODO: Implementiere die Berechnung der laufenden Kosten für die Wärmepumpe mit PV
    return [500 for _ in range(25)]

def Berechnung_Akkumulierte_Kosten_Gasheizung(anschaffungskosten_gasheizung, laufende_kosten_gasheizung):
    """Jahr 0: Anschaffung + Laufende Kosten[0]; Folgejahre: darauf kumuliert."""
    return [anschaffungskosten_gasheizung + jaehrliche_laufende_kosten for jaehrliche_laufende_kosten in accumulate(laufende_kosten_gasheizung)]

def Berechnung_Akkumulierte_Kosten_Wärmepumpe(anschaffungskosten_waermepumpe, laufende_kosten_waermepumpe):
    """Jahr 0: Anschaffung + Laufende Kosten[0]; Folgejahre: darauf kumuliert."""
    return [anschaffungskosten_waermepumpe + jaehrliche_laufende_kosten for jaehrliche_laufende_kosten in accumulate(laufende_kosten_waermepumpe)]

def Berechnung_Akkumulierte_Kosten_Wärmepumpe_PV(anschaffungskosten_waermepumpe_pv, laufende_kosten_waermepumpe_pv):
    """Jahr 0: Anschaffung + Laufende Kosten[0]; Folgejahre: darauf kumuliert."""
    return [anschaffungskosten_waermepumpe_pv + jaehrliche_laufende_kosten for jaehrliche_laufende_kosten in accumulate(laufende_kosten_waermepumpe_pv)]

def Grafische_Darstellung_der_Kostenentwicklung(akkumulierte_kosten_gasheizung, akkumulierte_kosten_waermepumpe, akkumulierte_kosten_waermepumpe_pv, haustyp):
    """Liniendiagramm der kumulierten Kosten über 25 Jahre für die drei Systeme."""

    _, ax = plt.subplots(figsize=(12, 7))

    ax.plot(list(range(2026, 2026 + len(akkumulierte_kosten_gasheizung))), akkumulierte_kosten_gasheizung, color="tab:orange", linewidth=3, label="Gasheizung")
    ax.plot(list(range(2026, 2026 + len(akkumulierte_kosten_waermepumpe))), akkumulierte_kosten_waermepumpe, color="tab:blue", linewidth=3, label="Wärmepumpe")
    ax.plot(list(range(2026, 2026 + len(akkumulierte_kosten_waermepumpe_pv))), akkumulierte_kosten_waermepumpe_pv, color="tab:green", linewidth=3, label="Wärmepumpe + PV")

    ax.axvline(2028, color="gray", linestyle=":", linewidth=1.5, zorder=0)
    ax.text(2028, ax.get_ylim()[1] * 0.98, "Einführung ETS 2", ha="center", va="top", fontsize=9, color="black")

    ax.set_xlabel("Jahr", fontsize=16)
    ax.set_ylabel("Kumulierte Kosten (€)", fontsize=16)
    ax.set_title(f'Kostenvergleich {haustyp} über 25 Jahre', fontsize=16)
    ax.legend(loc="lower right", fontsize=16)
    ax.tick_params(axis="both", labelsize=14)
    ax.set_xlim(2026, 2026 + 24)
    ax.grid(True, linestyle="-", linewidth=0.5, alpha=0.7)
    plt.tight_layout()
