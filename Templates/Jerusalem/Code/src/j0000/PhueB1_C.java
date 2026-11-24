package j5150;

import vt.*;
import special.InterStage;

public class PhueB1_C extends InterStage {
	private static Tk1 _tk;

	public PhueB1_C(Tk1 tk, String name, int laenge, Phase quelle, Phase ziel) {
		super(tk, name, laenge, quelle, ziel);
		_tk = tk;
	}

	public Phase phasenFunktion() {
		_tk.k7.TurnOff	(1);
		_tk.pb.TurnOff	(1);
		_tk.pe.TurnOff	(2);
		_tk.pg.TurnOff	(0);
		_tk.Bb.TurnOff	(6);

		_tk.k5.TurnOn   (5);
		
		if (isTargetStageBuilt()) {
			_tk.lenPhue = this.getPhasenZeit();
			this.entfernen();
		}
		
		return KEINE_UMSCHALTUNG;
	}
}