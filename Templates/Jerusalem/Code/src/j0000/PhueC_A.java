package j5150;

import vt.*;
import special.InterStage;

public class PhueC_A extends InterStage {
	private static Tk1 _tk;

	public PhueC_A(Tk1 tk, String name, int laenge, Phase quelle, Phase ziel) {
		super(tk, name, laenge, quelle, ziel);
		_tk = tk;
	}

	public Phase phasenFunktion() {
		_tk.k5.TurnOff	(0);
		_tk.pa.TurnOff	(3);
		_tk.pd.TurnOff	(6);
		_tk.pf.TurnOff	(3);

		_tk.k1.TurnOn   (7);
		_tk.k3.TurnOn  (11);
		_tk.pc.TurnOn   (8);
		_tk.pe.TurnOn   (8);
		_tk.pg.TurnOn   (5);
		_tk.Bc.TurnOn   (8);
		
		if (isTargetStageBuilt()) {
			_tk.lenPhue = this.getPhasenZeit();
			this.entfernen();
		}
		
		return KEINE_UMSCHALTUNG;
	}
}