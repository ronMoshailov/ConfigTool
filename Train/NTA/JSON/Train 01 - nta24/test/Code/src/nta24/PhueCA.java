
package nta24;

import vt.*;
import special.InterStage;

public class PhueCA extends InterStage {
	private static Tk1 _tk;

	public PhueCA(Tk1 tk, String name, int laenge, Phase quelle, Phase ziel) {
		super(tk, name, laenge, quelle, ziel);
		_tk = tk;
	}

	public Phase phasenFunktion() {
		_tk.k7.TurnOff (10);
		_tk.pa.TurnOff (0);

		_tk.k1.TurnOn (17);
		_tk.pd.TurnOn (15);

	
	
	
//		_tk.pa.TurnOff (0);
//		_tk.pc.TurnOff (3);
		
//		_tk.k1.TurnOn  (8);
//		_tk.Bd.TurnOn  (5);
		
		if (isTargetStageBuilt()) {
			_tk.lenPhue = this.getPhasenZeit();
			this.entfernen();
		}

		return KEINE_UMSCHALTUNG;
	}
}

