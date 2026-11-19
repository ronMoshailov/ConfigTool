package nta00;

import vt.*;
import special.InterStage;

public class PhueBA extends InterStage {
	private static Tk1 _tk;

	public PhueBA(Tk1 tk, String name, int laenge, Phase quelle, Phase ziel) {
		super(tk, name, laenge, quelle, ziel);
		_tk = tk;
	}

	public Phase phasenFunktion() {
		_tk.pa.TurnOff (0);
		_tk.pc.TurnOff (3);
		
		_tk.k1.TurnOn  (8);
		_tk.Bd.TurnOn  (5);
		
		if (isTargetStageBuilt()) {
			_tk.lenPhue = this.getPhasenZeit();
			this.entfernen();
		}

		return KEINE_UMSCHALTUNG;
	}
}