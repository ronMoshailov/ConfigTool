package j5150;

import vt.*;
import special.InterStage;

public class PhueB_C extends InterStage {
	private static Tk1 _tk;

	public PhueB_C(Tk1 tk, String name, int laenge, Phase quelle, Phase ziel) {
		super(tk, name, laenge, quelle, ziel);
		_tk = tk;
	}

	public Phase phasenFunktion() {
		_tk.k1.TurnOff	(0);
		_tk.k7.TurnOff	(2);
		_tk.pb.TurnOff	(2);
		_tk.pe.TurnOff	(3);
		_tk.pg.TurnOff	(1);
		_tk.Bb.TurnOff	(7);

		_tk.k5.TurnOn   (6);
		_tk.pa.TurnOn   (5);
		_tk.pf.TurnOn   (7);
		
		if (isTargetStageBuilt()) {
			_tk.lenPhue = this.getPhasenZeit();
			this.entfernen();
		}
		
		return KEINE_UMSCHALTUNG;
	}
}